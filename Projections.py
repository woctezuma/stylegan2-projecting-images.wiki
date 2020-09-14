url = 'https://raw.githubusercontent.com/wiki/woctezuma/stylegan2-projecting-images/results'

width = 250

text0 = '# Projections'
text1 = '<img alt="Aligned target image" src="{}/aligned_images/{:02d}.jpg" width="{}">'
text2 = '<img alt="W1 projected image" src="{}/generated_images_tiled/{:02d}.jpg" width="{}">'
text3 = '<img alt="W18 projected image" src="{}/generated_images_no_tiled/{:02d}.jpg" width="{}">'
text4 = '## Cases {}'
text5 = 'From top to bottom: aligned target image, projection with `W(1,*)`, projection with `W(18,*)`.'


def get_str(text, index):
    s = text.format(url, index, width)

    return s

num_images = 42
batch_length = 3

print(text0)

for i in range(1, num_images, batch_length):
    s = text4.format([i + j for j in range(batch_length)])

    print()
    print(s)

    print()
    print(text5)

    for text in [text1, text2, text3]:
        s = ''.join([
            get_str(text, index=i + j)
            for j in range(batch_length)
        ])

        print()
        print(s)
