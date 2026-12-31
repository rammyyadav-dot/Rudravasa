import {z} from 'zod'
import records from '../.generated/briefs.json'
import data from './generated.json'
const rating=z.number().int().min(1).max(5).nullable()
const label=z.string().min(1)
const brief=z.object({
 url:z.string().regex(/^\/(?:[a-z0-9-]+\/)*$/), h1:label, sku:label, gateway:z.string(),keyword:label,summary:label,
 pace_score:rating,mobility_rating:rating,stay_tiers:z.array(z.enum(['Ashram','Heritage','Sanctuary'])),
 blackout_windows:z.array(z.object({start:z.iso.date(),end:z.iso.date()}).refine(w=>w.start<=w.end)).nullable(),
 buffer_hours:z.number().nonnegative().nullable(),privacy_level:z.enum(['private','shared']).nullable()
})
export type Brief=z.infer<typeof brief>
export const pages=brief.array().parse(records)
export const circuits=data.routes.map(r=>{
 const page=pages.find(p=>p.url.startsWith('/circuits/')&&p.h1===r.name)
 if(!page) throw Error(r.name)
 return {...r,...page}
})
export const phone=data.phone
