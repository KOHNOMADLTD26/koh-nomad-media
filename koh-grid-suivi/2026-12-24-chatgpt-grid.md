# KOH GRID — 24 December 2026: reproducible two-cell handoff

Neither cell has been completed. No venue is claimed as newly discovered, no status is changed in `cases.json`, and no new place batch is indexed. Exact geometries computed locally using `h3-js@4.3.0` (same version as `koh-nomad/package.json`), `cellToLatLng` and `cellToBoundary`. Independently recomputed H3 res 7 for all existing geocoded Bangkok/Phnom Penh entries in the indexed feed: zero in each of these cells (not evidence of absence of venues). The public Overpass endpoint failed from the execution environment (connection timeout) and via browser (HTTP2 protocol error); OSM node pages not accessible via text search. Leave `todo` until a successful spatial query and official-email review. Do not infer a coordinate or node ID.

## Bangkok: `8764a4b12ffffff`

Center: 13.76787927198181, 100.52421351035622. Status: **todo**; existing indexed geocoded venues: 0.

Run this query in Overpass Turbo. Ways/relations are inventory hints only; the current import requirement is an independently confirmed OSM node for each delivered venue.

```overpass
[out:json][timeout:60];
(
  node["name"]["amenity"~"^(cafe|restaurant|coworking_space)$"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
  node["name"]["tourism"~"^(hotel|hostel|guest_house)$"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
  node["name"]["office"="coworking"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
  way["name"]["amenity"~"^(cafe|restaurant|coworking_space)$"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
  way["name"]["tourism"~"^(hotel|hostel|guest_house)$"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
  way["name"]["office"="coworking"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
  relation["name"]["amenity"~"^(cafe|restaurant|coworking_space)$"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
  relation["name"]["tourism"~"^(hotel|hostel|guest_house)$"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
  relation["name"]["office"="coworking"](poly:"13.7640167 100.5378887 13.7774410 100.5344335 13.7813035 100.5207575 13.7717412 100.5105375 13.7583167 100.5139939 13.7544547 100.5276692");
);
out center;
```

## Phnom Penh: `8765846a3ffffff`

Center: 11.56490943216612, 104.95161468391389. Status: **todo**; existing indexed geocoded venues: 0.

Run this query in Overpass Turbo. Ways/relations are inventory hints only; the current import requirement is an independently confirmed OSM node for each delivered venue.

```overpass
[out:json][timeout:60];
(
  node["name"]["amenity"~"^(cafe|restaurant|coworking_space)$"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
  node["name"]["tourism"~"^(hotel|hostel|guest_house)$"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
  node["name"]["office"="coworking"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
  way["name"]["amenity"~"^(cafe|restaurant|coworking_space)$"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
  way["name"]["tourism"~"^(hotel|hostel|guest_house)$"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
  way["name"]["office"="coworking"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
  relation["name"]["amenity"~"^(cafe|restaurant|coworking_space)$"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
  relation["name"]["tourism"~"^(hotel|hostel|guest_house)$"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
  relation["name"]["office"="coworking"](poly:"11.5609011 104.9649118 11.5742995 104.9617204 11.5783081 104.9484225 11.5689174 104.9383163 11.5555184 104.9415090 11.5515108 104.9548066");
);
out center;
```

## Release checks

1. Recompute `latLngToCell(lat, lon, 7)` for each returned node; keep only exact membership.
2. Record `https://www.openstreetmap.org/node/<actual id>` plus coordinates. Confirm identity/address and work suitability (not every restaurant or hotel is laptop-friendly).
3. Find a public business email explicitly published by the venue/operator; no guessing or webmail. Reconcile previous names/aliases, shared inboxes, HOLD, refusals, bounced and existing contact in Radar. Put only verified eligible entries in a new places-feed lot and index after review. Record exclusions without deleting published venues.
4. Mark the cell `done` only after actual inventory review, not after geometry or a failed request. No automatic outreach from this handoff.
