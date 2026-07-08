from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer


@api_view(['POST'])
def add_product(request):
    serializer = ProductSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Product Added Successfully",
            "product": serializer.data
        })

    return Response(serializer.errors)


@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['PUT'])
def update_product(request, id):
    product = Product.objects.get(id=id)

    serializer = ProductSerializer(product, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Product Updated Successfully",
            "product": serializer.data
        })

    return Response(serializer.errors)


@api_view(['DELETE'])
def delete_product(request, id):
    product = Product.objects.get(id=id)
    product.delete()

    return Response({
        "message": "Product Deleted Successfully"
    })