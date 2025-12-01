from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import MyImage
from .serializers import MyImageSerializer

# Create your views here.

@api_view(['GET'])
def get_images(request):
    images = MyImage.objects.all()
    serializer = MyImageSerializer(images, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_image(request, pk):
    try:
        image = MyImage.objects.get(id=pk)
    except MyImage.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    serializer = MyImageSerializer(image)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
def upload_image(request):
    serializer = MyImageSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT', 'PATCH'])
def update_image(request, pk):
    try:
        image = MyImage.objects.get(id=pk)
    except MyImage.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    serializer = MyImageSerializer(image, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_image(request, pk):
    try:
        image = MyImage.objects.get(id=pk)
    except MyImage.DoesNotExist:
        return Response(status=status.HTTP_400_BAD_REQUEST)

    image.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

    
