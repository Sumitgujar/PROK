import 'package:flutter_test/flutter_test.dart';
import 'package:prok_mobile/main.dart';
import 'package:prok_mobile/screens/login_screen.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  testWidgets('fresh launch reaches login without credentials', (tester) async {
    SharedPreferences.setMockInitialValues({});
    await tester.pumpWidget(const ProkApp());
    await tester.pump(const Duration(seconds: 2));
    await tester.pumpAndSettle();
    expect(find.byType(LoginScreen), findsOneWidget);
  });
}
