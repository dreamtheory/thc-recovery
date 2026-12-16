import {link} from './objects/link'
import {accessibleImage} from './objects/accessibleImage'
import {phone} from './objects/phone'
import {sectionHeading} from './objects/sectionHeading'
import {testimonial} from './documents/testimonial'
import {article} from './documents/article'
import {author} from './documents/author'
import {page} from './documents/page'
import {homePage} from './singletons/homePage'
import {siteSettings} from './singletons/siteSettings'

/** Types with exactly one document, edited from fixed entries in the sidebar. */
export const SINGLETON_TYPES = new Set(['homePage', 'siteSettings'])

export const schemaTypes = [
  // singletons
  homePage,
  siteSettings,
  // documents
  page,
  article,
  author,
  testimonial,
  // objects
  link,
  accessibleImage,
  phone,
  sectionHeading,
]
