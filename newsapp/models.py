from django.db import models

# Create your models here.
class Categories(models.Model):
  category=models.CharField(max_length=30 , unique=True)
  created_at=models.DateTimeField(auto_now_add=True)
  updated_at=models.DateTimeField(auto_now=True)

  def __str__(self):
    return self.category
    


class News(models.Model):
  image=models.ImageField(upload_to='news_images/')
  title=models.CharField(max_length=100)
  slug=models.SlugField(max_length=150, unique=True)
  description =models.CharField(max_length=500)
  category=models.ForeignKey(Categories, on_delete=models.CASCADE)
  date=models.DateTimeField(auto_now_add=True)
  views_count=models.IntegerField(default=0)
  publisher=models.CharField(max_length=25)
  shares_count=models.IntegerField(default=0)
  is_top_news=models.BooleanField(default=False)

  def __str__(self):
      return self.title