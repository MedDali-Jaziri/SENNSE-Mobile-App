import 'package:firebase_messaging/firebase_messaging.dart';

class FireBaseAPI {

  final notificationSettings = FirebaseMessaging.instance;
  Future<void> initNotification() async {
    notificationSettings.requestPermission();
    final apnsToken = await FirebaseMessaging.instance.getToken();

    if (apnsToken != null) {
      // APNS token is available, make FCM plugin API requests...
      print('Token: $apnsToken');
    }
  }
}
