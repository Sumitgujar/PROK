import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:prok_mobile/core/constants.dart';
import 'package:prok_mobile/services/api_service.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {

  test('all HTTP methods build real URLs and send tokens only when needed', () async {
    SharedPreferences.setMockInitialValues({'prok_token': 'test-only'});
    final server = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    addTearDown(() => server.close(force: true));
    final requests = <HttpRequest>[];
    server.listen((request) async {
      requests.add(request);
      await request.drain<void>();
      request.response.write('{"ok":true}');
      await request.response.close();
    });

    final service = ApiService(baseUrl: 'http://127.0.0.1:${server.port}');
    await service.post('/auth/login', {}, auth: false);
    await service.get('/auth/me');
    await service.put('/courses/profile', {});
    await service.patch('/status', {});
    final dir = await Directory.systemTemp.createTemp('prok-test');
    addTearDown(() => dir.delete(recursive: true));
    final file = await File('${dir.path}/demo.txt').writeAsString('fixture');
    await service.uploadFile('/documents/upload', file.path, {});
    expect(requests.map((r) => '${r.method} ${r.uri.path}'), [
      'POST /auth/login', 'GET /auth/me', 'PUT /courses/profile',
      'PATCH /status', 'POST /documents/upload',
    ]);
    expect(requests.first.headers.value('authorization'), isNull);
    for (final request in requests.skip(1)) {
      expect(request.headers.value('authorization'), 'Bearer test-only');
    }
    expect(Uri.parse(ApiConfig.baseUrl).hasAuthority, isTrue);
  });
}
