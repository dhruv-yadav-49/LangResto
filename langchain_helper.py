import random

# Mock data — simulates what a real LangChain + OpenAI chain would return
MOCK_DATA = {
    "Indian": [
        {"restaurant_name": "Spice Symphony", "menu_items": "Butter Chicken, Palak Paneer, Biryani, Naan, Mango Lassi"},
        {"restaurant_name": "Masala Mantra", "menu_items": "Dal Makhani, Chicken Tikka, Rogan Josh, Gulab Jamun, Chai"},
        {"restaurant_name": "The Curry House", "menu_items": "Samosa, Chole Bhature, Tandoori Chicken, Kheer, Lassi"},
    ],
    "Italian": [
        {"restaurant_name": "Bella Napoli", "menu_items": "Margherita Pizza, Spaghetti Carbonara, Tiramisu, Bruschetta, Risotto"},
        {"restaurant_name": "La Dolce Vita", "menu_items": "Penne Arrabbiata, Lasagna, Gelato, Focaccia, Minestrone"},
        {"restaurant_name": "Trattoria Roma", "menu_items": "Tagliatelle al Ragù, Osso Buco, Panna Cotta, Caprese Salad, Espresso"},
    ],
    "Mexican": [
        {"restaurant_name": "Casa Fuego", "menu_items": "Tacos al Pastor, Guacamole, Enchiladas, Churros, Horchata"},
        {"restaurant_name": "El Rancho Loco", "menu_items": "Burritos, Quesadillas, Nachos, Flan, Margarita"},
        {"restaurant_name": "Taco Fiesta", "menu_items": "Carne Asada Tacos, Tamales, Salsa Verde, Tres Leches, Agua Fresca"},
    ],
    "Arabic": [
        {"restaurant_name": "Al Basha Grill", "menu_items": "Hummus, Shawarma, Falafel, Baklava, Mint Tea"},
        {"restaurant_name": "Sahara Nights", "menu_items": "Kebabs, Fattoush, Mansaf, Kunafa, Turkish Coffee"},
        {"restaurant_name": "Desert Rose Kitchen", "menu_items": "Meze Platter, Grilled Lamb, Tabouleh, Basbousa, Jallab"},
    ],
    "Chinese": [
        {"restaurant_name": "Golden Dragon Palace", "menu_items": "Dim Sum, Kung Pao Chicken, Fried Rice, Spring Rolls, Mango Pudding"},
        {"restaurant_name": "Jade Garden", "menu_items": "Peking Duck, Hot and Sour Soup, Mapo Tofu, Dumplings, Jasmine Tea"},
        {"restaurant_name": "The Wok Master", "menu_items": "Chow Mein, Sweet and Sour Pork, Wonton Soup, Egg Tarts, Bubble Tea"},
    ],
}


def generate_resturant_name_and_items(cuisine):
    """
    Mock function that simulates a LangChain chain returning
    a restaurant name and menu items for a given cuisine.
    """
    options = MOCK_DATA.get(cuisine, [])
    if not options:
        return {
            "restaurant_name": "The Global Kitchen",
            "menu_items": "Chef's Special, Seasonal Dish, House Salad, Dessert of the Day",
        }
    return random.choice(options)
