# Best Practice: Separate data (content) from view (HTML)
def generate_blog_html(title, content):
    html_template = f"""
    <article class="blog-post">
        <h2>{title}</h2>
        <p>{content}</p>
        <a href="mailto:contact@yourbusiness.com" class="cta-button">Hire Me for This Strategy</a>
    </article>
    """
    return html_template


# Simulating a database of blog posts
posts = [
    {
        "title": "Real Estate Digital Strategy: Maximizing Engagement",
        "content": "In 2025, likes are currency. Real estate agents must leverage high-contrast imagery and vertical video tours...",
    }
]

# Generate the file
print("Building Blog Page...")
with open("blog.html", "w") as f:
    f.write(
        "<html><head><link rel='stylesheet' href='assets/css/style.css'></head><body><nav>...</nav><main>"
    )
    for post in posts:
        f.write(generate_blog_html(post["title"], post["content"]))
    f.write("</main></body></html>")
print("Build Complete! Open blog.html to see changes.")
