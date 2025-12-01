import cloudinary
from rest_framework import serializers
from .models import MyImage
from django.core.exceptions import ValidationError
from PIL import Image
from cloudinary.utils import cloudinary_url

class MyImageSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(
        allow_empty_file=True, 
        required=False, 
        write_only=True
    )

    class Meta:
        model = MyImage
        fields = ['id', 'name', 'image', 'uploaded_at']
        read_only_fields = ['uploaded_at', 'image_url', 'image_thumbnail']

    def validate_image(self, value):
        if value is None:
            return value 
        
        # file size - max 200kb
        if value.size > 200 * 1024:
            raise ValidationError('Image must be 200 kb or less')

        # check for image format and integrity with Pillow:
        try:
            with Image.open(value) as img:
                if img.format != "PNG":
                    raise ValidationError("Only PNG images allowed")
                # Detect invalid or corrupt files:
                img.verify() 
        except Exception:
            raise ValidationError("Invalid or corrupted PNG file")

        # reset file pointer to the start for cloudinary to access it
        value.seek(0)
        return value
    
    def create(self, validated_data):
        image_file = validated_data.pop("image", None)
        instance = MyImage.objects.create(**validated_data)

        if image_file:
            result = cloudinary.uploader.upload(
                image_file,
                folder="imagecrud/images/",
                format="png",
                transformation=[
                    {"width": 300, "height": 300, "crop": "fill"},
                    {"quality": "auto:best"},
                    {"fetch_format": "png"}
                ]
            )

            instance.image = result["secure_url"]
            instance.save()

        return instance

    def to_representation(self, instance):
        ret = super().to_representation(instance)

        if instance.image:
            full_url = instance.image

            ret["image_url"] = full_url
            ret['image_thumbnail'] = cloudinary_url(
                instance.image,
                width=150, 
                height=150, 
                crop='fill',
                format='png'
            )[0]
        return ret