import type {StructureResolver} from 'sanity/structure'
import {HomeIcon} from '@sanity/icons/Home'
import {CogIcon} from '@sanity/icons/Cog'

export const structure: StructureResolver = (S) =>
  S.list()
    .title('Content')
    .items([
      S.listItem()
        .title('Homepage')
        .id('homePage')
        .icon(HomeIcon)
        .child(S.document().schemaType('homePage').documentId('homePage').title('Homepage')),
      S.listItem()
        .title('Site settings')
        .id('siteSettings')
        .icon(CogIcon)
        .child(S.document().schemaType('siteSettings').documentId('siteSettings').title('Site settings')),
      S.divider(),
      S.listItem()
        .title('Pages')
        .id('pages')
        .schemaType('page')
        .child(
          S.list()
            .title('Pages')
            .items(
              ['About', 'Programs', 'Therapies', 'Addictions', 'Areas served', 'Get help'].map((section) =>
                S.listItem()
                  .title(section)
                  .id(`pages-${section.toLowerCase().replace(/\s+/g, '-')}`)
                  .child(
                    S.documentTypeList('page')
                      .title(section)
                      .filter('_type == "page" && section == $section')
                      .params({section})
                      .defaultOrdering([{field: 'slug.current', direction: 'asc'}]),
                  ),
              ),
            ),
        ),
      S.divider(),
      S.documentTypeListItem('article').title('Articles'),
      S.documentTypeListItem('author').title('Authors'),
      S.divider(),
      S.documentTypeListItem('testimonial').title('Testimonials'),
    ])
