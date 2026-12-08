// Grab the elements we need from the page.
const form = document.getElementById("date-form");
const startInput = document.getElementById("start-date");
const endInput = document.getElementById("end-date");
const includeEnd = document.getElementById("include-end");
const result = document.getElementById("result");

const MS_PER_DAY = 24 * 60 * 60 * 1000;

// Turn "YYYY-MM-DD" into a UTC timestamp. Using UTC avoids
// daylight-saving shifts that would otherwise make some answers off by one.
function toUtc(value) {
  const [year, month, day] = value.split("-").map(Number);
  return Date.UTC(year, month - 1, day);
}

form.addEventListener("submit", (event) => {
  event.preventDefault(); // stop the page from reloading

  if (!startInput.value || !endInput.value) {
    result.textContent = "Please pick both dates.";
    result.className = "error";
    return;
  }

  let days = Math.round((toUtc(endInput.value) - toUtc(startInput.value)) / MS_PER_DAY);
  const backwards = days < 0;
  days = Math.abs(days);

  if (includeEnd.checked) {
    days += 1;
  }

  const unit = days === 1 ? "day" : "days";
  result.className = "";
  result.textContent = backwards
    ? `${days} ${unit} (the end date is before the start date)`
    : `${days} ${unit}`;
});
