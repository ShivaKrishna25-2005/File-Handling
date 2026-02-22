#File reader:
filename=input("Enter a filename:")
try:
    with open(filename,"r") as file:
        content=file.read()
        print("file content.\n",content)
except FileNotFoundError:
    print("Error!.File not found.")
        


#OUTPUT
'''Enter a filename:learning
Error!.File not found.

Enter a filename:journey.txt
file content.
I started learning AI with curiosity.
I began with Python basics.
I practiced small coding tasks daily.
I learned about AI agents and automation.
Now I am building mini AI projects.'''
