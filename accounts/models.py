from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='posts')
    bio  = models.TextField(blank=True)

    def __str__(self):
        return self.user.username


# es aris signal
# სიგნალები ჯანგოში არის ავტომატური პროცესები რომლებიც
# რაღაც მოქმედების (შემდეგ, ან მანამდე) ავტომატურად სრულდება
# მაგალითდ: მოდელის დამატების, მოდელის წაშლის ან რექუესთის დასაწყისსა და დასასრულში
# როცა ეს კონკრეტული რაღაც ხდება, ჯანგო ავტომატურად იძახებს შესაბამის ფუნქციას რომელიც არის დაკავშირებული ამ სიგნალთან
# ---------------------------------
# roca user registrirdeba profilec avtomaturad unda iqmnebodes da eg shegvidzlia signalit gavaketot
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

# sadme sadac User.objects.create() / user.save() iqneba, profilec avtomaturad sheiqmneba  
# --------------------------
# pre_save → runs before saving
# post_save → runs after saving
# pre_delete / post_delete → before/after deletion