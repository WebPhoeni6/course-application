from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Lesson, Choice, Submission

# Create your views here.


@login_required
def submit(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)

    if request.method == "POST":
        selected_choice_ids = request.POST.getlist("choices")
        selected_choices = Choice.objects.filter(id__in=selected_choice_ids)

        submission = Submission.objects.create(user=request.user, lesson=lesson)

        submission.selected_choices.set(selected_choices)

        # Calculate score
        correct_choices = selected_choices.filter(is_correct=True).count()
        total_questions = lesson.questions.count()

        score = 0
        if total_questions > 0:
            score = (correct_choices / total_questions) * 100

        submission.score = score
        submission.save()

        return render(
            request, "onlinecourse/exam_result.html", {"submission": submission}
        )

    return render(request, "onlinecourse/submit_exam.html", {"lesson": lesson})


@login_required
def show_exam_result(request, submission_id):
    submission = get_object_or_404(Submission, id=submission_id)

    return render(request, "onlinecourse/exam_result.html", {"submission": submission})
