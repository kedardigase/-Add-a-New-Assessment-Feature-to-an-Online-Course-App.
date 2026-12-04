from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Choice, Course, Learner, Submission


def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(
        request,
        "onlinecourse/course_details_bootstrap.html",
        {"course": course},
    )


@login_required
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    learner, _ = Learner.objects.get_or_create(
        user=request.user,
        defaults={"occupation": "Student"},
    )
    submission = Submission.objects.create(enrollment=learner)
    selected_choice_ids = [
        int(value)
        for key, value in request.POST.items()
        if key.startswith("choice_")
    ]
    submission.choices.set(Choice.objects.filter(id__in=selected_choice_ids))
    return redirect(
        "show_exam_result",
        course_id=course.id,
        submission_id=submission.id,
    )


@login_required
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    selected_choices = submission.choices.all()
    selected_ids = list(selected_choices.values_list("id", flat=True))
    questions = []
    total_score = 0
    max_score = 0
    for lesson in course.lessons.all():
        for question in lesson.question_set.all():
            max_score += question.grade
            is_correct = question.is_get_score(selected_ids)
            if is_correct:
                total_score += question.grade
            questions.append(
                {
                    "question": question,
                    "choices": question.choice_set.all(),
                    "is_correct": is_correct,
                }
            )
    return render(
        request,
        "onlinecourse/exam_result_bootstrap.html",
        {
            "course": course,
            "submission": submission,
            "selected_choices": selected_choices,
            "grade": total_score,
            "max_score": max_score,
            "questions": questions,
        },
    )
