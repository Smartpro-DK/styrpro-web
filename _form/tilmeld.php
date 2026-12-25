<?php
// Testertilmelding til StyrPro. Ligger på form.styrpro.dk (Simply webhotel).
// Sender en mail til test@styrpro.dk via websmtp.simply.com. Gemmer ikke oplysningerne, sætter ingen cookies.
// Mod misbrug gemmes kun en hash af IP-adressen i ../styrpro-graense.json (uden for webmappen), se graense().
$til   = 'test@styrpro.dk';
$retur = 'https://styrpro.dk/';

// type=ide: idé eller mangel fra forsiden (kun tekst, mail valgfri, intet autosvar)
$ide = isset($_POST['type']) && $_POST['type'] === 'ide';
function tilbage($status) { global $retur, $ide; header('Location: ' . $retur . ($ide ? '?ide=' : '?tilmelding=') . $status . ($ide ? '#funktioner' : '#tester'), true, 303); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') tilbage('fejl');

// Spamfælde: feltet er skjult for mennesker
if (!empty($_POST['hjemmeside'])) tilbage('tak');
// Formularen skal være udfyldt i mindst 3 sekunder, og tidsfeltet skal være med.
// Svarer 'fejl' og ikke 'tak', så et menneske aldrig tror, at en afvist tilmelding er modtaget.
// Er uret på telefonen foran serverens, bliver forskellen negativ. Det er tilladt.
$t = isset($_POST['t']) && is_string($_POST['t']) && ctype_digit($_POST['t']) ? (int)$_POST['t'] : 0;
$sek = time() - intdiv($t, 1000);
if ($t <= 0 || ($sek >= 0 && $sek < 3)) tilbage('fejl');

function felt($n, $max = 300) { $v = isset($_POST[$n]) ? trim((string)$_POST[$n]) : ''; $v = str_replace(["\r", "\0"], '', $v); return mb_substr($v, 0, $max); }
$navn  = felt('navn', 100);
$mail  = felt('mail', 150);
$firma = felt('firma', 150);
$enhed = felt('enhed', 30);
$gw    = felt('gateway', 150);
$ets   = felt('ets', 30);
$note  = felt('note', 2000);

if ($ide) { if ($note === '' || ($mail !== '' && !filter_var($mail, FILTER_VALIDATE_EMAIL))) tilbage('fejl'); }
elseif ($navn === '' || !filter_var($mail, FILTER_VALIDATE_EMAIL)) tilbage('fejl');
$navn1 = str_replace("\n", ' ', $navn);

// Grænser mod misbrug
const PR_IP_TIME    = 3;    // tilmeldinger pr. IP-adresse pr. time
const SVAR_DOEGN    = 50;   // automatiske svarmails i alt pr. døgn
const MAILS_DOEGN   = 200;  // mails til test@styrpro.dk i alt pr. døgn

// Returnerer 'ok', 'uden-svar' (tilmeldingen sendes, men uden svarmail) eller 'stop'.
function graense($ide) {
  $f = @fopen(__DIR__ . '/../styrpro-graense.json', 'c+');
  if (!$f || !flock($f, LOCK_EX)) {
    // Kan der ikke tælles, må der ikke sendes mail til fremmede. Tilmeldingen når stadig frem.
    error_log('StyrPro: styrpro-graense.json kan ikke skrives, svarmail er slået fra');
    return 'uden-svar';
  }
  $nu = time();
  $d = json_decode((string)stream_get_contents($f), true);
  if (!is_array($d) || !isset($d['salt'], $d['ip'], $d['svar'], $d['mails'])) $d = ['salt' => bin2hex(random_bytes(16)), 'ip' => [], 'svar' => [], 'mails' => []];
  $nye = function ($l, $sek) use ($nu) { return array_values(array_filter($l, function ($x) use ($nu, $sek) { return $x > $nu - $sek; })); };
  foreach ($d['ip'] as $k => $l) { $d['ip'][$k] = $nye($l, 3600); if (!$d['ip'][$k]) unset($d['ip'][$k]); }
  $d['svar'] = $nye($d['svar'], 86400);
  $d['mails'] = $nye($d['mails'], 86400);

  // IPv6: en husstand har et helt /64-net, så kun første halvdel tæller
  $ip = (string)@inet_pton($_SERVER['REMOTE_ADDR'] ?? '');
  if (strlen($ip) === 16) $ip = substr($ip, 0, 8);
  $n = hash_hmac('sha256', $ip, $d['salt']);

  if (count($d['ip'][$n] ?? []) >= PR_IP_TIME || count($d['mails']) >= MAILS_DOEGN) $r = 'stop';
  else {
    $d['ip'][$n][] = $nu;
    $d['mails'][] = $nu;
    $r = 'ok';
    if (!$ide) { if (count($d['svar']) >= SVAR_DOEGN) $r = 'uden-svar'; else $d['svar'][] = $nu; }
  }
  rewind($f); ftruncate($f, 0);
  if (fwrite($f, json_encode($d)) === false && $r === 'ok') $r = 'uden-svar';
  fflush($f); flock($f, LOCK_UN); fclose($f);
  return $r;
}
$graense = graense($ide);
if ($graense === 'stop') tilbage('fejl');

$tekst = "Ny testertilmelding fra styrpro.dk\n\n"
  . "Navn: $navn1\nMail: $mail\nFirma: $firma\nEnhed: $enhed\nIP-router/IP-interface: $gw\nETS-version: $ets\n\nBemærkning:\n$note\n";
$emne = '=?UTF-8?B?' . base64_encode('Tester til StyrPro: ' . $navn1) . '?=';
if ($ide) {
  $tekst = "Ny idé eller mangel fra styrpro.dk\n\nNavn: $navn1\nMail: $mail\n\n$note\n";
  $emne  = '=?UTF-8?B?' . base64_encode('Idé til StyrPro' . ($navn1 !== '' ? ': ' . $navn1 : '')) . '?=';
  if ($mail === '') $mail = 'support@styrpro.dk';
}

// Simply anbefaler websmtp.simply.com med login frem for mail(), ellers ender mailen som spam eller forsvinder.
// Login ligger i ../smtp-login.php uden for webmappen: <?php return ['bruger' => 'support@styrpro.dk', 'kode' => '...'];
$login = @include __DIR__ . '/../smtp-login.php';
if (!is_array($login)) {
  // Nødløsning indtil login-filen findes: PHP mail() (kan ende i spam)
  $h = "From: StyrPro <support@styrpro.dk>\r\nReply-To: $mail\r\nContent-Type: text/plain; charset=UTF-8";
  tilbage(mail($til, $emne, $tekst, $h, '-fsupport@styrpro.dk') ? 'tak' : 'fejl');
}

function smtp_send($login, $fra, $til, $data) {
  $s = @stream_socket_client('tcp://websmtp.simply.com:587', $en, $es, 15);
  if (!$s) { error_log("StyrPro SMTP: $es"); return false; }
  stream_set_timeout($s, 15);
  $svar = function () use ($s) { $r = ''; while (($l = fgets($s, 515)) !== false) { $r .= $l; if (isset($l[3]) && $l[3] === ' ') break; } return $r; };
  $cmd = function ($c, $kode) use ($s, $svar) { if ($c !== null) fwrite($s, $c . "\r\n"); $r = $svar(); if (strpos($r, (string)$kode) !== 0) { error_log('StyrPro SMTP: ' . trim($r)); return false; } return true; };
  $ok = $cmd(null, 220) && $cmd('EHLO form.styrpro.dk', 250) && $cmd('STARTTLS', 220)
     && stream_socket_enable_crypto($s, true, STREAM_CRYPTO_METHOD_TLSv1_2_CLIENT | STREAM_CRYPTO_METHOD_TLSv1_3_CLIENT)
     && $cmd('EHLO form.styrpro.dk', 250) && $cmd('AUTH LOGIN', 334)
     && $cmd(base64_encode($login['bruger']), 334) && $cmd(base64_encode($login['kode']), 235)
     && $cmd("MAIL FROM:<$fra>", 250) && $cmd("RCPT TO:<$til>", 250) && $cmd('DATA', 354)
     && $cmd(preg_replace('/^\./m', '..', $data) . "\r\n.", 250);
  @fwrite($s, "QUIT\r\n"); fclose($s);
  return $ok;
}

$fra = $login['bruger'];
$data = "From: StyrPro <$fra>\r\nTo: <$til>\r\nReply-To: <$mail>\r\nSubject: $emne\r\n"
  . 'Date: ' . date('r') . "\r\nMessage-ID: <" . bin2hex(random_bytes(8)) . "@styrpro.dk>\r\n"
  . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
  . chunk_split(base64_encode($tekst));
if (!smtp_send($login, $fra, $til, $data)) tilbage('fejl');
if ($ide || $graense !== 'ok') tilbage('tak');

// Bekræftelse til testeren med TestFlight-linket. Fejler den, er tilmeldingen stadig modtaget.
$tf  = 'https://testflight.apple.com/join/hq24UJw7';
$app = 'https://apps.apple.com/dk/app/testflight/id899247664';
// Navnet er ikke med: teksten må ikke kunne bestemmes af den, der udfylder formularen.
$svar = "Hej\n\n"
  . "Tak for din tilmelding som tester af StyrPro.\n\n"
  . "Sådan kommer du i gang:\n"
  . "1. Hent appen TestFlight fra App Store: $app\n"
  . "2. Åbn dette link på din iPhone eller iPad: $tf\n\n"
  . "Står der, at testen ikke tager imod testere endnu, venter vi stadig på Apples godkendelse af testversionen. Prøv igen om et par dage.\n\n"
  . "Fejl og forslag kan du sende direkte fra TestFlight eller skrive til support@styrpro.dk.\n\n"
  . "Med venlig hilsen\nJan Roed\nSmartPro ApS\nhttps://styrpro.dk\n";
$emne2 = '=?UTF-8?B?' . base64_encode('Dit link til StyrPro i TestFlight') . '?=';
$data2 = "From: StyrPro <$fra>\r\nTo: <$mail>\r\nReply-To: <support@styrpro.dk>\r\nSubject: $emne2\r\n"
  . 'Date: ' . date('r') . "\r\nMessage-ID: <" . bin2hex(random_bytes(8)) . "@styrpro.dk>\r\nAuto-Submitted: auto-replied\r\n"
  . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
  . chunk_split(base64_encode($svar));
smtp_send($login, $fra, $mail, $data2);
tilbage('tak');
