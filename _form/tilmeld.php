<?php
// Testertilmelding til StyrPro. Ligger på form.styrpro.dk (Simply webhotel).
// Sender en mail til test@styrpro.dk. Gemmer intet, sætter ingen cookies.
$til   = 'test@styrpro.dk';
$fra   = 'noreply@styrpro.dk';
$retur = 'http://styrpro.dk/'; // GitHub sender videre til https, når HTTPS er slået til

function tilbage($status) { global $retur; header('Location: ' . $retur . '?tilmelding=' . $status . '#tester', true, 303); exit; }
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

if ($navn === '' || !filter_var($mail, FILTER_VALIDATE_EMAIL)) tilbage('fejl');
$navn1 = str_replace("\n", ' ', $navn);

$tekst = "Ny testertilmelding fra styrpro.dk\n\n"
  . "Navn: $navn1\nMail: $mail\nFirma: $firma\nEnhed: $enhed\nIP-router/IP-interface: $gw\nETS-version: $ets\n\nBemærkning:\n$note\n";
$emne = '=?UTF-8?B?' . base64_encode('Tester til StyrPro: ' . $navn1) . '?=';
$hoveder = "From: StyrPro <$fra>\r\nReply-To: $mail\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";

tilbage(mail($til, $emne, $tekst, $hoveder, '-f' . $fra) ? 'tak' : 'fejl');
