from rest_framework import viewsets, status, filters
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from rest_framework.views import APIView
from .models import Student, Course, Enrollment
from .serializers import (
    StudentSerializer, CourseSerializer, EnrollmentSerializer,
    RegisterSerializer, UserSerializer
)
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().order_by('id')
    serializer_class = StudentSerializer
    permission_classes = (IsAuthenticated,)
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['first_name', 'last_name', 'email', 'roll_number']
    ordering_fields = ['first_name', 'last_name', 'roll_number']

    @action(detail=True, methods=['get'])
    def transcript(self, request, pk=None):
        """Return transcript (enrollments, grades, course credits) and GPA for the student."""
        student = self.get_object()
        enrollments = student.enrollments.select_related('course').all()
        total_credits = 0
        total_weighted = 0
        transcript = []
        for e in enrollments:
            credits = e.course.credits
            grade = e.grade
            transcript.append({
                'course_id': e.course.id,
                'code': e.course.code,
                'title': e.course.title,
                'credits': credits,
                'grade': float(grade) if grade is not None else None,
                'enrolled_at': e.enrolled_at,
            })
            if grade is not None:
                total_credits += credits
                total_weighted += float(grade) * credits

        gpa = (total_weighted / total_credits) if total_credits > 0 else None
        return Response({'student': StudentSerializer(student).data, 'transcript': transcript, 'gpa': gpa})


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().order_by('id')
    serializer_class = CourseSerializer
    permission_classes = (IsAuthenticated,)
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['code', 'title']
    ordering_fields = ['code', 'title']


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all().order_by('-enrolled_at')
    serializer_class = EnrollmentSerializer
    permission_classes = (IsAuthenticated,)

    def create(self, request, *args, **kwargs):
        # Accept student_id and course_id (or allow bulk via course_ids)
        data = request.data
        if 'course_ids' in data and 'student_id' in data:
            student = Student.objects.get(pk=data['student_id'])
            created = []
            for cid in data['course_ids']:
                course = Course.objects.get(pk=cid)
                enrollment, _ = Enrollment.objects.get_or_create(student=student, course=course)
                created.append(enrollment)
            serializer = self.get_serializer(created, many=True)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return super().create(request, *args, **kwargs)


@api_view(['GET'])
@permission_classes([AllowAny])
def api_info(request):
    """Public info endpoint describing available API entrypoints."""
    return Response({
        'message': 'Student Management API',
        'auth': {
            'obtain_token': '/api/auth/token/ (POST username,password)',
            'register': '/api/auth/register/ (POST username,email,password)'
        },
        'endpoints': [
            '/api/students/',
            '/api/courses/',
            '/api/enrollments/'
        ],
        'notes': 'Other endpoints require a JWT access token in Authorization: Bearer <token>'
    })
