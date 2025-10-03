from django.db import models
from MozayedeKade.user_app.models import UserProfile


class Company(models.Model):
    name = models.CharField(max_length=100)


class Auctions(models.Model):
    company = models.ForeignKey(to=Company, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField 
    start_time = models.DateTimeField(auto_now_add=True)
    end_time_planned = models.DateTimeField()
    starting_price = models.PositiveBigIntegerField()
    current_price = models.PositiveBigIntegerField()
    final_price_target = models.PositiveBigIntegerField()
    auto_close_on_time = models.BooleanField(default=True)
    auto_close_on_final_price = models.BooleanField(default=True)
    auto_close_on_24h_since_last_bid = models.BooleanField(default=True)
    winner = models.ForeignKey(to=UserProfile, on_delete=models.CASCADE)


class Bid(models.Model):
    auction = models.ForeignKey(to=Auctions, on_delete=models.CASCADE)
    bidder = models.ForeignKey(to=UserProfile, on_delete=models.CASCADE)
    price = models.PositiveBigIntegerField()
    created_at = models.DateField(auto_now_add=True)



   
    