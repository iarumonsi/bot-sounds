import sys
sys.path.append('.')

print("Hello world")

welcome_string = "Welcome! How can help you."
print(welcome_string)

while True:
   user_input = input("User: ") 
   if user_input.lower() in ['exit', 'quit', 'bye']:
        print("Exiting. Goodbye!")
        break
   
   if user_input.lower() in ['name']:
        print("My name is Ani")
        continue
   
   if user_input.lower() in ['job', 'what do you do']:
       print("I help people")
       continue
   
   if user_input.lower() in ['spell bread']:
       print("B.R.E.A.D")
       continue 
   
   if user_input.lower() in ['what does tatiyok play', 'tatiyoks fav games', 'tatiyoks games', 'my games']:
       print("Cyberpunk, Final fantasy, Star ocean.")
       continue
   
   if user_input.lower() in ['many animes', 'where to get to watch all animes', 'animes']:
       print("Aniwatch.")
       continue
   
   if user_input.lower() in ['names of rumonsi', 'rumonsi']:
       print("Tatiyok, Nanay jia, Ia, Sia, Ri.")
       continue
   
   if user_input.lower() in ['name of the pets', 'rumonsi pets']:
       print("Charlie, Huksly, Chu chu, Izu & Fowers, Bawi.")
       continue
   
   if user_input.lower() in ['rainbow colors', 'colors of the rain bow', 'colors']:
       print("Red, Orange, Yellow, Green, Blue, Purple.")
       continue
   if user_input.lower() in ['whats a telepath', 'telepath']:
       print("a person that can read minds")
       continue

   print(f"Echo: {user_input}")