from django.db import models

# Create your models here.

class Poll(models.Model):
    # 投票主題文字，至多 200 字
    subject = models.CharField('投票主題', max_length=200)
    # 投票建立日期，在建立時若未指定，則自動填入建立時的時間
    date_created = models.DateField('建立日期', auto_now_add=True)

class option(models.Model):
    # 此選項屬於哪一個投票
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE)
    # 選項文字
    title = models.CharField(max_length=200)
    # 此選項被投票數
    count = models.IntegerField(default=0)
    
    poll_id = models.IntegerField("所屬投票主題")