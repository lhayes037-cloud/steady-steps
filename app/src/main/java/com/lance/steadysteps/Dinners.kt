package com.lance.steadysteps

object Dinners {
    const val BASE = "https://lhayes037-cloud.github.io/steady-steps/"

    // A 4 week rotating menu. Week 1 starts on the Monday below, then it repeats every 4 weeks.
    // Keep in step with docs/recipes.json (tools/make_menu.py builds that file).
    private const val ANCHOR_YEAR = 2026
    private const val ANCHOR_MONTH = 11   // November
    private const val ANCHOR_DAY = 30

    // index 0 = Monday
    val weeks = listOf(
        listOf(
            "Lemon Garlic Chicken with Roasted Broccoli and Rice",
            "Turkey Taco Lettuce Bowls",
            "Baked Salmon with Green Beans and Sweet Potato",
            "Chicken and Veggie Stir Fry over Rice",
            "Shrimp and Veggie Skillet with Quinoa",
            "Turkey and Bean Chili",
            "Sheet Pan Chicken Sausage and Veggies"
        ),
        listOf(
            "Chicken Fajita Bowls",
            "Garlic Shrimp with Zucchini Noodles",
            "Turkey and Potato Skillet",
            "Baked Cod with Roasted Asparagus",
            "Chicken Sausage Penne with Zucchini",
            "Chicken and Black Bean Soup",
            "Veggie Egg Fried Rice"
        ),
        listOf(
            "Lemon Herb Salmon with Green Beans and Rice",
            "Turkey Burger Lettuce Wraps with Sweet Potato Wedges",
            "Chicken and Broccoli over Quinoa",
            "Shrimp Taco Bowls",
            "Turkey Stuffed Bell Peppers",
            "Chicken Sausage and Potato Skillet with Green Beans",
            "Sheet Pan Chicken and Sweet Potatoes"
        ),
        listOf(
            "Tomato Garlic Chicken over Quinoa",
            "Turkey Chili Stuffed Sweet Potato",
            "Garlic Shrimp Stir Fry over Rice",
            "Salmon Rice Bowl with Broccoli",
            "Chicken Taco Salad",
            "Sausage and Veggie Soup",
            "Baked Chicken with Potatoes and Green Beans"
        )
    )
    val keys = listOf("mon", "tue", "wed", "thu", "fri", "sat", "sun")

    fun todayIndex(cal: java.util.Calendar = java.util.Calendar.getInstance()): Int =
        (cal.get(java.util.Calendar.DAY_OF_WEEK) + 5) % 7

    /** 0 to 3: which week of the rotation it is for the given date. */
    fun weekIndex(cal: java.util.Calendar = java.util.Calendar.getInstance()): Int {
        val a = java.time.LocalDate.of(ANCHOR_YEAR, ANCHOR_MONTH, ANCHOR_DAY)
        val t = java.time.LocalDate.of(cal.get(java.util.Calendar.YEAR), cal.get(java.util.Calendar.MONTH) + 1, cal.get(java.util.Calendar.DAY_OF_MONTH))
        val monday = t.minusDays(todayIndex(cal).toLong())
        val weeksSince = java.time.temporal.ChronoUnit.WEEKS.between(a, monday)
        return (((weeksSince % weeks.size) + weeks.size) % weeks.size).toInt()
    }

    fun message(i: Int, w: Int = weekIndex()): String =
        "Good morning! Dinner tonight is " + weeks[w][i] + ".\nRecipe: " + BASE + "?d=" + keys[i] + "&w=" + (w + 1) +
            "\nAll dinners this week: " + BASE + "week.html?w=" + (w + 1) +
            "\nGrocery list: " + BASE + "grocery.html?w=" + (w + 1)
}
