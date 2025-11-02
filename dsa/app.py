#import stuff from flask needed for web app
from flask import Flask,render_template,request,abort

app=Flask(__name__)
#Node class
class Node:
 def __init__(self,data):
  self.data=data
  self.next=None
  self.prev=None
#Doubly linked list-DLL
class DLL:
 def __init__(self):
  self.head=None
  self.tail=None

 def append(self,data):
  new_node=Node(data)
  if not self.head:
   self.head=self.tail=new_node
  else:
   self.tail.next=new_node
   new_node.prev=self.tail
   self.tail=new_node

 def to_list(self):
  items=[]
  current=self.head
  while current:
   items.append(current.data)
   current=current.next
  return items
#merge sort
def merge_sort(arr,key,reverse=False):
 if len(arr)>1:
  mid=len(arr)//2
  L=arr[:mid]
  R=arr[mid:]

  merge_sort(L,key,reverse)
  merge_sort(R,key,reverse)

  i=j=k=0
  #merge left and right halves into arr sorted by key, considering reverse flag
  while i<len(L) and j<len(R):
   if (L[i][key]<R[j][key])!=reverse:
    arr[k]=L[i]
    i+=1
   else:
    arr[k]=R[j]
    j+=1
   k+=1
#add remaining elements of L
  while i<len(L):
   arr[k]=L[i]
   i+=1
   k+=1
  #add remaining elements of R
  while j<len(R):
   arr[k]=R[j]
   j+=1
   k+=1

#store products in linked list, add new with same format in products.append({...})
products=DLL()

products.append({
"id":1,
"name":"Wireless Headphones",
"availability":5,
"price":8200,
"delivery_time":3,
"description":"High-quality noise cancelling wireless headphones.",
"brand":"SoundCare",
"rating":4.5,
"reviews":152,
"image":"images/wireless_headphone.jpeg"
})
products.append({
"id":2,
"name":"Smart Watch",
"availability":2,
"price":20700,
"delivery_time":2,
"description":"Multi-feature smartwatch with health tracking.",
"brand":"TechTime",
"rating":4.2,
"reviews":90,
"image":"images/smart_watch.jpeg"
})
products.append({
"id":3,
"name":"Gaming Laptop",
"availability":0,
"price":99900,
"delivery_time":5,
"description":"High-performance laptop for gaming and streaming.",
"brand":"GamePro",
"rating":4.7,
"reviews":210,
"image":"images/Gaming_Laptop.jpeg"
})
products.append({
"id":4,
"name":"Bluetooth Speaker",
"availability":10,
"price":6600,
"delivery_time":1,
"description":"Portable speaker with deep bass and long battery life.",
"brand":"SoundBlaster",
"rating":4.0,
"reviews":65,
"image":"images/Bluetooth_Speaker.jpeg"
})
products.append({
"id":5,
"name":"4K Monitor",
"availability":8,
"price":25000,
"delivery_time":7,
"description":"27-inch 4K UHD monitor with vibrant colors.",
"brand":"ViewMax",
"rating":4.3,
"reviews":77,
"image":"images/4K_Monitor.jpeg"
})
products.append({
"id":6,
"name":"Mechanical Keyboard",
"availability":4,
"price":9800,
"delivery_time":4,
"description":"RGB backlit mechanical keyboard with tactile keys.",
"brand":"KeyForce",
"rating":4.6,
"reviews":132,
"image":"images/Mechanical_Keyboard.jpeg"
})
products.append({
"id":7,
"name":"Webcam HD",
"availability":3,
"price":5600,
"delivery_time":6,
"description":"1080p HD webcam for video calls and streaming.",
"brand":"CamView",
"rating":4.1,
"reviews":45,
"image":"images/webcam.jpeg"
})
products.append({
"id":8,
"name":"External SSD",
"availability":9,
"price":8200,
"delivery_time":8,
"description":"Fast external SSD with 1TB of storage.",
"brand":"DataDrive",
"rating":4.4,
"reviews":88,
"image":"images/External_SSD.jpeg"
})
products.append({
"id":9,
"name":"Fitness Tracker",
"availability":1,
"price":4600,
"delivery_time":2,
"description":"Lightweight fitness tracker with heart rate monitor.",
"brand":"FitPlus",
"rating":3.9,
"reviews":73,
"image":"images/Fitness_Tracker.jpeg"
})
products.append({
"id":10,
"name":"Smartphone Stand",
"availability":7,
"price":2100,
"delivery_time":10,
"description":"Adjustable smartphone stand for desk use.",
"brand":"HoldIt",
"rating":4.0,
"reviews":150,
"image":"images/Smartphone_Stand.jpeg"
})

@app.route('/',methods=['GET','POST'])
def index():
 items=products.to_list()
 sort_key=request.form.get('sort_key','reviews')
 reverse=True if sort_key=='reviews' else False
 merge_sort(items,sort_key,reverse)
 return render_template('index.html',products=items,sort_key=sort_key)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
 items=products.to_list()
 product=next((p for p in items if p['id']==product_id),None)
 if product is None:
  abort(404)
 return render_template('product_detail.html',product=product)

@app.errorhandler(404)
def not_found(error):
 return render_template('404.html'),404

#if run as main program, start flask debug server on localhost:5000
if __name__=='__main__':
 app.run(debug=True)

# To add products, append a dictionary to 'products' linked list with keys:
# id,name,availability,price,delivery_time,description,brand,rating,reviews,image
# image paths are relative to 'static/' folder (eg images/product1.jpg)
# merge_sort sorts product list by key (string), reverse=True sorts descending
# Flask runs a webserver, serves pages for '/' and '/product/<id>' URLs, rendering html with product data
