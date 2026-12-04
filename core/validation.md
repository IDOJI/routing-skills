# Final checks

- Check that the answer and files meet the requested deliverable, format, and constraints.
- Report paper claims, citations, and code execution results only to the extent verified. Cross-check data values, units, and aggregation criteria.
- When possible, run or render the result in the target environment. Otherwise distinguish checks performed from checks still needed.
- Check that prose appears directly in Markdown by default. If the user asked for the whole reply in a code block, verify that its outer `markdown` fence encloses all content and is longer than any backtick run inside. In either mode, check code fences and language tags, complete code, math delimiters, visual sources, and copyable links. For a saved Markdown file, verify the unwrapped body, relative links, and front matter.
- Check that visual values, units, denominators, proportions and conclusions agree with the source. Validate syntax before delivery and provide the source in the reply. A rendered or ChatGPT-only visual requires an explicit request.
- Compare the first visible Markdown heading with the requested starting level. Check each parent, child, and sibling against the heading prefix, number depth (when numbered), and emoji in the [output format](output-format.md#section-markers). Check code sections within their own outline.
- For standalone code, check that each referenced input, package, constant, and helper is supplied or defined in a clean session. For R review requests, verify that the requested results can be copied from the console and that inspection alone creates no files.
- For rule transformations, compare each block and rule code with its implemented condition, observed examples, and expected outputs. Check that unresolved keys, original text, and reasons remain available for review and that the final export gate is respected.
- Remove repeated explanations and object inventories that serve no downstream purpose. Retain material assumptions, actual failures, and checks that remain unverified.
