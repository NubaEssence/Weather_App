import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
from datetime import datetime

API_KEY = "77e266afe4c2af7192d4f7f56c42cd85"
DEFAULT_CITY = "Mumbai"

def get_weather(default=False):
    city_name = city_entry.get() if not default else DEFAULT_CITY
    if not city_name:
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return

    # Fetch weather forecast
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city_name}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code != 200:
        messagebox.showerror("Error", "City not found!")
        return

    data = response.json()
    forecast_list = data["list"]
    city_info = data["city"]

    # Current weather
    current = forecast_list[0]
    temp = current["main"]["temp"]
    desc = current["weather"][0]["description"].capitalize()
    humidity = current["main"]["humidity"]
    wind = current["wind"]["speed"]
    feels_like = current["main"]["feels_like"]
    pressure = current["main"]["pressure"]
    sunrise = datetime.fromtimestamp(city_info["sunrise"]).strftime("%I:%M %p")
    sunset = datetime.fromtimestamp(city_info["sunset"]).strftime("%I:%M %p")

    # Air quality
    lat, lon = city_info["coord"]["lat"], city_info["coord"]["lon"]
    try:
        aqi_data = requests.get(
            f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"
        ).json()
        aqi_value = aqi_data["list"][0]["main"]["aqi"]
        aqi_desc = ["Good", "Fair", "Moderate", "Poor", "Very Poor"][aqi_value - 1]
    except:
        aqi_value, aqi_desc = "?", "Unavailable"

    # --- Update Labels ---
    city_label.config(text=f"{city_name}")
    date_label.config(text=datetime.now().strftime("%A, %d %B %Y %I:%M %p"))
    temp_label.config(text=f"{int(temp)}°C")
    desc_label.config(text=desc)
    aqi_label.config(text=f"Air quality: {aqi_desc}")

    for widget in info_frame.winfo_children():
        widget.destroy()

    # Load images
    humidity_img = ImageTk.PhotoImage(Image.open(r"C:\\Users\\Admin\\Downloads\\humidity icon.png").resize((30,30)))
    wind_img = ImageTk.PhotoImage(Image.open(r"C:\\Users\\Admin\\Downloads\\small wind icon.png").resize((30,30)))
    feels_like_img = ImageTk.PhotoImage(Image.open(r"C:\\Users\\Admin\\Downloads\\feels like icon.png").resize((30,30)))
    pressure_img = ImageTk.PhotoImage(Image.open(r"C:\\Users\\Admin\\Downloads\\air pressure.png").resize((30,30)))
    sunrise_img = ImageTk.PhotoImage(Image.open(r"C:\\Users\\Admin\\Downloads\\sunriseee.png").resize((30,30)))
    sunset_img = ImageTk.PhotoImage(Image.open(r"C:\\Users\\Admin\\Downloads\\sunset.png").resize((30,30)))

    # references
    info_frame.imgs = [humidity_img, wind_img, feels_like_img, pressure_img, sunrise_img, sunset_img]

    # Row 0: Humidity | Wind
    tk.Label(info_frame, image=humidity_img).grid(row=0, column=0, padx=5, pady=2)
    tk.Label(info_frame, text=f"{humidity}% Humidity").grid(row=1, column=0, padx=5)
    tk.Label(info_frame, image=wind_img).grid(row=0, column=1, padx=5, pady=2)
    tk.Label(info_frame, text=f"{wind} m/s Wind").grid(row=1, column=1, padx=5)

    # Row 1: Feels Like | Pressure
    tk.Label(info_frame, image=feels_like_img).grid(row=2, column=0, padx=5, pady=2)
    tk.Label(info_frame, text=f"{int(feels_like)}°C Feels Like").grid(row=3, column=0, padx=5)
    tk.Label(info_frame, image=pressure_img).grid(row=2, column=1, padx=5, pady=2)
    tk.Label(info_frame, text=f"{pressure} hPa Pressure").grid(row=3, column=1, padx=5)

    # Row 2: Sunrise | Sunset
    tk.Label(info_frame, image=sunrise_img).grid(row=4, column=0, padx=5, pady=2)
    tk.Label(info_frame, text=f"{sunrise} Sunrise").grid(row=5, column=0, padx=5)
    tk.Label(info_frame, image=sunset_img).grid(row=4, column=1, padx=5, pady=2)
    tk.Label(info_frame, text=f"{sunset} Sunset").grid(row=5, column=1, padx=5)

    # Hourly Forecast (Now + next 3)
    for widget in forecast_frame.winfo_children():
        widget.destroy()

    for i, item in enumerate(forecast_list[0:4]):
        block = tk.Frame(forecast_frame, width=100, height=120)
        block.pack(side="left", padx=5, pady=5)
        block.pack_propagate(0)

        time_txt = "Now" if i == 0 else datetime.fromtimestamp(item["dt"]).strftime("%I:%M %p")
        t = int(item["main"]["temp"])
        w_desc = item["weather"][0]["main"].lower()

        # Choosen icon
        if "rain" in w_desc:
            icon_path = r"C:\Users\Admin\Downloads\rainy cloud.png"
        elif "cloud" in w_desc:
            icon_path = r"C:\Users\Admin\Downloads\cloud_y.png"
        elif "clear" in w_desc:
            icon_path = r"C:\Users\Admin\Downloads\clear_cloud.png"
        else:
            icon_path = r"C:\Users\Admin\Downloads\windy cloud.png"

        img = Image.open(icon_path).resize((50, 50))
        img_photo = ImageTk.PhotoImage(img)
        block.img = img_photo 

        tk.Label(block, text=time_txt,  font=("Arial", 10)).pack(pady=2)
        tk.Label(block, image=img_photo).pack(pady=2)
        tk.Label(block, text=f"{t}°C", font=("Arial", 12, "bold")).pack(pady=2)


# Tkinter UI
root = tk.Tk()
root.title("Weather App by Nuba")
root.geometry("480x780")
root.config(bg="#e4ecee")

# App Icon
icon_img = tk.PhotoImage(file=r"C:\Users\Admin\Downloads\weather_icon.png")
root.iconphoto(False, icon_img)

# Date
date_label = tk.Label(root, text="", font=("Arial", 12))
date_label.pack(pady=8)

# City Entry
city_entry = tk.Entry(root, font=("Arial", 14), width=40)
city_entry.pack(pady=5)
city_entry.insert(0, "Enter city name...")

def on_entry_click(event):
    if city_entry.get() == 'Enter city name...':
        city_entry.delete(0, "end")
city_entry.bind('<FocusIn>', on_entry_click)

search_button = tk.Button(root, text="Search", command=lambda: get_weather(False))
search_button.place(x=400, y=43, width=100, height=28)

# City Name
city_label = tk.Label(root, bg="#e4ecee", text=DEFAULT_CITY, font=("Segoe UI", 20, "bold"))
city_label.pack(pady=5)

# Current Temp
temp_label = tk.Label(root, bg="#e4ecee", text="", font=("Arial", 50, "bold"))
temp_label.pack(pady=10)

# Weather Description
desc_label = tk.Label(root, bg="#e4ecee", text="", font=("Arial", 14), justify="center")
desc_label.pack()

# Current Weather Info Frame
info_frame = tk.Frame(root)
info_frame.pack(pady=10)

# Air Quality Box
aqi_frame = tk.Frame(root, bg="#e4ecee", width=200, height=60)
aqi_frame.pack(pady=10)
aqi_frame.pack_propagate(0)
aqi_label = tk.Label(aqi_frame, text="", font=("Arial", 14), bg="#e4ecee")
aqi_label.pack(expand=True)

# Hourly Forecast Frame
forecast_frame = tk.Frame(root, bg="#f5f5f5")
forecast_frame.pack(pady=15)

# Default load
get_weather(default=True)


root.mainloop()










