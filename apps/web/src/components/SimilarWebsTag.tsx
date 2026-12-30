import { Link } from 'react-router-dom'

import { getRawWebIndex } from '@/lib/webData'
import { webIndexSchema } from '@/lib/webIndex'

/**
 * Tag for a web that closely repeats another one (`meta.similarTo`), with a
 * link to the other web. Names come from the web index, so they stay current;
 * an id that is not in the index is skipped.
 */
export function SimilarWebsTag({ ids }: { ids: string[] }) {
  const index = webIndexSchema.safeParse(getRawWebIndex())
  const webs = index.success ? index.data.webs.filter((entry) => ids.includes(entry.id)) : []
  if (webs.length === 0) return null
  return (
    <p
      className="-mt-2 mb-4 inline-flex flex-wrap items-baseline gap-x-1.5 rounded-xl bg-paper2 px-2.5 py-1 text-[12px] text-inkSoft"
      title="A closely related food web. Open it to compare."
    >
      <span className="text-[10px] font-semibold uppercase tracking-[0.6px]">Similar to</span>
      {webs.map((entry, i) => (
        <span key={entry.id}>
          <Link to={`/web/${entry.id}`} className="font-medium text-accent hover:underline">
            {entry.name}
          </Link>
          {i < webs.length - 1 && ','}
        </span>
      ))}
    </p>
  )
}
