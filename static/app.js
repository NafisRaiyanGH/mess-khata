// Small progressive enhancements. The app works without JavaScript too.
document.addEventListener("DOMContentLoaded", () => {
  const mealDate = document.querySelector('input[name="meal_date"]');
  if (mealDate && !mealDate.min) {
    const today = new Date();
    const localToday = [
      today.getFullYear(),
      String(today.getMonth() + 1).padStart(2, "0"),
      String(today.getDate()).padStart(2, "0"),
    ].join("-");
    mealDate.min = localToday;
  }
});
