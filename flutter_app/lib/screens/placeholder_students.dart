import 'package:flutter/material.dart';

class PlaceholderStudents extends StatelessWidget {
  const PlaceholderStudents({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Students')),
      body: const Center(child: Text('Students list UI goes here')),
    );
  }
}
