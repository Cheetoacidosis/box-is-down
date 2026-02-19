import requests
#URL to download the webpage from
boxURL = "https://status.box.com"

response = requests.get(boxURL) #HTTP Response object

#Check that the attempt was successful.
print(response.status_code)
if (response.status_code != 200):
	#kill everything
	print("Box is like.... super down")

#Store response to a file
with open("boxStatus.html", 'wb') as f:
	f.write(response.content)

#Search through file for the magic words
isOperational = response.text.find("All Systems Operational")


#Tell the world if things be workin
if isOperational > 0:
	print("Box is up")
else:
	print("BOX IS FUCKING DOWN EVERYONE!!!!!")
