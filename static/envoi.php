<?php
// Envoi des formulaires de devis et de contact par email.
// À régler : l'adresse qui reçoit les demandes.
$destinataire = 'contact@groupepalvertfrance.fr';
$expediteur   = 'site@groupepalvertfrance.fr'; // adresse du domaine, pour ne pas finir en spam

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /'); exit; }
// Piège à robots : ce champ caché doit rester vide.
if (!empty($_POST['site_web'])) { header('Location: /merci/'); exit; }

$email = filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL);
$nom = trim($_POST['nom'] ?? '');
if (!$email || $nom === '' || empty($_POST['rgpd'])) { header('Location: /contact/?erreur=1'); exit; }

$type = ($_POST['formulaire'] ?? '') === 'devis' ? 'Demande de devis' : 'Message de contact';
$champs = ['besoin' => 'Besoin', 'quantite' => 'Quantité', 'site' => 'Site', 'livraison' => 'Livraison',
           'societe' => 'Société', 'nom' => 'Nom', 'email' => 'Email', 'telephone' => 'Téléphone',
           'cp' => 'Code postal', 'message' => 'Message'];
$corps = "$type reçue depuis groupepalvertfrance.fr\n\n";
foreach ($champs as $cle => $libelle) {
    if (isset($_POST[$cle]) && trim($_POST[$cle]) !== '') {
        $corps .= $libelle . ' : ' . str_replace(["\r", "\0"], '', trim($_POST[$cle])) . "\n";
    }
}
$sujet = '=?UTF-8?B?' . base64_encode("$type - " . preg_replace('/[\r\n]+/', ' ', $nom)) . '?=';
$entetes = "From: Groupe Palvert France <$expediteur>\r\nReply-To: $email\r\nContent-Type: text/plain; charset=UTF-8\r\n";
mail($destinataire, $sujet, $corps, $entetes);
header('Location: /merci/');
