/*
  site.js — the only JavaScript on the site. It does two small things:

  1. The ☰ menu button on phones shows and hides the menu.
  2. The lightbox: clicking an artwork in a gallery shows it large, with
     arrows to step through the gallery. (Without this file, clicking an
     artwork would simply open the image by itself, which still works.)
*/


// 1. Phone menu button
const menuButton = document.querySelector(".menu-button");
if (menuButton) {
	menuButton.addEventListener("click", () => {
		document.body.classList.toggle("menu-open");
	});
}


// 2. Lightbox
const links = [...document.querySelectorAll(".gallery a")];

if (links.length > 0) {
	// Build the lightbox once and add it to the page.
	const lightbox = document.createElement("dialog");
	lightbox.className = "lightbox";
	lightbox.innerHTML = `
		<figure tabindex="-1" autofocus>
			<img alt="">
			<figcaption></figcaption>
		</figure>
		<button class="previous" aria-label="Previous">‹</button>
		<button class="next" aria-label="Next">›</button>
		<button class="close" aria-label="Close">×</button>
	`;
	document.body.append(lightbox);

	const image = lightbox.querySelector("img");
	const caption = lightbox.querySelector("figcaption");
	let current = 0;

	// Show artwork number `index` (wrapping around at either end).
	function show(index) {
		current = (index + links.length) % links.length;
		const link = links[current];
		image.src = link.href;
		image.alt = link.querySelector("img").alt;
		caption.textContent = link.title; // the link's title="..." if it has one
	}

	links.forEach((link, index) => {
		link.addEventListener("click", (event) => {
			event.preventDefault(); // don't leave the page
			show(index);
			lightbox.showModal();
		});
	});

	lightbox.querySelector(".previous").addEventListener("click", () => show(current - 1));
	lightbox.querySelector(".next").addEventListener("click", () => show(current + 1));
	lightbox.querySelector(".close").addEventListener("click", () => lightbox.close());

	// Clicking the white space around the artwork also closes it.
	lightbox.addEventListener("click", (event) => {
		if (event.target === lightbox || event.target.tagName === "FIGURE") {
			lightbox.close();
		}
	});

	// Arrow keys step through; the Escape key closes (built into <dialog>).
	lightbox.addEventListener("keydown", (event) => {
		if (event.key === "ArrowLeft") show(current - 1);
		if (event.key === "ArrowRight") show(current + 1);
	});
}
