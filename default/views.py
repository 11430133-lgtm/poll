from django.shortcuts import render
from .models import Poll, option
from django.views.generic import ListView, DetailView, RedirectView, UpdateView, CreateView, DeleteView
from django.urls import reverse, reverse_lazy
# Create your views here.

def poll_list(req):
    polls = Poll.objects.all()
    return render(req, "list.html", {"poll_list": polls, })

class POllList(ListView):
    model = Poll


class Pollview(DetailView):
    model = Poll

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["option_list"] = option.objects.filter(poll_id = self.object.id)
        return ctx 

class PollVote(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        opt = option.objects.get(id = self.kwargs['oid'])
        opt.count += 1
        opt.save()
        return reverse('pv', args=[opt.poll_id])

class PollCreate(CreateView):
    model = Poll
    fields = '__all__'
    # fields = ['subject', 'desc']
    # success_url = reverse_lazy('pl')  #導向固定位址直接用 success_url 屬性指定

    def get_success_url(self):
        return reverse_lazy('pv', kwargs = {'pk':self.object.id})