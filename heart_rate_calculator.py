# Heart Rate Calculator

print("💓 Heart Rate Calculator 💓")

# Step 1: Get user input
beats = int(input("Enter the number of heartbeats counted in 10 seconds: "))

# Step 2: Calculate BPM
bpm = beats * 6  # 10 seconds * 6 = 1 minute

# Step 3: Display BPM
print(f"\nYour estimated heart rate is: {bpm} BPM")

# Step 4: Show category
if bpm < 60:
    print("Your heart rate is Low (Bradycardia)")
elif 60 <= bpm <= 100:
    print("Your heart rate is Normal")
else:
    print("Your heart rate is High (Tachycardia)")
