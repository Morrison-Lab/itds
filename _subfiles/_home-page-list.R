# Print the home page's list of pages from the sidebar in _quarto-website.yml,
# so that a page added to the sidebar appears on the home page too.
# Each page's title and `home-summary` come from its own front matter.

format_page_item <- function(page) {
  front_matter <- rmarkdown::yaml_front_matter(page)
  summary <- front_matter[["home-summary"]]
  if (is.null(summary)) {
    stop("Add a `home-summary` to the front matter of ", page, call. = FALSE)
  }
  summary_text <- trimws(summary)
  indented <- gsub("\n", "\n  ", summary_text, fixed = TRUE)
  paste0("- [", front_matter$title, "](", page, "):\n  ", indented)
}

website <- yaml::read_yaml("_quarto-website.yml")
for (section in website$website$sidebar$contents) {
  cat("### ", section$section, " {.unnumbered}\n\n", sep = "")
  page_items <- vapply(section$contents, format_page_item, character(1))
  cat(page_items, "", sep = "\n")
}
