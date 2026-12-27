import shpg


def test_page_link_labels():
    target = shpg.Page()
    text_link = target.link("Details")
    label = shpg.HTMLTag("strong", "Details", classname="highlight")
    tag_link = target.link(label)
    target.filename = "details.html"

    assert shpg.decode_tmp_tags(text_link, [target]) == '<a href="details.html">Details</a>'
    assert shpg.decode_tmp_tags(tag_link, [target]) == (
        '<a href="details.html"><strong class="highlight">Details</strong></a>'
    )
