# A simple loop in pure Python
for i in range(5):
    print(f"Item {i}")

# Same loop, but returning data for a webpage
def item_list(request):
    items = [f"Item {i}" for i in range(5)]
    return render(request, 'list.html', {'items': items})