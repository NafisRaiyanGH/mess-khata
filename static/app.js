// Small progressive enhancements. The app works without JavaScript too.
document.addEventListener("DOMContentLoaded", () => {
  const mealDate = document.querySelector('input[name="meal_date"]');
  if (mealDate && !mealDate.min) {
    mealDate.min = new Date().toISOString().slice(0, 10);
  }
});
