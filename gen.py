#!/usr/bin/env python3
# Gera privacy/dailyx/index.html e policies/dailyx/index.html (7 idiomas cada)
import os, html

EMAIL = "supportforge9@gmail.com"
DEV = "forge9 studios"
APP = "DailyX"
DATE = {"en": "December 17, 2026", "pt-BR": "17 de dezembro de 2026", "pt-PT": "17 de dezembro de 2026",
        "es": "17 de diciembre de 2026", "fr": "17 décembre 2026", "de": "17. Dezember 2026", "it": "17 dicembre 2026"}
LANGS = [("en", "English"), ("pt-BR", "Português (Brasil)"), ("pt-PT", "Português (Portugal)"),
         ("es", "Español"), ("fr", "Français"), ("de", "Deutsch"), ("it", "Italiano")]
UI = {
 "en": ("Privacy Policy", "Terms of Use", "Last updated", "Language"),
 "pt-BR": ("Política de Privacidade", "Termos de Uso", "Última atualização", "Idioma"),
 "pt-PT": ("Política de Privacidade", "Termos de Utilização", "Última atualização", "Idioma"),
 "es": ("Política de Privacidad", "Términos de Uso", "Última actualización", "Idioma"),
 "fr": ("Politique de confidentialité", "Conditions d'utilisation", "Dernière mise à jour", "Langue"),
 "de": ("Datenschutzerklärung", "Nutzungsbedingungen", "Zuletzt aktualisiert", "Sprache"),
 "it": ("Informativa sulla privacy", "Termini di utilizzo", "Ultimo aggiornamento", "Lingua"),
}
M = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
GP = '<a href="https://policies.google.com/privacy">Google Privacy Policy</a>'
GT = '<a href="https://policies.google.com/technologies/partner-sites">'

# Textos novos (dez/2026) da Política de Privacidade e dos Termos de Uso do DailyX,
# no modelo do Melodyx e ajustados à realidade do DailyX. Usa APP, DEV, M, GP, GT de gen.py.
def B(*items): return "".join(f"<br>• {i}" for i in items)

PRIVACY = {
"en": [
 ("Who we are", f"{APP} is a daily puzzle game developed and offered by {DEV}, based in Brasília/DF, Brazil (“we”, “the app”). This policy explains what information is handled when you use the app, how it is used and what your rights are. Contact: {M}."),
 ("Information stored on your device", f"{APP} has no account of its own and we do not run servers that receive your data. Your progress, streaks, stars, shields, achievements, statistics and settings are stored only on your device. We do not ask for your name, e-mail or phone number."),
 ("Google Play Games (optional)", f"If you sign in with Google Play Games, Google handles your Play Games profile (player name, avatar and player ID), the achievements you unlock and the times you submit to the leaderboards. Your progress may also be backed up as a saved game in your Google account, so you can restore it on another device. This is processed by Google under the {GP}. You can play without signing in."),
 ("Advertising", f"The app is free and shows ads through Google AdMob. AdMob may collect the advertising ID, device and app information, IP address (used for approximate location), ad interactions and diagnostic data to serve, measure and protect ads and prevent fraud. Where the law requires it (for example in the EEA, UK and Switzerland), you will be asked for consent before personalized ads are shown, and you can change your choice later in the app settings. You can reset or delete your advertising ID in your Android settings. Learn more: {GT}how Google uses data</a>."),
 ("Notifications", "If you turn them on, the daily reminder and the streak-at-risk alert are scheduled on your device. No data is sent to us to create them, and you can turn them off at any time in the app settings or in Android."),
 ("Sharing your results", "Share cards are created on your device. They are only sent where you choose, through the Android share menu, and we do not receive a copy."),
 ("Other Google Play services", "The app uses Google Play to ask for a rating (in-app review) and to offer updates (in-app updates). These features are run by Google under its own terms and policies."),
 ("How we use information", "Information is used to:" + B("run the game and keep your progress, streaks and statistics", "show your achievements and leaderboard times in Google Play Games, if you sign in", "show and measure ads and prevent fraud", "send the reminders you turn on", "improve the app and fix problems")),
 ("Legal bases", "Performance of the service, our legitimate interests and, where required, your consent (Brazilian LGPD, EU/UK GDPR and equivalent laws)."),
 ("Third-party services", "The app uses the following services, each with its own privacy policy:" + B("Google AdMob and User Messaging Platform — ads and consent", "Google Play Games — sign-in, achievements, leaderboards and saved game", "Google Play — rating and updates")),
 ("Children's privacy", "The app is not directed to children under 13 and we do not knowingly collect personal information from them. If you are a parent or guardian and believe a child has provided data, contact us and we will take appropriate action."),
 ("Retention and deletion", "Data on your device stays there until you clear the app data or uninstall it. Data held by Google (Play Games, AdMob) follows Google's retention rules and can be managed or deleted in your Google account, including your Play Games profile and saved games. Since we do not keep an account for you, there is no account to delete with us."),
 ("Your rights", f"Depending on where you live, you may request confirmation, access, correction, deletion, portability or information about the use of your data, and withdraw consent. Write to {M}; we will reply within the legal deadlines. You may also contact your data protection authority (in Brazil, the ANPD)."),
 ("Security", "Data exchanged with third-party services is encrypted in transit. No method is 100% secure, but we use reasonable measures to protect it."),
 ("Changes to this policy", "We may update this policy from time to time. The date at the top shows the latest version; relevant changes will be announced in the app or on the store listing."),
 ("Contact us", f"Questions about this Privacy Policy: {M}."),
],
"pt-BR": [
 ("Quem somos", f"O {APP} é um jogo de desafios diários desenvolvido e oferecido pela {DEV}, com sede em Brasília/DF, Brasil (“nós”, “o app”). Esta política explica quais informações são tratadas quando você usa o app, como são usadas e quais são os seus direitos. Contato: {M}."),
 ("Informações guardadas no seu aparelho", f"O {APP} não tem conta própria e não mantemos servidores que recebam os seus dados. Seu progresso, sequências, estrelas, escudos, conquistas, estatísticas e configurações ficam salvos apenas no seu aparelho. Não pedimos seu nome, e-mail nem telefone."),
 ("Google Play Games (opcional)", f"Se você entrar com o Google Play Games, o Google trata o seu perfil do Play Games (nome de jogador, avatar e ID de jogador), as conquistas que você desbloqueia e os tempos que você envia aos placares. Seu progresso também pode ser guardado como jogo salvo na sua conta Google, para você recuperá-lo em outro aparelho. Esse tratamento é feito pelo Google conforme a {GP}. Você pode jogar sem entrar."),
 ("Publicidade", f"O app é gratuito e exibe anúncios do Google AdMob. O AdMob pode coletar o ID de publicidade, informações do aparelho e do app, endereço IP (usado para localização aproximada), interações com anúncios e dados de diagnóstico para exibir, medir e proteger os anúncios e evitar fraudes. Onde a lei exigir (por exemplo, no Espaço Econômico Europeu, Reino Unido e Suíça), seu consentimento será pedido antes de anúncios personalizados, e você pode mudar sua escolha depois nos Ajustes do app. Você pode redefinir ou excluir o ID de publicidade nas configurações do Android. Saiba mais: {GT}como o Google usa os dados</a>."),
 ("Notificações", "Se você ativar, o lembrete diário e o aviso de sequência em risco são agendados no seu aparelho. Nenhum dado é enviado a nós para isso, e você pode desligá-los a qualquer momento nos Ajustes do app ou no Android."),
 ("Compartilhamento de resultados", "Os cartões de compartilhar são gerados no seu aparelho. Eles só vão para onde você escolher, pelo menu de compartilhamento do Android, e nós não recebemos cópia."),
 ("Outros serviços do Google Play", "O app usa o Google Play para pedir uma avaliação (avaliação no app) e oferecer atualizações (atualização no app). Esses recursos são operados pelo Google, conforme os termos e políticas dele."),
 ("Como usamos as informações", "As informações são usadas para:" + B("fazer o jogo funcionar e manter seu progresso, sequências e estatísticas", "mostrar suas conquistas e tempos nos placares do Google Play Games, se você entrar", "exibir e medir anúncios e evitar fraudes", "enviar os lembretes que você ativar", "melhorar o app e corrigir problemas")),
 ("Bases legais", "Execução do serviço, legítimo interesse e, quando exigido, consentimento (LGPD, RGPD/GDPR e leis equivalentes)."),
 ("Serviços de terceiros", "O app usa os seguintes serviços, cada um com sua própria política de privacidade:" + B("Google AdMob e User Messaging Platform — anúncios e consentimento", "Google Play Games — login, conquistas, placares e jogo salvo", "Google Play — avaliação e atualizações")),
 ("Privacidade de crianças", "O app não é destinado a menores de 13 anos e não coletamos intencionalmente informações pessoais deles. Se você é pai, mãe ou responsável e acredita que uma criança forneceu dados, fale conosco para tomarmos as providências cabíveis."),
 ("Retenção e exclusão", "Os dados do aparelho ficam nele até você limpar os dados do app ou desinstalá-lo. Os dados mantidos pelo Google (Play Games, AdMob) seguem as regras de retenção do Google e podem ser gerenciados ou excluídos na sua conta Google, inclusive o perfil do Play Games e os jogos salvos. Como não mantemos conta sua, não há conta a excluir conosco."),
 ("Seus direitos", f"Você pode solicitar confirmação, acesso, correção, eliminação, portabilidade e informações sobre o uso dos seus dados, além de revogar o consentimento (art. 18 da LGPD). Escreva para {M}; responderemos nos prazos legais. Você também pode recorrer à ANPD."),
 ("Segurança", "Os dados trocados com serviços de terceiros são criptografados em trânsito. Nenhum método é 100% seguro, mas adotamos medidas razoáveis de proteção."),
 ("Alterações nesta política", "Podemos atualizar esta política de tempos em tempos. A data no topo indica a versão mais recente; mudanças relevantes serão informadas no app ou na página da loja."),
 ("Fale conosco", f"Dúvidas sobre esta Política de Privacidade: {M}."),
],
"pt-PT": [
 ("Quem somos", f"O {APP} é um jogo de desafios diários desenvolvido e disponibilizado pela {DEV}, com sede em Brasília/DF, Brasil (“nós”, “a aplicação”). Esta política explica que informações são tratadas quando utiliza a aplicação, como são usadas e quais são os seus direitos. Contacto: {M}."),
 ("Informações guardadas no seu dispositivo", f"O {APP} não tem conta própria e não mantemos servidores que recebam os seus dados. O seu progresso, sequências, estrelas, escudos, conquistas, estatísticas e definições ficam guardados apenas no seu dispositivo. Não pedimos o seu nome, e-mail nem telefone."),
 ("Google Play Games (opcional)", f"Se iniciar sessão com o Google Play Games, a Google trata o seu perfil do Play Games (nome de jogador, avatar e ID de jogador), as conquistas que desbloqueia e os tempos que envia para as tabelas de classificação. O seu progresso também pode ser guardado como jogo guardado na sua conta Google, para o recuperar noutro dispositivo. Este tratamento é feito pela Google de acordo com a {GP}. Pode jogar sem iniciar sessão."),
 ("Publicidade", f"A aplicação é gratuita e apresenta anúncios do Google AdMob. O AdMob pode recolher o ID de publicidade, informações do dispositivo e da aplicação, endereço IP (usado para localização aproximada), interações com anúncios e dados de diagnóstico para apresentar, medir e proteger os anúncios e evitar fraudes. Onde a lei o exigir (por exemplo, no Espaço Económico Europeu, Reino Unido e Suíça), o seu consentimento será pedido antes de anúncios personalizados, e pode alterar a sua escolha mais tarde nas Definições da aplicação. Pode repor ou eliminar o ID de publicidade nas definições do Android. Saiba mais: {GT}como a Google usa os dados</a>."),
 ("Notificações", "Se as ativar, o lembrete diário e o aviso de sequência em risco são agendados no seu dispositivo. Nenhum dado nos é enviado para isso, e pode desligá-los a qualquer momento nas Definições da aplicação ou no Android."),
 ("Partilha de resultados", "Os cartões de partilha são gerados no seu dispositivo. Só vão para onde escolher, através do menu de partilha do Android, e nós não recebemos cópia."),
 ("Outros serviços do Google Play", "A aplicação usa o Google Play para pedir uma avaliação (avaliação na aplicação) e oferecer atualizações (atualização na aplicação). Estes recursos são operados pela Google, de acordo com os termos e políticas dela."),
 ("Como usamos as informações", "As informações são usadas para:" + B("fazer o jogo funcionar e manter o seu progresso, sequências e estatísticas", "mostrar as suas conquistas e tempos nas tabelas do Google Play Games, se iniciar sessão", "apresentar e medir anúncios e evitar fraudes", "enviar os lembretes que ativar", "melhorar a aplicação e corrigir problemas")),
 ("Fundamentos jurídicos", "Execução do serviço, interesses legítimos e, quando exigido, consentimento (RGPD, LGPD e leis equivalentes)."),
 ("Serviços de terceiros", "A aplicação usa os seguintes serviços, cada um com a sua própria política de privacidade:" + B("Google AdMob e User Messaging Platform — anúncios e consentimento", "Google Play Games — início de sessão, conquistas, tabelas de classificação e jogo guardado", "Google Play — avaliação e atualizações")),
 ("Privacidade das crianças", "A aplicação não se destina a menores de 13 anos e não recolhemos intencionalmente informações pessoais deles. Se é pai, mãe ou encarregado de educação e acredita que uma criança forneceu dados, contacte-nos para tomarmos as medidas adequadas."),
 ("Conservação e eliminação", "Os dados do dispositivo ficam nele até limpar os dados da aplicação ou desinstalá-la. Os dados mantidos pela Google (Play Games, AdMob) seguem as regras de conservação da Google e podem ser geridos ou eliminados na sua conta Google, incluindo o perfil do Play Games e os jogos guardados. Como não mantemos uma conta sua, não há conta a eliminar connosco."),
 ("Os seus direitos", f"Pode pedir acesso, retificação, apagamento, portabilidade e informações sobre o uso dos seus dados, bem como retirar o consentimento. Escreva para {M}; responderemos nos prazos legais. Pode também apresentar reclamação à autoridade de proteção de dados (em Portugal, a CNPD)."),
 ("Segurança", "Os dados trocados com serviços de terceiros são cifrados em trânsito. Nenhum método é 100% seguro, mas adotamos medidas razoáveis de proteção."),
 ("Alterações a esta política", "Podemos atualizar esta política periodicamente. A data no topo indica a versão mais recente; alterações relevantes serão comunicadas na aplicação ou na página da loja."),
 ("Contacte-nos", f"Dúvidas sobre esta Política de Privacidade: {M}."),
],
"es": [
 ("Quiénes somos", f"{APP} es un juego de desafíos diarios desarrollado y ofrecido por {DEV}, con sede en Brasilia/DF, Brasil (“nosotros”, “la app”). Esta política explica qué información se trata cuando usas la app, cómo se usa y cuáles son tus derechos. Contacto: {M}."),
 ("Información guardada en tu dispositivo", f"{APP} no tiene cuenta propia y no mantenemos servidores que reciban tus datos. Tu progreso, rachas, estrellas, escudos, logros, estadísticas y ajustes se guardan solo en tu dispositivo. No pedimos tu nombre, correo ni teléfono."),
 ("Google Play Juegos (opcional)", f"Si inicias sesión con Google Play Juegos, Google trata tu perfil de Play Juegos (nombre de jugador, avatar e ID de jugador), los logros que desbloqueas y los tiempos que envías a las clasificaciones. Tu progreso también puede guardarse como partida guardada en tu cuenta de Google, para recuperarlo en otro dispositivo. Google lo trata según la {GP}. Puedes jugar sin iniciar sesión."),
 ("Publicidad", f"La app es gratuita y muestra anuncios de Google AdMob. AdMob puede recopilar el ID de publicidad, información del dispositivo y de la app, la dirección IP (usada para la ubicación aproximada), interacciones con anuncios y datos de diagnóstico para mostrar, medir y proteger los anuncios y evitar fraudes. Donde la ley lo exija (por ejemplo, en el Espacio Económico Europeo, el Reino Unido y Suiza), se te pedirá consentimiento antes de mostrar anuncios personalizados, y puedes cambiar tu elección después en los Ajustes de la app. Puedes restablecer o eliminar tu ID de publicidad en los ajustes de Android. Más información: {GT}cómo usa Google los datos</a>."),
 ("Notificaciones", "Si los activas, el recordatorio diario y el aviso de racha en riesgo se programan en tu dispositivo. No se nos envía ningún dato para ello, y puedes desactivarlos en cualquier momento en los Ajustes de la app o en Android."),
 ("Compartir resultados", "Las tarjetas para compartir se crean en tu dispositivo. Solo se envían adonde tú elijas, mediante el menú de compartir de Android, y no recibimos ninguna copia."),
 ("Otros servicios de Google Play", "La app usa Google Play para pedir una valoración (reseña en la app) y ofrecer actualizaciones (actualización en la app). Estas funciones las opera Google según sus propios términos y políticas."),
 ("Cómo usamos la información", "La información se usa para:" + B("hacer funcionar el juego y conservar tu progreso, rachas y estadísticas", "mostrar tus logros y tiempos en las clasificaciones de Google Play Juegos, si inicias sesión", "mostrar y medir anuncios y evitar fraudes", "enviar los recordatorios que actives", "mejorar la app y corregir problemas")),
 ("Bases legales", "Ejecución del servicio, interés legítimo y, cuando se exija, consentimiento (RGPD, LGPD de Brasil y leyes equivalentes)."),
 ("Servicios de terceros", "La app usa los siguientes servicios, cada uno con su propia política de privacidad:" + B("Google AdMob y User Messaging Platform — anuncios y consentimiento", "Google Play Juegos — inicio de sesión, logros, clasificaciones y partida guardada", "Google Play — valoraciones y actualizaciones")),
 ("Privacidad de los menores", "La app no está dirigida a menores de 13 años y no recopilamos intencionadamente su información personal. Si eres madre, padre o tutor y crees que un menor nos ha facilitado datos, contáctanos para tomar las medidas oportunas."),
 ("Conservación y eliminación", "Los datos del dispositivo permanecen en él hasta que borres los datos de la app o la desinstales. Los datos que conserva Google (Play Juegos, AdMob) siguen sus reglas de conservación y se pueden gestionar o eliminar en tu cuenta de Google, incluido el perfil de Play Juegos y las partidas guardadas. Como no mantenemos una cuenta tuya, no hay cuenta que eliminar con nosotros."),
 ("Tus derechos", f"Según donde vivas, puedes solicitar acceso, rectificación, supresión, portabilidad o información sobre el uso de tus datos, y retirar tu consentimiento. Escribe a {M}; responderemos en los plazos legales. También puedes acudir a tu autoridad de protección de datos (en España, la AEPD)."),
 ("Seguridad", "Los datos intercambiados con servicios de terceros se cifran en tránsito. Ningún método es 100 % seguro, pero aplicamos medidas razonables de protección."),
 ("Cambios en esta política", "Podemos actualizar esta política de vez en cuando. La fecha en la parte superior indica la versión más reciente; los cambios relevantes se anunciarán en la app o en la ficha de la tienda."),
 ("Contacto", f"Dudas sobre esta Política de Privacidad: {M}."),
],
"fr": [
 ("Qui sommes-nous", f"{APP} est un jeu de défis quotidiens développé et proposé par {DEV}, basé à Brasília/DF, Brésil (« nous », « l'application »). Cette politique explique quelles informations sont traitées lorsque vous utilisez l'application, comment elles sont utilisées et quels sont vos droits. Contact : {M}."),
 ("Informations stockées sur votre appareil", f"{APP} n'a pas de compte propre et nous n'exploitons pas de serveurs qui reçoivent vos données. Votre progression, vos séries, étoiles, boucliers, succès, statistiques et réglages sont stockés uniquement sur votre appareil. Nous ne demandons ni votre nom, ni votre e-mail, ni votre téléphone."),
 ("Google Play Jeux (facultatif)", f"Si vous vous connectez avec Google Play Jeux, Google traite votre profil Play Jeux (nom de joueur, avatar et ID de joueur), les succès que vous débloquez et les temps que vous envoyez aux classements. Votre progression peut aussi être sauvegardée comme partie enregistrée dans votre compte Google, pour la récupérer sur un autre appareil. Ce traitement est effectué par Google selon les {GP}. Vous pouvez jouer sans vous connecter."),
 ("Publicité", f"L'application est gratuite et affiche des annonces Google AdMob. AdMob peut collecter l'identifiant publicitaire, des informations sur l'appareil et l'application, l'adresse IP (utilisée pour une localisation approximative), les interactions avec les annonces et des données de diagnostic afin de diffuser, mesurer et protéger les annonces et prévenir la fraude. Lorsque la loi l'exige (par exemple dans l'EEE, au Royaume-Uni et en Suisse), votre consentement sera demandé avant toute annonce personnalisée, et vous pourrez modifier votre choix plus tard dans les Réglages de l'application. Vous pouvez réinitialiser ou supprimer votre identifiant publicitaire dans les paramètres Android. En savoir plus : {GT}comment Google utilise les données</a>."),
 ("Notifications", "Si vous les activez, le rappel quotidien et l'alerte de série en danger sont programmés sur votre appareil. Aucune donnée ne nous est envoyée pour cela, et vous pouvez les désactiver à tout moment dans les Réglages de l'application ou dans Android."),
 ("Partage des résultats", "Les cartes de partage sont créées sur votre appareil. Elles ne sont envoyées que là où vous le choisissez, via le menu de partage d'Android, et nous n'en recevons aucune copie."),
 ("Autres services Google Play", "L'application utilise Google Play pour demander une note (avis dans l'application) et proposer des mises à jour (mise à jour dans l'application). Ces fonctions sont gérées par Google selon ses propres conditions et règles."),
 ("Utilisation des informations", "Les informations servent à :" + B("faire fonctionner le jeu et conserver votre progression, vos séries et statistiques", "afficher vos succès et vos temps dans les classements Google Play Jeux, si vous vous connectez", "diffuser et mesurer les annonces et prévenir la fraude", "envoyer les rappels que vous activez", "améliorer l'application et corriger les problèmes")),
 ("Bases légales", "Exécution du service, intérêts légitimes et, lorsque c'est requis, consentement (RGPD, LGPD brésilienne et lois équivalentes)."),
 ("Services tiers", "L'application utilise les services suivants, chacun ayant sa propre politique de confidentialité :" + B("Google AdMob et User Messaging Platform — publicité et consentement", "Google Play Jeux — connexion, succès, classements et partie enregistrée", "Google Play — notes et mises à jour")),
 ("Protection des enfants", "L'application ne s'adresse pas aux enfants de moins de 13 ans et nous ne collectons pas sciemment leurs informations personnelles. Si vous êtes parent ou tuteur et pensez qu'un enfant nous a fourni des données, contactez-nous et nous prendrons les mesures appropriées."),
 ("Conservation et suppression", "Les données de l'appareil y restent jusqu'à ce que vous effaciez les données de l'application ou la désinstalliez. Les données conservées par Google (Play Jeux, AdMob) suivent ses règles de conservation et peuvent être gérées ou supprimées dans votre compte Google, y compris le profil Play Jeux et les parties enregistrées. Comme nous ne gérons pas de compte à votre nom, il n'y a pas de compte à supprimer chez nous."),
 ("Vos droits", f"Selon votre lieu de résidence, vous pouvez demander l'accès, la rectification, l'effacement, la portabilité ou des informations sur l'utilisation de vos données, et retirer votre consentement. Écrivez à {M} ; nous répondrons dans les délais légaux. Vous pouvez aussi saisir votre autorité de protection des données (en France, la CNIL)."),
 ("Sécurité", "Les données échangées avec des services tiers sont chiffrées en transit. Aucune méthode n'est sûre à 100 %, mais nous appliquons des mesures de protection raisonnables."),
 ("Modifications de cette politique", "Nous pouvons mettre à jour cette politique de temps à autre. La date en haut indique la version la plus récente ; les changements importants seront annoncés dans l'application ou sur la fiche du store."),
 ("Nous contacter", f"Questions sur cette Politique de confidentialité : {M}."),
],
"de": [
 ("Wer wir sind", f"{APP} ist ein Spiel mit täglichen Rätseln, entwickelt und angeboten von {DEV} mit Sitz in Brasília/DF, Brasilien („wir“, „die App“). Diese Erklärung beschreibt, welche Informationen bei der Nutzung der App verarbeitet werden, wofür sie verwendet werden und welche Rechte du hast. Kontakt: {M}."),
 ("Auf deinem Gerät gespeicherte Informationen", f"{APP} hat kein eigenes Konto, und wir betreiben keine Server, die deine Daten empfangen. Dein Fortschritt, deine Serien, Sterne, Schilde, Erfolge, Statistiken und Einstellungen werden nur auf deinem Gerät gespeichert. Wir fragen weder nach deinem Namen noch nach E-Mail oder Telefonnummer."),
 ("Google Play Spiele (optional)", f"Wenn du dich mit Google Play Spiele anmeldest, verarbeitet Google dein Play-Spiele-Profil (Spielername, Avatar und Spieler-ID), die Erfolge, die du freischaltest, und die Zeiten, die du an die Bestenlisten sendest. Dein Fortschritt kann außerdem als gespeichertes Spiel in deinem Google-Konto gesichert werden, damit du ihn auf einem anderen Gerät wiederherstellen kannst. Die Verarbeitung erfolgt durch Google gemäß der {GP}. Du kannst auch ohne Anmeldung spielen."),
 ("Werbung", f"Die App ist kostenlos und zeigt Anzeigen über Google AdMob. AdMob kann die Werbe-ID, Geräte- und App-Informationen, die IP-Adresse (für den ungefähren Standort), Interaktionen mit Anzeigen und Diagnosedaten erfassen, um Anzeigen auszuliefern, zu messen, zu schützen und Betrug zu verhindern. Wo es gesetzlich vorgeschrieben ist (z. B. im EWR, im Vereinigten Königreich und in der Schweiz), wirst du vor personalisierter Werbung um deine Einwilligung gebeten und kannst deine Wahl später in den Einstellungen der App ändern. Du kannst deine Werbe-ID in den Android-Einstellungen zurücksetzen oder löschen. Mehr dazu: {GT}wie Google Daten verwendet</a>."),
 ("Benachrichtigungen", "Wenn du sie aktivierst, werden die tägliche Erinnerung und der Hinweis auf eine gefährdete Serie auf deinem Gerät geplant. Dafür werden keine Daten an uns gesendet, und du kannst sie jederzeit in den Einstellungen der App oder in Android ausschalten."),
 ("Ergebnisse teilen", "Teilen-Karten werden auf deinem Gerät erstellt. Sie werden nur dorthin gesendet, wohin du sie über das Android-Teilen-Menü schickst, und wir erhalten keine Kopie."),
 ("Weitere Google-Play-Dienste", "Die App nutzt Google Play, um nach einer Bewertung zu fragen (In-App-Bewertung) und Updates anzubieten (In-App-Update). Diese Funktionen werden von Google gemäß dessen eigenen Bedingungen und Richtlinien betrieben."),
 ("Wofür wir Informationen nutzen", "Die Informationen werden verwendet, um:" + B("das Spiel auszuführen und deinen Fortschritt, deine Serien und Statistiken zu speichern", "deine Erfolge und Zeiten in den Bestenlisten von Google Play Spiele anzuzeigen, wenn du dich anmeldest", "Anzeigen auszuliefern und zu messen und Betrug zu verhindern", "die Erinnerungen zu senden, die du aktivierst", "die App zu verbessern und Fehler zu beheben")),
 ("Rechtsgrundlagen", "Erfüllung des Dienstes, berechtigte Interessen und, wo erforderlich, deine Einwilligung (DSGVO, brasilianisches LGPD und vergleichbare Gesetze)."),
 ("Dienste Dritter", "Die App nutzt folgende Dienste, jeweils mit eigener Datenschutzerklärung:" + B("Google AdMob und User Messaging Platform — Werbung und Einwilligung", "Google Play Spiele — Anmeldung, Erfolge, Bestenlisten und gespeichertes Spiel", "Google Play — Bewertungen und Updates")),
 ("Datenschutz von Kindern", "Die App richtet sich nicht an Kinder unter 13 Jahren, und wir erheben wissentlich keine personenbezogenen Daten von ihnen. Wenn du Elternteil oder Erziehungsberechtigter bist und glaubst, dass ein Kind uns Daten übermittelt hat, kontaktiere uns, damit wir geeignete Maßnahmen ergreifen."),
 ("Speicherdauer und Löschung", "Die Daten auf dem Gerät bleiben dort, bis du die App-Daten löschst oder die App deinstallierst. Bei Google gespeicherte Daten (Play Spiele, AdMob) unterliegen den Aufbewahrungsregeln von Google und können in deinem Google-Konto verwaltet oder gelöscht werden, einschließlich des Play-Spiele-Profils und gespeicherter Spiele. Da wir kein Konto für dich führen, gibt es bei uns kein Konto zu löschen."),
 ("Deine Rechte", f"Je nach Wohnort kannst du Auskunft, Berichtigung, Löschung, Datenübertragbarkeit oder Informationen über die Nutzung deiner Daten verlangen und deine Einwilligung widerrufen. Schreib an {M}; wir antworten innerhalb der gesetzlichen Fristen. Du kannst dich auch an deine Datenschutzaufsichtsbehörde wenden."),
 ("Sicherheit", "Mit Diensten Dritter ausgetauschte Daten werden bei der Übertragung verschlüsselt. Keine Methode ist 100 % sicher, aber wir treffen angemessene Schutzmaßnahmen."),
 ("Änderungen dieser Erklärung", "Wir können diese Erklärung von Zeit zu Zeit aktualisieren. Das Datum oben zeigt die aktuelle Fassung; wichtige Änderungen werden in der App oder im Store-Eintrag angekündigt."),
 ("Kontakt", f"Fragen zu dieser Datenschutzerklärung: {M}."),
],
"it": [
 ("Chi siamo", f"{APP} è un gioco di sfide quotidiane sviluppato e offerto da {DEV}, con sede a Brasília/DF, Brasile (“noi”, “l'app”). Questa informativa spiega quali informazioni vengono trattate quando usi l'app, come vengono usate e quali sono i tuoi diritti. Contatto: {M}."),
 ("Informazioni salvate sul tuo dispositivo", f"{APP} non ha un account proprio e non gestiamo server che ricevono i tuoi dati. Progressi, serie, stelle, scudi, obiettivi, statistiche e impostazioni sono salvati solo sul tuo dispositivo. Non chiediamo nome, e-mail né numero di telefono."),
 ("Google Play Giochi (facoltativo)", f"Se accedi con Google Play Giochi, Google tratta il tuo profilo Play Giochi (nome giocatore, avatar e ID giocatore), gli obiettivi che sblocchi e i tempi che invii alle classifiche. I tuoi progressi possono anche essere salvati come partita salvata nel tuo account Google, per recuperarli su un altro dispositivo. Il trattamento è svolto da Google secondo le {GP}. Puoi giocare senza accedere."),
 ("Pubblicità", f"L'app è gratuita e mostra annunci tramite Google AdMob. AdMob può raccogliere l'ID pubblicità, informazioni sul dispositivo e sull'app, l'indirizzo IP (usato per la posizione approssimativa), le interazioni con gli annunci e dati diagnostici per mostrare, misurare e proteggere gli annunci e prevenire frodi. Dove la legge lo richiede (ad esempio nel SEE, nel Regno Unito e in Svizzera), ti verrà chiesto il consenso prima degli annunci personalizzati e potrai cambiare la tua scelta in seguito nelle Impostazioni dell'app. Puoi reimpostare o eliminare l'ID pubblicità nelle impostazioni di Android. Scopri di più: {GT}come Google usa i dati</a>."),
 ("Notifiche", "Se li attivi, il promemoria giornaliero e l'avviso di serie a rischio vengono programmati sul tuo dispositivo. Non ci viene inviato alcun dato per questo, e puoi disattivarli in qualsiasi momento nelle Impostazioni dell'app o in Android."),
 ("Condivisione dei risultati", "Le schede da condividere vengono create sul tuo dispositivo. Vengono inviate solo dove scegli tu, tramite il menu di condivisione di Android, e non ne riceviamo alcuna copia."),
 ("Altri servizi Google Play", "L'app usa Google Play per chiedere una valutazione (recensione in-app) e offrire aggiornamenti (aggiornamento in-app). Queste funzioni sono gestite da Google secondo i suoi termini e le sue norme."),
 ("Come usiamo le informazioni", "Le informazioni servono a:" + B("far funzionare il gioco e conservare progressi, serie e statistiche", "mostrare i tuoi obiettivi e tempi nelle classifiche di Google Play Giochi, se accedi", "mostrare e misurare gli annunci e prevenire frodi", "inviare i promemoria che attivi", "migliorare l'app e correggere problemi")),
 ("Basi giuridiche", "Esecuzione del servizio, legittimo interesse e, quando richiesto, consenso (GDPR, LGPD brasiliana e leggi equivalenti)."),
 ("Servizi di terze parti", "L'app usa i seguenti servizi, ciascuno con la propria informativa sulla privacy:" + B("Google AdMob e User Messaging Platform — pubblicità e consenso", "Google Play Giochi — accesso, obiettivi, classifiche e partita salvata", "Google Play — valutazioni e aggiornamenti")),
 ("Privacy dei minori", "L'app non è rivolta ai minori di 13 anni e non raccogliamo consapevolmente le loro informazioni personali. Se sei un genitore o tutore e ritieni che un minore ci abbia fornito dati, contattaci e adotteremo le misure opportune."),
 ("Conservazione ed eliminazione", "I dati sul dispositivo vi restano finché non cancelli i dati dell'app o la disinstalli. I dati conservati da Google (Play Giochi, AdMob) seguono le regole di conservazione di Google e possono essere gestiti o eliminati nel tuo account Google, inclusi il profilo Play Giochi e le partite salvate. Poiché non gestiamo un tuo account, non c'è nessun account da eliminare presso di noi."),
 ("I tuoi diritti", f"A seconda del luogo in cui vivi, puoi chiedere accesso, rettifica, cancellazione, portabilità o informazioni sull'uso dei tuoi dati, e revocare il consenso. Scrivi a {M}; risponderemo entro i termini di legge. Puoi anche rivolgerti alla tua autorità per la protezione dei dati (in Italia, il Garante Privacy)."),
 ("Sicurezza", "I dati scambiati con servizi di terze parti sono cifrati durante la trasmissione. Nessun metodo è sicuro al 100%, ma adottiamo misure di protezione ragionevoli."),
 ("Modifiche a questa informativa", "Possiamo aggiornare questa informativa di tanto in tanto. La data in alto indica la versione più recente; le modifiche rilevanti saranno comunicate nell'app o nella scheda dello store."),
 ("Contattaci", f"Domande su questa Informativa sulla privacy: {M}."),
],
}

TERMS = {
"en": [
 ("The service", f"{APP} is developed and offered by {DEV}, based in Brasília/DF, Brazil. By downloading or using the app you agree to these Terms of Use; if you do not agree, do not use it. {APP} offers free daily puzzles, the same for every player each day, supported by advertising. Games, levels and features may change, be added or be removed over time."),
 ("Account and Google Play Games", f"{APP} does not require an account. Signing in with Google Play Games is optional and is subject to Google's terms; you are responsible for your Google account."),
 ("License", "We grant you a personal, non-exclusive, non-transferable and revocable license to use the app on your devices for non-commercial purposes."),
 ("Acceptable use", "You agree not to copy, modify, decompile or reverse engineer the app; use bots, scripts or other automated tools; manipulate results, achievements or leaderboards; interfere with ads; or use the app for any unlawful purpose. Leaderboard entries obtained this way may be removed."),
 ("Advertising", "The app shows ads through Google AdMob. Where the law requires it, your consent is asked before personalized ads, and you can change your choice in the app settings."),
 ("Third-party services", "The app relies on Google Play, Google Play Games and Google AdMob, which are governed by their own terms and policies. We are not responsible for third-party services."),
 ("Progress and availability", "Progress is stored on your device and, if you sign in, may be backed up to Google Play Games. We do not guarantee that the app will be uninterrupted or error-free, or that streaks and progress will never be lost, for example after clearing the app data or changing devices without signing in."),
 ("Intellectual property", f"The app, including its name, brand, puzzles, word lists, interface, icons and code, belongs to {DEV} or its licensors. These Terms do not transfer any of these rights to you."),
 ("Disclaimer", "The app is provided “as is” and “as available”, without warranties of any kind, to the extent permitted by law."),
 ("Limitation of liability", "To the extent permitted by law, we are not liable for indirect, incidental or consequential damages arising from the use of the app. Nothing in these Terms limits rights granted to you by consumer law that cannot be waived."),
 ("Termination", "You may stop using the app at any time by uninstalling it. We may suspend or end access in case of a breach of these Terms."),
 ("Changes to these terms", "We may update these Terms from time to time; the date at the top shows the latest version. Continued use of the app after changes means acceptance."),
 ("Governing law and venue", f"These Terms are governed by the laws of Brazil, including the Brazilian Internet Civil Framework (Law 12,965/2014), the Consumer Protection Code (Law 8,078/1990) and, where applicable, the General Data Protection Law (Law 13,709/2018). If you live in Brazil, you keep the right to file a claim in the courts of your domicile. If you live outside Brazil, the courts of Brasília/DF, where {DEV} is based, are chosen, without prejudice to the mandatory consumer protection rules of your country of residence."),
 ("Contact", f"Questions about these Terms: {M}. See also the Privacy Policy, available in the app settings."),
],
"pt-BR": [
 ("O serviço", f"O {APP} é desenvolvido e oferecido pela {DEV}, com sede em Brasília/DF, Brasil. Ao baixar ou usar o app, você concorda com estes Termos de Uso; se não concordar, não use o app. O {APP} oferece desafios diários gratuitos, iguais para todos os jogadores a cada dia, mantidos por publicidade. Jogos, níveis e recursos podem mudar, ser incluídos ou retirados com o tempo."),
 ("Conta e Google Play Games", f"O {APP} não exige conta. Entrar com o Google Play Games é opcional e segue os termos do Google; você é responsável pela sua conta Google."),
 ("Licença", "Concedemos a você uma licença pessoal, não exclusiva, intransferível e revogável para usar o app nos seus aparelhos, para fins não comerciais."),
 ("Uso aceitável", "Você concorda em não copiar, modificar, descompilar ou fazer engenharia reversa do app; usar robôs, scripts ou outras ferramentas automatizadas; manipular resultados, conquistas ou placares; interferir nos anúncios; ou usar o app para fins ilícitos. Resultados obtidos dessa forma podem ser removidos dos placares."),
 ("Publicidade", "O app exibe anúncios do Google AdMob. Onde a lei exigir, seu consentimento é pedido antes de anúncios personalizados, e você pode mudar sua escolha nos Ajustes do app."),
 ("Serviços de terceiros", "O app depende do Google Play, do Google Play Games e do Google AdMob, que têm termos e políticas próprios. Não nos responsabilizamos por serviços de terceiros."),
 ("Progresso e disponibilidade", "O progresso fica salvo no seu aparelho e, se você entrar, pode ser guardado no Google Play Games. Não garantimos que o app funcione sem interrupções ou erros, nem que sequências e progresso nunca sejam perdidos, por exemplo ao limpar os dados do app ou trocar de aparelho sem ter entrado."),
 ("Propriedade intelectual", f"O app, incluindo o nome, a marca, os desafios, as listas de palavras, a interface, os ícones e o código, pertence à {DEV} ou a seus licenciantes. Estes Termos não transferem nenhum desses direitos a você."),
 ("Isenção de garantias", "O app é fornecido “no estado em que se encontra” e “conforme disponível”, sem garantias de qualquer tipo, na medida permitida pela lei."),
 ("Limitação de responsabilidade", "Na medida permitida pela lei, não respondemos por danos indiretos, incidentais ou consequentes decorrentes do uso do app. Nada nestes Termos limita os direitos assegurados pelo Código de Defesa do Consumidor."),
 ("Encerramento", "Você pode deixar de usar o app a qualquer momento, desinstalando-o. Podemos suspender ou encerrar o acesso em caso de violação destes Termos."),
 ("Alterações nestes termos", "Podemos atualizar estes Termos de tempos em tempos; a data no topo indica a versão mais recente. Continuar usando o app após as alterações significa concordar com elas."),
 ("Legislação aplicável e foro", f"Estes Termos são regidos pelas leis brasileiras, incluindo o Marco Civil da Internet (Lei nº 12.965/2014), o Código de Defesa do Consumidor (Lei nº 8.078/1990) e, no que couber, a Lei Geral de Proteção de Dados (Lei nº 13.709/2018). Se você reside no Brasil, fica assegurado o seu direito de propor ação no foro do seu domicílio. Se você reside fora do Brasil, fica eleito o foro da comarca de Brasília/DF, sede da {DEV}, sem prejuízo das normas obrigatórias de proteção ao consumidor do seu país de residência."),
 ("Contato", f"Dúvidas sobre estes Termos: {M}. Veja também a Política de Privacidade, disponível nos Ajustes do app."),
],
"pt-PT": [
 ("O serviço", f"O {APP} é desenvolvido e disponibilizado pela {DEV}, com sede em Brasília/DF, Brasil. Ao descarregar ou utilizar a aplicação, aceita estes Termos de Utilização; se não concordar, não a utilize. O {APP} oferece desafios diários gratuitos, iguais para todos os jogadores em cada dia, suportados por publicidade. Jogos, níveis e funcionalidades podem mudar, ser incluídos ou retirados ao longo do tempo."),
 ("Conta e Google Play Games", f"O {APP} não exige conta. Iniciar sessão com o Google Play Games é opcional e está sujeito aos termos da Google; é responsável pela sua conta Google."),
 ("Licença", "Concedemos-lhe uma licença pessoal, não exclusiva, intransmissível e revogável para utilizar a aplicação nos seus dispositivos, para fins não comerciais."),
 ("Utilização aceitável", "Compromete-se a não copiar, modificar, descompilar ou fazer engenharia inversa da aplicação; usar robôs, scripts ou outras ferramentas automáticas; manipular resultados, conquistas ou tabelas de classificação; interferir com os anúncios; ou usar a aplicação para fins ilícitos. Resultados obtidos desta forma podem ser removidos das tabelas."),
 ("Publicidade", "A aplicação apresenta anúncios do Google AdMob. Onde a lei o exigir, o seu consentimento é pedido antes de anúncios personalizados, e pode alterar a sua escolha nas Definições da aplicação."),
 ("Serviços de terceiros", "A aplicação depende do Google Play, do Google Play Games e do Google AdMob, que têm termos e políticas próprios. Não nos responsabilizamos por serviços de terceiros."),
 ("Progresso e disponibilidade", "O progresso fica guardado no seu dispositivo e, se iniciar sessão, pode ser guardado no Google Play Games. Não garantimos que a aplicação funcione sem interrupções ou erros, nem que sequências e progresso nunca sejam perdidos, por exemplo ao limpar os dados da aplicação ou mudar de dispositivo sem ter iniciado sessão."),
 ("Propriedade intelectual", f"A aplicação, incluindo o nome, a marca, os desafios, as listas de palavras, a interface, os ícones e o código, pertence à {DEV} ou aos seus licenciantes. Estes Termos não lhe transferem nenhum destes direitos."),
 ("Exclusão de garantias", "A aplicação é fornecida “tal como está” e “conforme disponível”, sem garantias de qualquer tipo, na medida permitida por lei."),
 ("Limitação de responsabilidade", "Na medida permitida por lei, não respondemos por danos indiretos, incidentais ou consequenciais decorrentes da utilização da aplicação. Nada nestes Termos limita os direitos que a lei de defesa do consumidor lhe confere e que não podem ser afastados."),
 ("Cessação", "Pode deixar de utilizar a aplicação a qualquer momento, desinstalando-a. Podemos suspender ou terminar o acesso em caso de violação destes Termos."),
 ("Alterações a estes termos", "Podemos atualizar estes Termos periodicamente; a data no topo indica a versão mais recente. Continuar a utilizar a aplicação após as alterações significa aceitá-las."),
 ("Lei aplicável e foro", f"Estes Termos regem-se pelas leis do Brasil, incluindo o Marco Civil da Internet (Lei n.º 12.965/2014), o Código de Defesa do Consumidor (Lei n.º 8.078/1990) e, no que for aplicável, a Lei Geral de Proteção de Dados (Lei n.º 13.709/2018). Se reside fora do Brasil, fica eleito o foro da comarca de Brasília/DF, sede da {DEV}, sem prejuízo das normas imperativas de proteção do consumidor do seu país de residência."),
 ("Contacto", f"Dúvidas sobre estes Termos: {M}. Consulte também a Política de Privacidade, disponível nas Definições da aplicação."),
],
"es": [
 ("El servicio", f"{APP} es desarrollado y ofrecido por {DEV}, con sede en Brasilia/DF, Brasil. Al descargar o usar la app, aceptas estos Términos de Uso; si no estás de acuerdo, no la uses. {APP} ofrece desafíos diarios gratuitos, iguales para todos los jugadores cada día, financiados con publicidad. Los juegos, niveles y funciones pueden cambiar, añadirse o retirarse con el tiempo."),
 ("Cuenta y Google Play Juegos", f"{APP} no requiere cuenta. Iniciar sesión con Google Play Juegos es opcional y está sujeto a los términos de Google; eres responsable de tu cuenta de Google."),
 ("Licencia", "Te concedemos una licencia personal, no exclusiva, intransferible y revocable para usar la app en tus dispositivos con fines no comerciales."),
 ("Uso aceptable", "Te comprometes a no copiar, modificar, descompilar ni aplicar ingeniería inversa a la app; usar bots, scripts u otras herramientas automatizadas; manipular resultados, logros o clasificaciones; interferir con los anuncios; ni usar la app con fines ilícitos. Los resultados obtenidos de esta forma pueden eliminarse de las clasificaciones."),
 ("Publicidad", "La app muestra anuncios de Google AdMob. Donde la ley lo exija, se pide tu consentimiento antes de mostrar anuncios personalizados, y puedes cambiar tu elección en los Ajustes de la app."),
 ("Servicios de terceros", "La app depende de Google Play, Google Play Juegos y Google AdMob, que se rigen por sus propios términos y políticas. No nos hacemos responsables de servicios de terceros."),
 ("Progreso y disponibilidad", "El progreso se guarda en tu dispositivo y, si inicias sesión, puede guardarse en Google Play Juegos. No garantizamos que la app funcione sin interrupciones ni errores, ni que las rachas y el progreso nunca se pierdan, por ejemplo al borrar los datos de la app o cambiar de dispositivo sin haber iniciado sesión."),
 ("Propiedad intelectual", f"La app, incluidos el nombre, la marca, los desafíos, las listas de palabras, la interfaz, los iconos y el código, pertenece a {DEV} o a sus licenciantes. Estos Términos no te transfieren ninguno de estos derechos."),
 ("Exención de garantías", "La app se ofrece “tal cual” y “según disponibilidad”, sin garantías de ningún tipo, en la medida permitida por la ley."),
 ("Limitación de responsabilidad", "En la medida permitida por la ley, no respondemos por daños indirectos, incidentales o consecuentes derivados del uso de la app. Nada en estos Términos limita los derechos irrenunciables que te otorga la normativa de consumo."),
 ("Terminación", "Puedes dejar de usar la app en cualquier momento desinstalándola. Podemos suspender o finalizar el acceso en caso de incumplimiento de estos Términos."),
 ("Cambios en estos términos", "Podemos actualizar estos Términos de vez en cuando; la fecha en la parte superior indica la versión más reciente. Seguir usando la app tras los cambios implica su aceptación."),
 ("Ley aplicable y jurisdicción", f"Estos Términos se rigen por las leyes de Brasil, incluidos el Marco Civil de Internet (Ley 12.965/2014), el Código de Defensa del Consumidor (Ley 8.078/1990) y, en lo que corresponda, la Ley General de Protección de Datos (Ley 13.709/2018). Si resides fuera de Brasil, se eligen los tribunales de Brasilia/DF, sede de {DEV}, sin perjuicio de las normas obligatorias de protección al consumidor de tu país de residencia."),
 ("Contacto", f"Dudas sobre estos Términos: {M}. Consulta también la Política de Privacidad, disponible en los Ajustes de la app."),
],
"fr": [
 ("Le service", f"{APP} est développé et proposé par {DEV}, basé à Brasília/DF, Brésil. En téléchargeant ou en utilisant l'application, vous acceptez ces Conditions d'utilisation ; si vous ne les acceptez pas, ne l'utilisez pas. {APP} propose des défis quotidiens gratuits, identiques pour tous les joueurs chaque jour, financés par la publicité. Les jeux, niveaux et fonctions peuvent évoluer, être ajoutés ou retirés au fil du temps."),
 ("Compte et Google Play Jeux", f"{APP} ne nécessite pas de compte. La connexion avec Google Play Jeux est facultative et soumise aux conditions de Google ; vous êtes responsable de votre compte Google."),
 ("Licence", "Nous vous accordons une licence personnelle, non exclusive, non transférable et révocable pour utiliser l'application sur vos appareils à des fins non commerciales."),
 ("Utilisation acceptable", "Vous vous engagez à ne pas copier, modifier, décompiler ou désosser l'application ; utiliser des robots, scripts ou autres outils automatisés ; manipuler les résultats, succès ou classements ; interférer avec les annonces ; ni utiliser l'application à des fins illicites. Les résultats obtenus de cette manière peuvent être retirés des classements."),
 ("Publicité", "L'application affiche des annonces Google AdMob. Lorsque la loi l'exige, votre consentement est demandé avant toute annonce personnalisée, et vous pouvez modifier votre choix dans les Réglages de l'application."),
 ("Services tiers", "L'application s'appuie sur Google Play, Google Play Jeux et Google AdMob, régis par leurs propres conditions et règles. Nous ne sommes pas responsables des services tiers."),
 ("Progression et disponibilité", "La progression est enregistrée sur votre appareil et, si vous vous connectez, peut être sauvegardée dans Google Play Jeux. Nous ne garantissons pas que l'application fonctionnera sans interruption ni erreur, ni que les séries et la progression ne seront jamais perdues, par exemple après l'effacement des données de l'application ou un changement d'appareil sans connexion."),
 ("Propriété intellectuelle", f"L'application, y compris son nom, sa marque, ses défis, ses listes de mots, son interface, ses icônes et son code, appartient à {DEV} ou à ses concédants. Ces Conditions ne vous transfèrent aucun de ces droits."),
 ("Exclusion de garantie", "L'application est fournie « en l'état » et « selon disponibilité », sans garantie d'aucune sorte, dans la mesure permise par la loi."),
 ("Limitation de responsabilité", "Dans la mesure permise par la loi, nous ne sommes pas responsables des dommages indirects, accessoires ou consécutifs liés à l'utilisation de l'application. Rien dans ces Conditions ne limite les droits impératifs que vous confère le droit de la consommation."),
 ("Résiliation", "Vous pouvez cesser d'utiliser l'application à tout moment en la désinstallant. Nous pouvons suspendre ou mettre fin à l'accès en cas de violation de ces Conditions."),
 ("Modifications de ces conditions", "Nous pouvons mettre à jour ces Conditions de temps à autre ; la date en haut indique la version la plus récente. Continuer à utiliser l'application après les modifications vaut acceptation."),
 ("Droit applicable et juridiction", f"Ces Conditions sont régies par le droit brésilien, notamment le Cadre civil de l'Internet (loi 12.965/2014), le Code de protection du consommateur (loi 8.078/1990) et, le cas échéant, la Loi générale sur la protection des données (loi 13.709/2018). Si vous résidez hors du Brésil, les tribunaux de Brasília/DF, siège de {DEV}, sont compétents, sans préjudice des règles impératives de protection des consommateurs de votre pays de résidence."),
 ("Contact", f"Questions sur ces Conditions : {M}. Consultez aussi la Politique de confidentialité, disponible dans les Réglages de l'application."),
],
"de": [
 ("Der Dienst", f"{APP} wird von {DEV} mit Sitz in Brasília/DF, Brasilien, entwickelt und angeboten. Mit dem Herunterladen oder der Nutzung der App stimmst du diesen Nutzungsbedingungen zu; wenn du nicht zustimmst, nutze die App nicht. {APP} bietet kostenlose tägliche Rätsel, jeden Tag gleich für alle Spieler, finanziert durch Werbung. Spiele, Stufen und Funktionen können sich im Lauf der Zeit ändern, hinzukommen oder wegfallen."),
 ("Konto und Google Play Spiele", f"{APP} benötigt kein Konto. Die Anmeldung mit Google Play Spiele ist freiwillig und unterliegt den Bedingungen von Google; für dein Google-Konto bist du selbst verantwortlich."),
 ("Lizenz", "Wir gewähren dir eine persönliche, nicht exklusive, nicht übertragbare und widerrufliche Lizenz zur Nutzung der App auf deinen Geräten für nicht kommerzielle Zwecke."),
 ("Zulässige Nutzung", "Du verpflichtest dich, die App nicht zu kopieren, zu verändern, zu dekompilieren oder zurückzuentwickeln; keine Bots, Skripte oder andere automatisierte Werkzeuge zu nutzen; keine Ergebnisse, Erfolge oder Bestenlisten zu manipulieren; die Werbung nicht zu stören; und die App nicht für rechtswidrige Zwecke zu nutzen. So erzielte Ergebnisse können aus den Bestenlisten entfernt werden."),
 ("Werbung", "Die App zeigt Anzeigen über Google AdMob. Wo gesetzlich vorgeschrieben, wird vor personalisierter Werbung deine Einwilligung eingeholt, und du kannst deine Wahl in den Einstellungen der App ändern."),
 ("Dienste Dritter", "Die App nutzt Google Play, Google Play Spiele und Google AdMob, für die eigene Bedingungen und Richtlinien gelten. Für Dienste Dritter übernehmen wir keine Verantwortung."),
 ("Fortschritt und Verfügbarkeit", "Der Fortschritt wird auf deinem Gerät gespeichert und kann, wenn du dich anmeldest, in Google Play Spiele gesichert werden. Wir garantieren nicht, dass die App unterbrechungs- oder fehlerfrei funktioniert oder dass Serien und Fortschritt nie verloren gehen, etwa nach dem Löschen der App-Daten oder einem Gerätewechsel ohne Anmeldung."),
 ("Geistiges Eigentum", f"Die App einschließlich Name, Marke, Rätsel, Wortlisten, Oberfläche, Symbole und Code gehört {DEV} oder ihren Lizenzgebern. Diese Bedingungen übertragen dir keines dieser Rechte."),
 ("Gewährleistungsausschluss", "Die App wird „wie besehen“ und „wie verfügbar“ bereitgestellt, ohne Gewährleistung jeglicher Art, soweit gesetzlich zulässig."),
 ("Haftungsbeschränkung", "Soweit gesetzlich zulässig, haften wir nicht für indirekte, zufällige oder Folgeschäden aus der Nutzung der App. Zwingende Verbraucherrechte bleiben von diesen Bedingungen unberührt."),
 ("Beendigung", "Du kannst die Nutzung der App jederzeit beenden, indem du sie deinstallierst. Bei Verstößen gegen diese Bedingungen können wir den Zugang sperren oder beenden."),
 ("Änderungen dieser Bedingungen", "Wir können diese Bedingungen von Zeit zu Zeit aktualisieren; das Datum oben zeigt die aktuelle Fassung. Die weitere Nutzung der App nach Änderungen gilt als Zustimmung."),
 ("Anwendbares Recht und Gerichtsstand", f"Diese Bedingungen unterliegen brasilianischem Recht, insbesondere dem Marco Civil da Internet (Gesetz 12.965/2014), dem Verbraucherschutzgesetz (Gesetz 8.078/1990) und, soweit anwendbar, dem Datenschutzgesetz LGPD (Gesetz 13.709/2018). Wenn du außerhalb Brasiliens lebst, ist Gerichtsstand Brasília/DF, Sitz von {DEV}, unbeschadet zwingender Verbraucherschutzvorschriften deines Wohnsitzlandes."),
 ("Kontakt", f"Fragen zu diesen Bedingungen: {M}. Siehe auch die Datenschutzerklärung in den Einstellungen der App."),
],
"it": [
 ("Il servizio", f"{APP} è sviluppato e offerto da {DEV}, con sede a Brasília/DF, Brasile. Scaricando o usando l'app accetti questi Termini di utilizzo; se non li accetti, non usarla. {APP} offre sfide quotidiane gratuite, uguali per tutti i giocatori ogni giorno, sostenute dalla pubblicità. Giochi, livelli e funzioni possono cambiare, essere aggiunti o rimossi nel tempo."),
 ("Account e Google Play Giochi", f"{APP} non richiede un account. L'accesso con Google Play Giochi è facoltativo ed è soggetto ai termini di Google; sei responsabile del tuo account Google."),
 ("Licenza", "Ti concediamo una licenza personale, non esclusiva, non trasferibile e revocabile per usare l'app sui tuoi dispositivi per scopi non commerciali."),
 ("Uso consentito", "Ti impegni a non copiare, modificare, decompilare o decodificare l'app; usare bot, script o altri strumenti automatici; manipolare risultati, obiettivi o classifiche; interferire con gli annunci; né usare l'app per scopi illeciti. I risultati ottenuti in questo modo possono essere rimossi dalle classifiche."),
 ("Pubblicità", "L'app mostra annunci di Google AdMob. Dove la legge lo richiede, ti viene chiesto il consenso prima degli annunci personalizzati e puoi cambiare la tua scelta nelle Impostazioni dell'app."),
 ("Servizi di terze parti", "L'app si basa su Google Play, Google Play Giochi e Google AdMob, regolati da termini e norme propri. Non siamo responsabili dei servizi di terze parti."),
 ("Progressi e disponibilità", "I progressi sono salvati sul tuo dispositivo e, se accedi, possono essere salvati in Google Play Giochi. Non garantiamo che l'app funzioni senza interruzioni o errori, né che serie e progressi non vadano mai persi, ad esempio dopo aver cancellato i dati dell'app o cambiato dispositivo senza aver effettuato l'accesso."),
 ("Proprietà intellettuale", f"L'app, inclusi nome, marchio, sfide, elenchi di parole, interfaccia, icone e codice, appartiene a {DEV} o ai suoi licenzianti. Questi Termini non ti trasferiscono alcuno di questi diritti."),
 ("Esclusione di garanzie", "L'app è fornita “così com'è” e “come disponibile”, senza garanzie di alcun tipo, nei limiti consentiti dalla legge."),
 ("Limitazione di responsabilità", "Nei limiti consentiti dalla legge, non rispondiamo di danni indiretti, incidentali o consequenziali derivanti dall'uso dell'app. Nulla in questi Termini limita i diritti inderogabili che ti riconosce la normativa a tutela dei consumatori."),
 ("Cessazione", "Puoi smettere di usare l'app in qualsiasi momento disinstallandola. Possiamo sospendere o interrompere l'accesso in caso di violazione di questi Termini."),
 ("Modifiche a questi termini", "Possiamo aggiornare questi Termini di tanto in tanto; la data in alto indica la versione più recente. Continuare a usare l'app dopo le modifiche ne implica l'accettazione."),
 ("Legge applicabile e foro", f"Questi Termini sono regolati dalle leggi del Brasile, tra cui il Marco Civil da Internet (Legge 12.965/2014), il Codice di tutela del consumatore (Legge 8.078/1990) e, ove applicabile, la Legge generale sulla protezione dei dati (Legge 13.709/2018). Se risiedi fuori dal Brasile, è competente il foro di Brasília/DF, sede di {DEV}, fatte salve le norme inderogabili a tutela dei consumatori del tuo paese di residenza."),
 ("Contatti", f"Domande su questi Termini: {M}. Consulta anche l'Informativa sulla privacy, disponibile nelle Impostazioni dell'app."),
],
}

CSS = """
:root{--bg:#f7f7f5;--fg:#1d1d1f;--muted:#666;--card:#fff;--line:#e4e4e0;--accent:#5b4bdb}
@media (prefers-color-scheme:dark){:root{--bg:#121214;--fg:#ececee;--muted:#a0a0a6;--card:#1c1c20;--line:#2c2c32;--accent:#9d92ff}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:760px;margin:0 auto;padding:24px 16px 64px}
header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding-bottom:16px;margin-bottom:8px}
.brand{font-weight:700;letter-spacing:.04em}.brand span{color:var(--accent)}
select{font:inherit;padding:6px 10px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--fg)}
h1{font-size:1.7rem;line-height:1.25;margin:24px 0 4px}.date{color:var(--muted);margin:0 0 24px;font-size:.92rem}
h2{font-size:1.1rem;margin:28px 0 6px}p{margin:0 0 8px}a{color:var(--accent)}
section[lang]{display:none}section[lang].on{display:block}
footer{margin-top:40px;padding-top:16px;border-top:1px solid var(--line);color:var(--muted);font-size:.88rem}
"""

JS = """
(function(){var codes=%s;var sel=document.getElementById('lang');
function pick(){var q=new URLSearchParams(location.search).get('lang');if(q&&codes.indexOf(q)>=0)return q;
var nav=(navigator.languages||[navigator.language||'en']);for(var i=0;i<nav.length;i++){var l=nav[i];
if(codes.indexOf(l)>=0)return l;var b=l.split('-')[0];if(b==='pt')return l.toLowerCase()==='pt-pt'?'pt-PT':'pt-BR';
if(codes.indexOf(b)>=0)return b;}return 'en';}
function show(c){document.querySelectorAll('section[lang]').forEach(function(s){s.classList.toggle('on',s.getAttribute('lang')===c)});
document.documentElement.lang=c;sel.value=c;var t=document.querySelector('section[lang="'+c+'"] h1');if(t)document.title=t.textContent+' · DailyX';}
sel.addEventListener('change',function(){show(sel.value);var u=new URL(location);u.searchParams.set('lang',sel.value);history.replaceState(null,'',u);});
show(pick());})();
"""

def page(kind, data, title_idx):
    codes = [c for c, _ in LANGS]
    opts = "".join(f'<option value="{c}">{html.escape(n)}</option>' for c, n in LANGS)
    secs = []
    for c, _ in LANGS:
        t = UI[c][title_idx]
        body = "".join(f"<h2>{i}. {html.escape(h)}</h2><p>{p}</p>" for i, (h, p) in enumerate(data[c], 1))
        cls = ' class="on"' if c == "en" else ""
        secs.append(f'<section lang="{c}"{cls}><h1>{APP} — {html.escape(t)}</h1>'
                    f'<p class="date">{UI[c][2]}: {DATE[c]}</p>{body}</section>')
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{APP} — {UI['en'][title_idx]}</title><meta name="robots" content="index,follow">
<style>{CSS}</style></head><body><main>
<header><div class="brand">FORGE<span>NINE</span> · {APP}</div>
<label>🌐 <select id="lang" aria-label="Language">{opts}</select></label></header>
{''.join(secs)}
<footer>© 2026 {DEV} · <a href="mailto:{EMAIL}">{EMAIL}</a></footer>
</main><script>{JS % str(codes).replace("'", '"')}</script></body></html>
"""

out = os.path.dirname(os.path.abspath(__file__)) + "/forgenine-apps"
for kind, data, idx in (("privacy", PRIVACY, 0), ("policies", TERMS, 1)):
    d = f"{out}/{kind}/dailyx"; os.makedirs(d, exist_ok=True)
    open(f"{d}/index.html", "w", encoding="utf-8").write(page(kind, data, idx))

open(f"{out}/.nojekyll", "w").write("")
open(f"{out}/index.html", "w", encoding="utf-8").write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Forgenine Apps</title><style>{CSS}</style></head>
<body><main><header><div class="brand">FORGE<span>NINE</span></div></header><h1>Forgenine Apps — Legal</h1>
<h2>DailyX</h2><p><a href="privacy/dailyx/">Privacy Policy</a> · <a href="policies/dailyx/">Terms of Use</a></p>
<footer>© 2026 {DEV} · <a href="mailto:{EMAIL}">{EMAIL}</a></footer></main></body></html>
""")
open(f"{out}/README.md", "w", encoding="utf-8").write("""# forgenine-apps

Páginas legais dos apps Forgenine, publicadas via GitHub Pages.

| App | Privacidade | Termos de Uso |
|---|---|---|
| DailyX | `privacy/dailyx/` | `policies/dailyx/` |

Cada página tem 7 idiomas (en, pt-BR, pt-PT, es, fr, de, it). O idioma é escolhido pelo aparelho,
pelo seletor ou pelo parâmetro `?lang=` (ex.: `privacy/dailyx/?lang=pt-BR`).

Para editar os textos, altere `gen.py` e rode `python3 gen.py`.
""")
print("ok", out)
