from django.db import models

# Create your models here.

class Poll(models.Model):
    # 投票主題文字，至多 200 字 (char field 是單行)
    subject = models.CharField('投票主題', max_length=200)
    # 投票建立日期，在建立時若未指定，則自動填入建立時的時間
    date_created = models.DateField('建立日期', auto_now_add=True)
    #多行文字
    desc = models.TextField("投票說明")

    def __str__(self):
        return "{}) {}".format(self.id, self.subject)

class option(models.Model):
    # 選項文字
    title = models.CharField("選項文字", max_length=200)
    # 此選項被投票數
    count = models.IntegerField("票數", default=0)
    #與poll 產生關連
    poll_id = models.IntegerField("所屬投票主題")