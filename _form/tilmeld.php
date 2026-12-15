<?php
// Testertilmelding til StyrPro. Ligger på form.styrpro.dk (Simply webhotel).
// Sender en mail til test@styrpro.dk via websmtp.simply.com. Gemmer intet, sætter ingen cookies.
$til   = 'test@styrpro.dk';
$retur = 'http://styrpro.dk/'; // GitHub sender videre til https, når HTTPS er slået til

// type=ide: idé eller mangel fra forsiden (kun tekst, mail valgfri, intet autosvar)
$ide = isset($_POST['type']) && $_POST['type'] === 'ide';
function tilbage($status) { global $retur, $ide; header('Location: ' . $retur . ($ide ? '?ide=' : '?tilmelding=') . $status . ($ide ? '#funktioner' : '#tester'), true, 303); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') tilbage('fejl');

// Spamfælde: feltet er skjult for mennesker
if (!empty($_POST['hjemmeside'])) tilbage('tak');
// Formularen skal være udfyldt i mindst 3 sekunder
$t = isset($_POST['t']) ? (int)$_POST['t'] : 0;
if ($t > 0 && (time() - intdiv($t, 1000)) < 3) tilbage('tak');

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
if ($ide) tilbage('tak');

// Bekræftelse til testeren med TestFlight-linket. Fejler den, er tilmeldingen stadig modtaget.
$tf  = 'https://testflight.apple.com/join/hq24UJw7';
$app = 'https://apps.apple.com/dk/app/testflight/id899247664';
$svar = "Hej $navn1\n\n"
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
