
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm
from .models import Post, MedicalUpdate, Notification
BLOOD_COMPATIBILITY = {
    'O-':  ['O-', 'O+', 'A-', 'A+', 'B-', 'B+', 'AB-', 'AB+'],
    'O+':  ['O+', 'A+', 'B+', 'AB+'],
    'A-':  ['A-', 'A+', 'AB-', 'AB+'],
    'A+':  ['A+', 'AB+'],
    'B-':  ['B-', 'B+', 'AB-', 'AB+'],
    'B+':  ['B+', 'AB+'],
    'AB-': ['AB-', 'AB+'],
    'AB+': ['AB+'],
}
@login_required
def dashboard(request):
    posts = Post.objects.filter(is_fulfilled=False)
    updates = MedicalUpdate.objects.filter(is_active=True)[:3]
    notifications = Notification.objects.filter(
        user=request.user,
        is_read=False
    )[:5]

    # Blood match logic
    user_blood = request.user.profile.blood_group
    compatible_groups = BLOOD_COMPATIBILITY.get(user_blood, [])
    user_city = request.user.profile.city.lower().strip() if request.user.profile.city else ''

    # Get posts user can donate to
    matched_posts = Post.objects.filter(
        is_fulfilled=False,
        blood_group__in=compatible_groups
    ).exclude(user=request.user)  # exclude own posts

    # Sort — same city first
    from django.db.models import Case, When, IntegerField
    matched_posts = matched_posts.annotate(
        city_priority=Case(
            When(location__icontains=user_city, then=0),
            default=1,
            output_field=IntegerField()
        )
    ).order_by('city_priority', '-created_at')

    return render(request, 'feed/dashboard.html', {
        'posts': posts,
        'updates': updates,
        'notifications': notifications,
        'matched_posts': matched_posts[:5],   # top 5 matches
        'user_blood': user_blood,
    })
@login_required
def create_post(request):
    form = PostForm()
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('dashboard')
    return render(request, 'feed/create_post.html', {'form': form})
from .models import Post, MedicalUpdate, Notification

@login_required
def respond_post(request, post_id):
    post = Post.objects.get(id=post_id)
    if request.method == 'POST':
        # Don't let post owner respond to own post
        if post.user == request.user:
            return redirect('dashboard')
        
        # Create notification for post owner
        Notification.objects.create(
            user=post.user,
            notif_type='response',
            message=f"{request.user.username} can help with your {post.blood_group} request for {post.patient_name} at {post.hospital}."
        )
        return redirect('dashboard')
    return redirect('dashboard')
@login_required
def mark_fulfilled(request, post_id):
    post = Post.objects.get(id=post_id, user=request.user)
    post.is_fulfilled = True
    post.save()
    return redirect('profile')

@login_required
def delete_post(request, post_id):
    post = Post.objects.get(id=post_id, user=request.user)
    post.delete()
    return redirect('profile')
@login_required
def mark_notifications_read(request):
    if request.method == 'POST':
        request.user.notifications.filter(is_read=False).update(is_read=True)
    return redirect('dashboard')