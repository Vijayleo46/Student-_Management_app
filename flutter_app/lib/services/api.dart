import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

class ApiService {
  // Change this to your machine's IP if running mobile/emulator
  static const String baseUrl = 'http://127.0.0.1:8000/api';
  final _storage = const FlutterSecureStorage();

  Future<String?> login(String username, String password) async {
    final url = Uri.parse('http://127.0.0.1:8000/api/auth/token/');
    final res = await http.post(url, body: {'username': username, 'password': password});
    if (res.statusCode == 200) {
      final data = jsonDecode(res.body);
      final token = data['access'];
      await _storage.write(key: 'jwt', value: token);
      return token;
    }
    return null;
  }

  Future<bool> register(String username, String email, String password) async {
    final url = Uri.parse('http://127.0.0.1:8000/api/auth/register/');
    final res = await http.post(url,
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'username': username, 'email': email, 'password': password}));
    return res.statusCode == 201 || res.statusCode == 200;
  }

  Future<void> logout() async {
    await _storage.delete(key: 'jwt');
  }

  Future<List<dynamic>?> getStudents() async {
    final token = await _storage.read(key: 'jwt');
    final url = Uri.parse('$baseUrl/students/');
    final res = await http.get(url, headers: { 'Authorization': 'Bearer $token' });
    if (res.statusCode == 200) return jsonDecode(res.body);
    return null;
  }

  // More methods (create/update/delete students, courses, enrollments) can be added similarly.
}
