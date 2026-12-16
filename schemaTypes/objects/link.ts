import {defineField, defineType} from 'sanity'
import {LinkIcon} from '@sanity/icons/Link'

/**
 * A labelled link. `href` accepts a site path (/admissions), an on-page
 * anchor (#programs), a full URL (https://…), a phone link (tel:+1…) or an
 * email link (mailto:…).
 */
export const link = defineType({
  name: 'link',
  title: 'Link',
  type: 'object',
  icon: LinkIcon,
  fields: [
    defineField({
      name: 'label',
      type: 'string',
      validation: (rule) => rule.required(),
    }),
    defineField({
      name: 'href',
      title: 'URL or path',
      type: 'string',
      description: 'For example /admissions, #programs, https://…, tel:+18884832271 or mailto:…',
      validation: (rule) =>
        rule.required().custom((value) => {
          if (!value) return true
          return /^(\/|#|https?:\/\/|tel:|mailto:)/.test(value)
            ? true
            : 'Start with /, #, https://, tel: or mailto:'
        }),
    }),
    defineField({
      name: 'openInNewTab',
      type: 'boolean',
      initialValue: false,
      hidden: ({parent}) => !/^https?:/.test(parent?.href ?? ''),
    }),
  ],
  preview: {
    select: {title: 'label', subtitle: 'href'},
  },
})
