# Devirtualized pseudocode — chain driver_1404134d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404134d9` |
| seed | `0x5b7d551679867560` |
| insns_emulated | `3652` |
| expected_insns | `949` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb12f600a071ab150` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 6372 |
| stmts after lifting | 2152 |
| constant-only writes before fold | 1224 |
| constant-only writes after fold  | 1224 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 609 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x110b7f54425cd8fc
   rcx = 0x642a12721bcb6795
   rdx = 0xb12f600a071a9ce4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb12f600a071ab152
```

## CSE common sub-expressions

```
    t1 = (v2820 & v2833)
    t2 = (v2835 >> 0x26)
    t3 = (v3430 ^ v2053)
    t4 = (v4708 ^ v4704)
    t5 = (v4710 * v4704)
    t6 = (v4721 >> 0x3c)
    t7 = (v4730 >> 0x20)
    t8 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
    t9 = (v4748 ^ v4746)
   t10 = (v4752 * v4746)
   t11 = (v4763 >> 0x3c)
   t12 = (v4772 >> 0x20)
   t13 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t14 = (v4739 ^ v4717)
   t15 = (v4788 * v4704)
   t16 = (v4781 ^ v4759)
   t17 = (v4799 * v4746)
   t18 = (v4795 ^ v4806)
   t19 = (v4817 ^ v4810)
   t20 = (v4841 ^ v4839)
   t21 = (v4843 * v4839)
   t22 = (v4854 >> 0x3c)
   t23 = (v4863 >> 0x20)
   t24 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t25 = (v4872 ^ v4850)
   t26 = (v4879 * v4839)
   t27 = (v4886 ^ v4806)
   t28 = (v4897 ^ v4890)
   t29 = (v4974 | v4899)
   t30 = concat(extract<63:8>(v4976), ((v4981 == 1) ? 0x1 : 0x0))
   t31 = (v4987 ^ v4985)
   t32 = (v5000 * v4985)
   t33 = (v5011 >> 0x3c)
   t34 = (v5020 >> 0x20)
   t35 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t36 = (v5029 ^ v5007)
   t37 = (v5049 * v4985)
   t38 = (v5056 ^ v4806)
   t39 = (v5076 ^ v5069)
   t40 = concat(0x0, ((v5083 == 1) ? 0x1 : 0x0))
   t41 = (v5124 ^ v5122)
   t42 = (v5126 * v5122)
   t43 = (v5137 >> 0x3c)
   t44 = (v5146 >> 0x20)
   t45 = (v5148 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
   t46 = (v5155 ^ v5133)
   t47 = (v5162 * v5122)
   t48 = (v5169 ^ v4806)
   t49 = (v5196 + v5188)
   t50 = (v5662 ^ v5658)
   t51 = (v5664 * v5658)
   t52 = (v5675 >> 0x3c)
   t53 = (v5684 >> 0x20)
   t54 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
   t55 = (v5693 ^ v5671)
   t56 = (v5710 * v5658)
   t57 = (v5723 ^ v5721)
   t58 = (v5725 * v5721)
   t59 = (v5736 >> 0x3c)
   t60 = (v5745 >> 0x20)
   t61 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
   t62 = (v5754 ^ v5732)
   t63 = (v5761 * v5721)
   t64 = (v5768 ^ v5717)
   t65 = (v5781 ^ v5779)
   t66 = (v5783 * v5779)
   t67 = (v5794 >> 0x3c)
   t68 = (v5803 >> 0x20)
   t69 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
   t70 = (v5819 ^ v5772)
   t71 = (v5812 ^ v5790)
   t72 = (v5828 * v5779)
   t73 = (v5835 ^ v5717)
   t74 = (v5846 ^ v5839)
   t75 = (v5848 | v5821)
   t76 = (v5864 ^ v5862)
   t77 = (v5866 * v5862)
   t78 = (v5877 >> 0x3c)
   t79 = (v5886 >> 0x20)
   t80 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
   t81 = (v5895 ^ v5873)
   t82 = (v5902 * v5862)
   t83 = (v5909 ^ v5717)
   t84 = (v5920 ^ v5913)
   t85 = (v5922 | v5855)
   t86 = concat(0x0, ((v5993 == 1) ? 0x1 : 0x0))
   t87 = (v5999 ^ v5997)
   t88 = (v6001 * v5997)
   t89 = (v6012 >> 0x3c)
   t90 = (v6021 >> 0x20)
   t91 = (v6023 >> (zext<64>(extract<7:0>(v6014)) & 0x3f))
   t92 = (v6030 ^ v6008)
   t93 = (v6044 * v5997)
   t94 = (v6051 ^ v5717)
   t95 = (v6105 + v6097)
   t96 = (v6186 - v6184)
   t97 = -(v6230)
   t98 = (v6266 - v6230)
   t99 = (v6396 - v6398)
  t100 = (v6442 + v6398)
  t101 = zext<?>(v6504)
  t102 = zext<?>(v6512)
  t103 = zext<?>(v6544)
  t104 = (v6579 >> 0x1d)
  t105 = zext<?>(v6588)
  t106 = zext<?>(v6591)
  t107 = concat(0x0, (((~(v6608) & ~(v6612)) == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, (((~(v6625) & ~(v6629)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6633)
  t110 = zext<?>(v6644)
  t111 = zext<?>(v6652)
  t112 = zext<?>(v6661)
  t113 = zext<?>(v6670)
  t114 = (v6662 << 0x1d)
  t115 = (v6521 >> 0x3a)
  t116 = concat(0x0, extract<7:0>(v6699))
  t117 = concat(0x0, (((~(v6717) & ~(v6721)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6725)
  t119 = concat(extract<63:8>(v6726), ((v6739 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, ((((~(v6608) & ~(v6612)) == 1) ? 0x1 : 0x0) & ((v6739 == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, (((((~(v6608) & ~(v6612)) == 1) ? 0x1 : 0x0) & ((v6739 == 1) ? 0x1 : 0x0)) | (((~(v6717) & ~(v6721)) == 1) ? 0x1 : 0x0)))
  t122 = concat(extract<63:8>(v6726), (((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6767)
  t124 = zext<?>(v6776)
  t125 = concat(extract<63:8>(v6645), ((v6790 == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, (extract<7:0>(v6699) + (((((~(v6608) & ~(v6612)) == 1) ? 0x1 : 0x0) & ((v6739 == 1) ? 0x1 : 0x0)) | (((~(v6717) & ~(v6721)) == 1) ? 0x1 : 0x0))))
  t127 = concat(0x0, ((((~(v6625) & ~(v6629)) == 1) ? 0x1 : 0x0) & ((v6790 == 1) ? 0x1 : 0x0)))
  t128 = concat(0x0, (((((~(v6625) & ~(v6629)) == 1) ? 0x1 : 0x0) & ((v6790 == 1) ? 0x1 : 0x0)) | (((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0)))
  t129 = concat(0x0, ((((((~(v6625) & ~(v6629)) == 1) ? 0x1 : 0x0) & ((v6790 == 1) ? 0x1 : 0x0)) | (((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6699)))
  t130 = concat(0x0, ((extract<7:0>(v6699) + (((((~(v6608) & ~(v6612)) == 1) ? 0x1 : 0x0) & ((v6739 == 1) ? 0x1 : 0x0)) | (((~(v6717) & ~(v6721)) == 1) ? 0x1 : 0x0))) - ((((((~(v6625) & ~(v6629)) == 1) ? 0x1 : 0x0) & ((v6790 == 1) ? 0x1 : 0x0)) | (((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6699))))
  t131 = (v6685 & v6840)
  t132 = zext<?>(v6850)
  t133 = (v6851 << 0x3a)
  t134 = (v6842 | v6853)
  t135 = (v6867 - v6860)
  t136 = (v6877 + v6860)
  t137 = (v6986 | v4899)
  t138 = (v6995 - v6997)
  t139 = (v6988 | v4819)
  t140 = concat(0x6000000004, ((v7023 == 0) ? 0x1 : 0x0))
  t141 = concat(0x6000000004, (((v7023 == 0) ? 0x1 : 0x0) | 0x1))
  t142 = concat(0x6000000004, ((((v7023 == 0) ? 0x1 : 0x0) | 0x1) & 0xb9))
  t143 = zext<?>(v7129)
  t144 = (v7139 * v6999)
  t145 = (v7148 + v6997)
  t146 = (v7173 - v7171)
  t147 = -(v7171)
  t148 = (v7303 - v7301)
  t149 = (v7347 + v7339)
  t150 = (v7737 * v7735)
  t151 = (v7743 >> 0x20)
  t152 = (v7752 >> 0x3c)
  t153 = (v7745 >> (zext<64>(extract<7:0>(v7754)) & 0x3f))
  t154 = (v7761 ^ v7739)
  t155 = (v7768 * v7735)
  t156 = (v7775 ^ v7733)
  t157 = concat(extract<63:8>(v7673), 0x0)
  t158 = (v7790 * v7779)
  t159 = (v7796 ^ v7733)
  t160 = (v7798 ^ v7792)
  t161 = (v7812 * v7779)
  t162 = (v7818 - v7814)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v3571)
  t248 = extract<55:48>(v3571)
  t249 = extract<47:40>(v3571)
  t250 = extract<39:32>(v3571)
  t251 = extract<31:24>(v3571)
  t252 = extract<23:16>(v3571)
  t253 = extract<15:8>(v3571)
  t254 = extract<63:56>(v4527)
  t255 = extract<55:48>(v4527)
  t256 = extract<47:40>(v4527)
  t257 = extract<39:32>(v4527)
  t258 = extract<31:24>(v4527)
  t259 = extract<23:16>(v4527)
  t260 = extract<15:8>(v4527)
  t261 = extract<63:56>(v4540)
  t262 = extract<55:48>(v4540)
  t263 = extract<47:40>(v4540)
  t264 = extract<39:32>(v4540)
  t265 = extract<31:24>(v4540)
  t266 = extract<23:16>(v4540)
  t267 = extract<15:8>(v4540)
  t268 = extract<63:56>(v4553)
  t269 = extract<55:48>(v4553)
  t270 = extract<47:40>(v4553)
  t271 = extract<39:32>(v4553)
  t272 = extract<31:24>(v4553)
  t273 = extract<23:16>(v4553)
  t274 = extract<15:8>(v4553)
  t275 = extract<63:56>(v4566)
  t276 = extract<55:48>(v4566)
  t277 = extract<47:40>(v4566)
  t278 = extract<39:32>(v4566)
  t279 = extract<31:24>(v4566)
  t280 = extract<23:16>(v4566)
  t281 = extract<15:8>(v4566)
  t282 = extract<63:56>(v4579)
  t283 = extract<55:48>(v4579)
  t284 = extract<47:40>(v4579)
  t285 = extract<39:32>(v4579)
  t286 = extract<31:24>(v4579)
  t287 = extract<23:16>(v4579)
  t288 = extract<15:8>(v4579)
  t289 = extract<63:56>(v4592)
  t290 = extract<55:48>(v4592)
  t291 = extract<47:40>(v4592)
  t292 = extract<39:32>(v4592)
  t293 = extract<31:24>(v4592)
  t294 = extract<23:16>(v4592)
  t295 = extract<15:8>(v4592)
  t296 = extract<63:56>(v4607)
  t297 = extract<55:48>(v4607)
  t298 = extract<47:40>(v4607)
  t299 = extract<39:32>(v4607)
  t300 = extract<31:24>(v4607)
  t301 = extract<23:16>(v4607)
  t302 = extract<15:8>(v4607)
  t303 = extract<63:56>(v4819)
  t304 = extract<55:48>(v4819)
  t305 = extract<47:40>(v4819)
  t306 = extract<39:32>(v4819)
  t307 = extract<31:24>(v4819)
  t308 = extract<23:16>(v4819)
  t309 = extract<15:8>(v4819)
  t310 = extract<63:56>(v4899)
  t311 = extract<55:48>(v4899)
  t312 = extract<47:40>(v4899)
  t313 = extract<39:32>(v4899)
  t314 = extract<31:24>(v4899)
  t315 = extract<23:16>(v4899)
  t316 = extract<15:8>(v4899)
  t317 = extract<63:56>(v4750)
  t318 = extract<55:48>(v4750)
  t319 = extract<47:40>(v4750)
  t320 = extract<39:32>(v4750)
  t321 = extract<31:24>(v4750)
  t322 = extract<23:16>(v4750)
  t323 = extract<15:8>(v4750)
  t324 = extract<63:56>(v5078)
  t325 = extract<55:48>(v5078)
  t326 = extract<47:40>(v5078)
  t327 = extract<39:32>(v5078)
  t328 = extract<31:24>(v5078)
  t329 = extract<23:16>(v5078)
  t330 = extract<15:8>(v5078)
  t331 = extract<63:56>(v6055)
  t332 = extract<55:48>(v6055)
  t333 = extract<47:40>(v6055)
  t334 = extract<39:32>(v6055)
  t335 = extract<31:24>(v6055)
  t336 = extract<23:16>(v6055)
  t337 = extract<15:8>(v6055)
  t338 = extract<63:56>(v6446)
  t339 = extract<55:48>(v6446)
  t340 = extract<47:40>(v6446)
  t341 = extract<39:32>(v6446)
  t342 = extract<31:24>(v6446)
  t343 = extract<23:16>(v6446)
  t344 = extract<15:8>(v6446)
  t345 = extract<31:0>(v5660)
  t346 = (v6512 & 0x1fffffff)
  t347 = extract<31:0>(v6581)
  t348 = -(v6544)
  t349 = (v6588 + extract<31:0>(v6614))
  t350 = (v6633 & 0x1fffffff)
  t351 = (v6633 - v6591)
  t352 = (v6652 - extract<31:0>(v6631))
  t353 = (0x1fffffff & v6661)
  t354 = -(v6644)
  t355 = (extract<31:0>(v6581) + extract<31:0>(v6614))
  t356 = (v6725 & 0x1fffffff)
  t357 = (v6670 - v6644)
  t358 = (v6591 + extract<31:0>(v6631))
  t359 = -(v6767)
  t360 = (v6776 & 0x1fffffff)
  t361 = ((extract<7:0>(v6699) + (((((~(v6608) & ~(v6612)) == 1) ? 0x1 : 0x0) & ((v6739 == 1) ? 0x1 : 0x0)) | (((~(v6717) & ~(v6721)) == 1) ? 0x1 : 0x0))) - ((((((~(v6625) & ~(v6629)) == 1) ? 0x1 : 0x0) & ((v6790 == 1) ? 0x1 : 0x0)) | (((~(v6759) & ~(v6763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6699)))
  t362 = zext<?>(v6849)
  t363 = extract<63:56>(v6361)
  t364 = extract<55:48>(v6361)
  t365 = extract<47:40>(v6361)
  t366 = extract<39:32>(v6361)
  t367 = extract<31:24>(v6361)
  t368 = extract<23:16>(v6361)
  t369 = extract<15:8>(v6361)
  t370 = extract<63:56>(v7051)
  t371 = extract<55:48>(v7051)
  t372 = extract<47:40>(v7051)
  t373 = extract<39:32>(v7051)
  t374 = extract<31:24>(v7051)
  t375 = extract<23:16>(v7051)
  t376 = extract<15:8>(v7051)
  t377 = extract<63:56>(v6889)
  t378 = extract<55:48>(v6889)
  t379 = extract<47:40>(v6889)
  t380 = extract<39:32>(v6889)
  t381 = extract<31:24>(v6889)
  t382 = extract<23:16>(v6889)
  t383 = extract<15:8>(v6889)
  t384 = ((((v7023 == 0) ? 0x1 : 0x0) | 0x1) & 0xb9)
  t385 = zext<?>(v7128)
  t386 = extract<63:56>(v7152)
  t387 = extract<55:48>(v7152)
  t388 = extract<47:40>(v7152)
  t389 = extract<39:32>(v7152)
  t390 = extract<31:24>(v7152)
  t391 = extract<23:16>(v7152)
  t392 = extract<15:8>(v7152)
  t393 = extract<63:56>(v7282)
  t394 = extract<55:48>(v7282)
  t395 = extract<47:40>(v7282)
  t396 = extract<39:32>(v7282)
  t397 = extract<31:24>(v7282)
  t398 = extract<23:16>(v7282)
  t399 = extract<15:8>(v7282)
  t400 = extract<63:56>(v7643)
  t401 = extract<55:48>(v7643)
  t402 = extract<47:40>(v7643)
  t403 = extract<39:32>(v7643)
  t404 = extract<31:24>(v7643)
  t405 = extract<23:16>(v7643)
  t406 = extract<15:8>(v7643)
  t407 = extract<63:56>(v7673)
  t408 = extract<55:48>(v7673)
  t409 = extract<47:40>(v7673)
  t410 = extract<39:32>(v7673)
  t411 = extract<31:24>(v7673)
  t412 = extract<23:16>(v7673)
  t413 = extract<15:8>(v7673)
  t414 = extract<7:0>(v7814)
  t415 = (0x2 * extract<7:0>(v7814))
  t416 = (0x3 * extract<7:0>(v7814))
  t417 = (0x4 * extract<7:0>(v7814))
  t418 = (0x5 * extract<7:0>(v7814))
  t419 = (0x6 * extract<7:0>(v7814))
  t420 = (0x7 * extract<7:0>(v7814))
  t421 = (0x8 * extract<7:0>(v7814))
  t422 = (0x9 * extract<7:0>(v7814))
  t423 = (0xa * extract<7:0>(v7814))
  t424 = (0xb * extract<7:0>(v7814))
  t425 = (0xc * extract<7:0>(v7814))
  t426 = (0xd * extract<7:0>(v7814))
  t427 = (0xe * extract<7:0>(v7814))
  t428 = (0xf * extract<7:0>(v7814))
  t429 = (0x10 * extract<7:0>(v7814))
  t430 = (0x11 * extract<7:0>(v7814))
  t431 = (0x12 * extract<7:0>(v7814))
  t432 = (0x13 * extract<7:0>(v7814))
  t433 = (0x14 * extract<7:0>(v7814))
  t434 = (0x15 * extract<7:0>(v7814))
  t435 = (0x16 * extract<7:0>(v7814))
  t436 = (0x17 * extract<7:0>(v7814))
  t437 = (0x18 * extract<7:0>(v7814))
  t438 = (0x19 * extract<7:0>(v7814))
  t439 = (0x1a * extract<7:0>(v7814))
  t440 = (0x1b * extract<7:0>(v7814))
  t441 = (0x1c * extract<7:0>(v7814))
  t442 = (0x1d * extract<7:0>(v7814))
  t443 = (0x1e * extract<7:0>(v7814))
  t444 = (0x1f * extract<7:0>(v7814))
  t445 = (0x20 * extract<7:0>(v7814))
  t446 = (0x21 * extract<7:0>(v7814))
  t447 = (0x22 * extract<7:0>(v7814))
  t448 = (0x23 * extract<7:0>(v7814))
  t449 = (0x24 * extract<7:0>(v7814))
  t450 = (0x25 * extract<7:0>(v7814))
  t451 = (0x26 * extract<7:0>(v7814))
  t452 = (0x27 * extract<7:0>(v7814))
  t453 = (0x28 * extract<7:0>(v7814))
  t454 = (0x29 * extract<7:0>(v7814))
  t455 = (0x2a * extract<7:0>(v7814))
  t456 = (0x2b * extract<7:0>(v7814))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cb4dd1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414694d4: mov rbp, rsp
    rbp = v2783;

    // 0x1414694e3: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1414694ef: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14146950d: mov rsi, rax
    rsi = v2820;

    // 0x141469510: mov rcx, rdi
    rcx = v2807;

    // 0x14146951b: and rax, r8
    rax = t1;

    // 0x14146951e: mov rdx, rdi
    rdx = v2807;

    // 0x141469527: shr rsi, 0x26
    rsi = t2;

    // 0x14146952f: add rcx, rsi
    rcx = v2878;

    // 0x141469532: mov rsi, rcx
    rsi = v2882;

    // 0x14146953d: add rcx, rax
    rcx = v2866;

    // 0x141469559: mov r9, r11
    r9 = v2805;

    // 0x141469560: mov rax, r11
    rax = v2805;

    // 0x141469567: mov r8, rcx
    r8 = v2906;

    // 0x141469571: mov rbx, rcx
    rbx = v2906;

    // 0x1414695aa: mov rdi, rcx
    rdi = v2906;

    // 0x1414695bd: mov r10, r11
    r10 = v2805;

    // 0x1414695f5: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x141469623: mov r11, qword ptr [rbp - 0x28]
    r11 = v3086;

    // 0x14146962a: or r11, rax
    r11 = v3312;

    // 0x141469643: mov rbx, rcx
    rbx = v3354;

    // 0x141469658: mov r14, rcx
    r14 = v3375;

    // 0x14146966d: mov r9, rcx
    r9 = v3396;

    // 0x14146968e: mov r10, rcx
    r10 = v3422;

    // 0x14146969e: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1414696ad: mov rcx, rax
    rcx = v3443;

    // 0x1414696b3: mov rdx, rcx
    rdx = v3447;

    // 0x1414696c6: mov rdx, r9
    rdx = v3398;

    // 0x1414696c9: or rdx, rbx
    rdx = v3475;

    // 0x1414696cc: imul rdi, rdx
    rdi = v3467;

    // 0x1414696f7: mov rcx, rax
    rcx = v3443;

    // 0x1414696fd: imul rcx, rdx
    rcx = v3544;

    // 0x141469705: imul rdi, rdx
    rdi = v3534;

    // 0x141469709: xor r10, qword ptr [r12 + 0xf8]
    r10 = t3;

    // 0x141469750: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14146976f: add r9, rdx
    r9 = v3607;

    // 0x1414697a7: sub rax, rdx
    rax = v3749;

    // 0x1414697ba: add r9, rdx
    r9 = v3775;

    // 0x1414697bd: mov r8, rbx
    r8 = v3356;

    // 0x1414697c8: add r9, rdi
    r9 = v3783;

    // 0x1414697fc: mov r11, qword ptr [rbp - 0x60]
    r11 = v2807;

    // 0x141469800: mov rcx, r11
    rcx = v3863;

    // 0x141469811: mov rax, rcx
    rax = v3867;

    // 0x141469817: mov rdi, rax
    rdi = v3878;

    // 0x141469841: add rax, rdi
    rax = v3883;

    // 0x141469850: add rcx, rax
    rcx = v3938;

    // 0x141469860: add r14, r14
    r14 = v3950;

    // 0x141469863: mov rdi, rcx
    rdi = v3940;

    // 0x141469866: sub rcx, r14
    rcx = v3940;

    // 0x141469869: mov r14, rax
    r14 = v3922;

    // 0x141469876: mov r14, rax
    r14 = v3922;

    // 0x1414698b8: add r10, rbx
    r10 = v4102;

    // 0x1414698bb: mov rax, rdx
    rax = v4084;

    // 0x1414698df: add r14, rcx
    r14 = v4140;

    // 0x1414698ec: mov rdx, r11
    rdx = v3863;

    // 0x1414698ef: mov rdi, r11
    rdi = v3863;

    // 0x1414698f2: xor rdi, rsi
    rdi = v4160;

    // 0x1414698f9: mov rcx, rdi
    rcx = v4173;

    // 0x141469900: mov rax, rdi
    rax = v4173;

    // 0x141469914: xor r11, r10
    r11 = v4202;

    // 0x14146991b: mov rcx, r11
    rcx = v4211;

    // 0x141469922: mov rbx, r11
    rbx = v4211;

    // 0x141469944: mov r11, rdx
    r11 = v4162;

    // 0x141469947: mov r10, rdx
    r10 = v4162;

    // 0x14146994a: xor r10, rdi
    r10 = v4262;

    // 0x141469951: mov rcx, r10
    rcx = v4275;

    // 0x141469958: mov rdx, r10
    rdx = v4275;

    // 0x141469976: mov r10, r11
    r10 = v4264;

    // 0x141469979: mov rsi, r11
    rsi = v4264;

    // 0x14146997c: xor r10, rdi
    r10 = v4322;

    // 0x141469983: mov rcx, r10
    rcx = v4335;

    // 0x14146998a: mov r11, r10
    r11 = v4335;

    // 0x1414699b8: mov rdi, rbx
    rdi = v4258;

    // 0x1414699e6: mov rdi, rsi
    rdi = v4326;

    // 0x1414699e9: xor rdi, rdx
    rdi = v4446;

    // 0x1414699f0: mov rcx, rdi
    rcx = v4457;

    // 0x1414699f7: mov r11, rdi
    r11 = v4457;

    // 0x141469a18: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141469a20: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141469a2c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141469a35: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141469a41: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141469a50: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141469a5f: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141469a6b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141469a73: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141469a82: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141469a91: mov rax, qword ptr [rbp - 0x28]
    rax = v3319;

    // 0x141469a95: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3552;

    // 0x141469ad9: mov rsi, rax
    rsi = v4684;

    // 0x141469aed: mov r10, rcx
    r10 = v4605;

    // 0x141469af0: mov r8, rcx
    r8 = v4605;

    // 0x141469af3: xor r8, rdx
    r8 = t4;

    // 0x141469af6: imul r8, rdx
    r8 = t5;

    // 0x141469afa: mov rcx, r8
    rcx = v4717;

    // 0x141469afd: shr rcx, 0x3c
    rcx = t6;

    // 0x141469b01: mov rax, r8
    rax = v4717;

    // 0x141469b04: shr rax, 0x20
    rax = t7;

    // 0x141469b08: shr rax, cl
    rax = t8;

    // 0x141469b15: mov r15, r10
    r15 = v4706;

    // 0x141469b18: mov r13, r10
    r13 = v4706;

    // 0x141469b1b: xor r15, r11
    r15 = t9;

    // 0x141469b1e: imul r15, r11
    r15 = t10;

    // 0x141469b22: mov rcx, r15
    rcx = v4759;

    // 0x141469b25: shr rcx, 0x3c
    rcx = t11;

    // 0x141469b29: mov r10, r15
    r10 = v4759;

    // 0x141469b2c: shr r10, 0x20
    r10 = t12;

    // 0x141469b30: shr r10, cl
    r10 = t13;

    // 0x141469b33: xor rax, r8
    rax = t14;

    // 0x141469b36: imul rax, rdx
    rax = t15;

    // 0x141469b3a: xor r10, r15
    r10 = t16;

    // 0x141469b3d: imul r10, r11
    r10 = t17;

    // 0x141469b41: xor rax, r10
    rax = t18;

    // 0x141469b4e: xor rcx, rax
    rcx = t19;

    // 0x141469b51: mov r15, rcx
    r15 = v4819;

    // 0x141469b65: mov rdx, r13
    rdx = v4750;

    // 0x141469b68: xor rdx, rax
    rdx = t20;

    // 0x141469b6b: imul rdx, rax
    rdx = t21;

    // 0x141469b6f: mov rcx, rdx
    rcx = v4850;

    // 0x141469b72: shr rcx, 0x3c
    rcx = t22;

    // 0x141469b76: mov r8, rdx
    r8 = v4850;

    // 0x141469b79: shr r8, 0x20
    r8 = t23;

    // 0x141469b7d: shr r8, cl
    r8 = t24;

    // 0x141469b80: xor r8, rdx
    r8 = t25;

    // 0x141469b83: imul r8, rax
    r8 = t26;

    // 0x141469b87: xor r8, r10
    r8 = t27;

    // 0x141469b94: xor rcx, r8
    rcx = t28;

    // 0x141469ba2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3249;

    // 0x141469bb2: mov rdi, rsi
    rdi = v4921;

    // 0x141469bb5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3645;

    // 0x141469bcc: sub r11, rbx
    r11 = v4960;

    // 0x141469bd3: mov rax, r15
    rax = v4826;

    // 0x141469bd6: or rax, rcx
    rax = t29;

    // 0x141469bd9: sete al
    rax = t30;

    // 0x141469be6: mov r8, r13
    r8 = v4750;

    // 0x141469bf0: xor r8, rdx
    r8 = t31;

    // 0x141469bf3: imul r8, rdx
    r8 = t32;

    // 0x141469bf7: mov rcx, r8
    rcx = v5007;

    // 0x141469bfa: shr rcx, 0x3c
    rcx = t33;

    // 0x141469bfe: mov r15, r8
    r15 = v5007;

    // 0x141469c01: shr r15, 0x20
    r15 = t34;

    // 0x141469c05: shr r15, cl
    r15 = t35;

    // 0x141469c16: xor r15, r8
    r15 = t36;

    // 0x141469c19: imul r15, rdx
    r15 = t37;

    // 0x141469c1d: mov rcx, rsi
    rcx = v4940;

    // 0x141469c22: xor r15, r10
    r15 = t38;

    // 0x141469c2f: xor rax, r15
    rax = t39;

    // 0x141469c3e: sete dl
    rdx = t40;

    // 0x141469c46: mov rsi, rdx
    rsi = v5102;

    // 0x141469c57: mov rdx, r13
    rdx = v4750;

    // 0x141469c5a: xor rdx, rax
    rdx = t41;

    // 0x141469c5d: imul rdx, rax
    rdx = t42;

    // 0x141469c61: mov rcx, rdx
    rcx = v5133;

    // 0x141469c64: shr rcx, 0x3c
    rcx = t43;

    // 0x141469c68: mov r8, rdx
    r8 = v5133;

    // 0x141469c6b: shr r8, 0x20
    r8 = t44;

    // 0x141469c6f: shr r8, cl
    r8 = t45;

    // 0x141469c72: xor r8, rdx
    r8 = t46;

    // 0x141469c75: imul r8, rax
    r8 = t47;

    // 0x141469c79: xor r8, r10
    r8 = t48;

    // 0x141469c7c: add r11, rbx
    r11 = v4917;

    // 0x141469c7f: sub r8, r11
    r8 = v5173;

    // 0x141469c8c: add r14, r8
    r14 = t49;

    // 0x141469c93: add r14, r11
    r14 = v5180;

    // 0x141469ca0: mov rsi, r12
    rsi = v4663;

    // 0x141469ca3: mov rdx, r12
    rdx = v4663;

    // 0x141469ca6: xor rdx, rax
    rdx = v5218;

    // 0x141469cad: mov rcx, rdx
    rcx = v5231;

    // 0x141469cb4: mov r10, rdx
    r10 = v5231;

    // 0x141469cc8: mov r9, r12
    r9 = v4663;

    // 0x141469ccb: xor r9, r8
    r9 = v5260;

    // 0x141469cd2: mov rcx, r9
    rcx = v5271;

    // 0x141469cd9: mov r11, r9
    r11 = v5271;

    // 0x141469d0b: mov r8, r12
    r8 = v4663;

    // 0x141469d0e: xor r8, rdx
    r8 = v5338;

    // 0x141469d15: mov rcx, r8
    rcx = v5349;

    // 0x141469d1c: mov r9, r8
    r9 = v5349;

    // 0x141469d3d: mov r13, rdi
    r13 = v4938;

    // 0x141469d43: mov r11, qword ptr [rbp - 0x18]
    r11 = v3377;

    // 0x141469d54: sub r12, r14
    r12 = v5418;

    // 0x141469d72: mov r8, rsi
    r8 = v5220;

    // 0x141469d7c: xor r8, rdx
    r8 = v5454;

    // 0x141469d83: mov rcx, r8
    rcx = v5476;

    // 0x141469d8a: mov r9, r8
    r9 = v5476;

    // 0x141469db3: mov r11, rdx
    r11 = v5547;

    // 0x141469dc0: mov r8, rsi
    r8 = v5220;

    // 0x141469dc3: xor r8, rdx
    r8 = v5551;

    // 0x141469dca: mov rcx, r8
    rcx = v5562;

    // 0x141469dd1: mov r9, r8
    r9 = v5562;

    // 0x141469df6: mov rax, r9
    rax = v5622;

    // 0x141469df9: sub rax, r14
    rax = v5640;

    // 0x141469dfc: sub rax, r12
    rax = v5642;

    // 0x141469e09: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4566;

    // 0x141469e10: mov r8, r15
    r8 = v5660;

    // 0x141469e13: xor r8, rdx
    r8 = t50;

    // 0x141469e16: imul r8, rdx
    r8 = t51;

    // 0x141469e1a: mov rcx, r8
    rcx = v5671;

    // 0x141469e1d: shr rcx, 0x3c
    rcx = t52;

    // 0x141469e21: mov r10, r8
    r10 = v5671;

    // 0x141469e24: shr r10, 0x20
    r10 = t53;

    // 0x141469e28: shr r10, cl
    r10 = t54;

    // 0x141469e38: xor r10, r8
    r10 = t55;

    // 0x141469e3b: imul r10, rdx
    r10 = t56;

    // 0x141469e49: mov r8, r15
    r8 = v5660;

    // 0x141469e4c: xor r8, rdx
    r8 = t57;

    // 0x141469e4f: imul r8, rdx
    r8 = t58;

    // 0x141469e53: mov rcx, r8
    rcx = v5732;

    // 0x141469e56: shr rcx, 0x3c
    rcx = t59;

    // 0x141469e5a: mov rax, r8
    rax = v5732;

    // 0x141469e5d: shr rax, 0x20
    rax = t60;

    // 0x141469e61: shr rax, cl
    rax = t61;

    // 0x141469e64: xor rax, r8
    rax = t62;

    // 0x141469e67: imul rax, rdx
    rax = t63;

    // 0x141469e6b: xor rax, r10
    rax = t64;

    // 0x141469e78: mov r8, r15
    r8 = v5660;

    // 0x141469e7b: xor r8, rdx
    r8 = t65;

    // 0x141469e7e: imul r8, rdx
    r8 = t66;

    // 0x141469e82: mov rcx, r8
    rcx = v5790;

    // 0x141469e85: shr rcx, 0x3c
    rcx = t67;

    // 0x141469e89: mov r9, r8
    r9 = v5790;

    // 0x141469e8c: shr r9, 0x20
    r9 = t68;

    // 0x141469e90: shr r9, cl
    r9 = t69;

    // 0x141469e9d: xor rcx, rax
    rcx = t70;

    // 0x141469ea0: xor r9, r8
    r9 = t71;

    // 0x141469ea3: imul r9, rdx
    r9 = t72;

    // 0x141469ea7: xor r9, r10
    r9 = t73;

    // 0x141469eb4: xor rdx, r9
    rdx = t74;

    // 0x141469eb7: or rdx, rcx
    rdx = t75;

    // 0x141469ec4: mov r8, r15
    r8 = v5660;

    // 0x141469ec7: xor r8, rax
    r8 = t76;

    // 0x141469eca: imul r8, rax
    r8 = t77;

    // 0x141469ece: mov rcx, r8
    rcx = v5873;

    // 0x141469ed1: shr rcx, 0x3c
    rcx = t78;

    // 0x141469ed5: mov r9, r8
    r9 = v5873;

    // 0x141469ed8: shr r9, 0x20
    r9 = t79;

    // 0x141469edc: shr r9, cl
    r9 = t80;

    // 0x141469edf: xor r9, r8
    r9 = t81;

    // 0x141469ee2: imul r9, rax
    r9 = t82;

    // 0x141469ee6: xor r9, r10
    r9 = t83;

    // 0x141469ef3: xor rcx, r9
    rcx = t84;

    // 0x141469efa: mov r11, qword ptr [rbp - 0x30]
    r11 = v3356;

    // 0x141469f08: add rsi, r14
    rsi = v5210;

    // 0x141469f15: sub r9, rsi
    r9 = v5954;

    // 0x141469f26: or rcx, rdx
    rcx = t85;

    // 0x141469f29: sete dil
    rdi = t86;

    // 0x141469f37: mov rax, r15
    rax = v5660;

    // 0x141469f3a: xor rax, rdx
    rax = t87;

    // 0x141469f3d: imul rax, rdx
    rax = t88;

    // 0x141469f41: mov rcx, rax
    rcx = v6008;

    // 0x141469f44: shr rcx, 0x3c
    rcx = t89;

    // 0x141469f48: mov r8, rax
    r8 = v6008;

    // 0x141469f4b: shr r8, 0x20
    r8 = t90;

    // 0x141469f4f: shr r8, cl
    r8 = t91;

    // 0x141469f55: xor r8, rax
    r8 = t92;

    // 0x141469f58: imul r8, rdx
    r8 = t93;

    // 0x141469f5c: xor r8, r10
    r8 = t94;

    // 0x141469f63: sub r8, r14
    r8 = v6055;

    // 0x141469f66: sub r8, r12
    r8 = v6073;

    // 0x141469f69: sub r8, rbx
    r8 = v6081;

    // 0x141469f6c: sub r8, r9
    r8 = v6089;

    // 0x141469f79: add rdx, r8
    rdx = t95;

    // 0x141469f7c: add rsi, qword ptr [rbp - 0x70]
    rsi = v4514;

    // 0x141469f80: add rsi, r9
    rsi = v6115;

    // 0x141469f94: add rsi, rdx
    rsi = v6137;

    // 0x141469f9e: mov rax, qword ptr [rbp - 0x10]
    rax = v5102;

    // 0x141469fa2: or rax, qword ptr [rbp - 0xa8]
    rax = v4942;

    // 0x141469fad: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3571;

    // 0x141469fb1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4527;

    // 0x141469fb8: sub rsi, rdx
    rsi = t96;

    // 0x141469fc7: mov r10, qword ptr [rbp - 0x88]
    r10 = v5220;

    // 0x141469fce: mov r14, r10
    r14 = v6215;

    // 0x141469fd7: mov rcx, rdx
    rcx = v6184;

    // 0x141469fda: add rcx, rax
    rcx = v6228;

    // 0x141469fdd: sub r14, rcx
    r14 = t97;

    // 0x141469fe5: add rax, r14
    rax = v6246;

    // 0x141469fe8: sub rsi, rax
    rsi = v6188;

    // 0x141469feb: mov rax, qword ptr [rbp - 0x68]
    rax = v4592;

    // 0x141469fef: sub rax, rcx
    rax = t98;

    // 0x141469ff2: sub rax, r14
    rax = v6268;

    // 0x141469ff5: add r14, rcx
    r14 = v6230;

    // 0x141469ff8: mov rcx, rsi
    rcx = v6258;

    // 0x141469ffb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5593;

    // 0x14146a003: sub rax, rcx
    rax = v6276;

    // 0x14146a006: sub rsi, rcx
    rsi = v6258;

    // 0x14146a009: add r14, rcx
    r14 = v6284;

    // 0x14146a00c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5964;

    // 0x14146a014: sub rsi, rax
    rsi = v6308;

    // 0x14146a017: add r14, rax
    r14 = v6316;

    // 0x14146a022: add r14, rsi
    r14 = v6338;

    // 0x14146a032: or r9, qword ptr [rbp - 0x40]
    r9 = v3396;

    // 0x14146a036: mov rax, qword ptr [rbp - 0x48]
    rax = v4540;

    // 0x14146a03a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4750;

    // 0x14146a041: sub rax, rcx
    rax = t99;

    // 0x14146a044: or rdi, r8
    rdi = v6324;

    // 0x14146a04b: mov r13, rdi
    r13 = v6408;

    // 0x14146a04e: or r13, r9
    r13 = v6389;

    // 0x14146a051: or r13, rdx
    r13 = v6428;

    // 0x14146a054: imul rax, r13
    rax = v6400;

    // 0x14146a058: add rax, rcx
    rax = t100;

    // 0x14146a05f: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x14146a063: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4637;

    // 0x14146a06a: sub rax, rcx
    rax = v6465;

    // 0x14146a06d: imul rax, r13
    rax = v6469;

    // 0x14146a071: add rax, rcx
    rax = v6477;

    // 0x14146a078: mov rsi, r10
    rsi = v6215;

    // 0x14146a07d: or eax, r15d
    rax = t101;

    // 0x14146a080: add r10d, r15d
    r10 = t102;

    // 0x14146a083: mov r12, r15
    r12 = v5660;

    // 0x14146a086: mov edi, r10d
    rdi = t102;

    // 0x14146a095: and edi, ecx
    rdi = t103;

    // 0x14146a09a: mov r11, rsi
    r11 = v6500;

    // 0x14146a0ad: mov rcx, r12
    rcx = v6521;

    // 0x14146a0b0: shr rcx, 0x1d
    rcx = t104;

    // 0x14146a0b4: lea ebx, [r11 + rcx]
    rbx = t105;

    // 0x14146a0b8: or r11d, ecx
    r11 = t106;

    // 0x14146a0bf: seta dl
    rdx = t107;

    // 0x14146a0c7: seta al
    rax = t108;

    // 0x14146a0ca: add ebx, edx
    rbx = t109;

    // 0x14146a0cc: mov edi, ebx
    rdi = t109;

    // 0x14146a0ce: and edi, r8d
    rdi = t110;

    // 0x14146a0d1: sub ebx, r11d
    rbx = t111;

    // 0x14146a0d4: sub ebx, eax
    rbx = t112;

    // 0x14146a0d6: and r8d, ebx
    r8 = t113;

    // 0x14146a0d9: shl rbx, 0x1d
    rbx = t114;

    // 0x14146a0dd: or r10, rbx
    r10 = v6678;

    // 0x14146a0e4: shr r12, 0x3a
    r12 = t115;

    // 0x14146a0ea: or bl, r12b
    rbx = t116;

    // 0x14146a0f0: seta r15b
    r15 = t117;

    // 0x14146a0f4: add ecx, edx
    rcx = t118;

    // 0x14146a0fc: sete cl
    rcx = t119;

    // 0x14146a0ff: and dl, cl
    rdx = t120;

    // 0x14146a101: or dl, r15b
    rdx = t121;

    // 0x14146a107: seta cl
    rcx = t122;

    // 0x14146a10a: add r11d, eax
    r11 = t123;

    // 0x14146a10d: neg r11d
    r11 = t124;

    // 0x14146a117: sete dil
    rdi = t125;

    // 0x14146a11b: add sil, r12b
    rsi = t116;

    // 0x14146a11e: add sil, dl
    rsi = t126;

    // 0x14146a121: and al, dil
    rax = t127;

    // 0x14146a124: or al, cl
    rax = t128;

    // 0x14146a126: add al, bl
    rax = t129;

    // 0x14146a128: sub sil, al
    rsi = t130;

    // 0x14146a135: and r10, rax
    r10 = t131;

    // 0x14146a138: movzx eax, sil
    rax = t132;

    // 0x14146a13c: shl rax, 0x3a
    rax = t133;

    // 0x14146a140: or r10, rax
    r10 = t134;

    // 0x14146a143: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4579;

    // 0x14146a14a: sub r8, r10
    r8 = t135;

    // 0x14146a14d: imul r8, r13
    r8 = v6869;

    // 0x14146a151: add r8, r10
    r8 = t136;

    // 0x14146a154: mov r11, r8
    r11 = v6881;

    // 0x14146a157: mov r8, qword ptr [rbp - 0x58]
    r8 = v5593;

    // 0x14146a15b: or r9, r8
    r9 = v6389;

    // 0x14146a15e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2807;

    // 0x14146a162: mov rax, qword ptr [rbp - 0x28]
    rax = v3319;

    // 0x14146a169: imul r9, rcx
    r9 = v6904;

    // 0x14146a16d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4084;

    // 0x14146a180: mov r12, qword ptr [rbp - 0x18]
    r12 = v5964;

    // 0x14146a188: add rax, rdx
    rax = v6952;

    // 0x14146a18b: sub rcx, rdx
    rcx = v6942;

    // 0x14146a18e: mov r13, qword ptr [rbp - 0x80]
    r13 = v6037;

    // 0x14146a196: add rcx, rax
    rcx = v6956;

    // 0x14146a199: mov rax, qword ptr [rbp - 0xd0]
    rax = v5078;

    // 0x14146a1a0: or rax, qword ptr [rbp - 0xd8]
    rax = t137;

    // 0x14146a1a7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4592;

    // 0x14146a1ab: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4620;

    // 0x14146a1b2: sub rsi, rdi
    rsi = t138;

    // 0x14146a1b8: mov r9, qword ptr [rbp - 0x38]
    r9 = v6369;

    // 0x14146a1bf: or rax, qword ptr [rbp - 0xe0]
    rax = t139;

    // 0x14146a1c6: mov r10, qword ptr [rbp - 0x100]
    r10 = v2673;

    // 0x14146a1cd: mov r15, qword ptr [rbp - 0x90]
    r15 = v6145;

    // 0x14146a1db: mov rax, qword ptr [rbp - 0x48]
    rax = v6446;

    // 0x14146a1e3: mov rax, qword ptr [rbp - 0x50]
    rax = v6481;

    // 0x14146a1f9: setne al
    rax = t140;

    // 0x14146a1fc: or al, dl
    rax = t141;

    // 0x14146a1fe: and al, r9b
    rax = t142;

    // 0x14146a201: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6408;

    // 0x14146a205: mov rcx, rbx
    rcx = v7115;

    // 0x14146a208: mov r11, qword ptr [rbp - 0x20]
    r11 = v5428;

    // 0x14146a20c: or rcx, r11
    rcx = v7119;

    // 0x14146a20f: movzx eax, al
    rax = t143;

    // 0x14146a212: or rcx, rax
    rcx = v7130;

    // 0x14146a215: or rcx, r8
    rcx = v7132;

    // 0x14146a218: mov r14, r8
    r14 = v6891;

    // 0x14146a21b: imul rcx, rsi
    rcx = t144;

    // 0x14146a21f: add rcx, rdi
    rcx = t145;

    // 0x14146a229: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4553;

    // 0x14146a230: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4607;

    // 0x14146a237: sub rdi, rsi
    rdi = t146;

    // 0x14146a244: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4684;

    // 0x14146a259: add rax, rdx
    rax = v7191;

    // 0x14146a25c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6166;

    // 0x14146a268: mov r8, qword ptr [rbp - 0x118]
    r8 = v4667;

    // 0x14146a26f: sub r8, rsi
    r8 = t147;

    // 0x14146a272: add rsi, rcx
    rsi = v7171;

    // 0x14146a275: sub r8, rcx
    r8 = v7213;

    // 0x14146a278: sub rdi, rcx
    rdi = v7175;

    // 0x14146a27b: mov rcx, rdi
    rcx = v7237;

    // 0x14146a282: add rsi, r8
    rsi = v7221;

    // 0x14146a285: sub rcx, r8
    rcx = v7245;

    // 0x14146a288: mov rdi, r14
    rdi = v7146;

    // 0x14146a28b: mov r8, rbx
    r8 = v7115;

    // 0x14146a28e: or r8, r14
    r8 = v7146;

    // 0x14146a295: add rcx, rsi
    rcx = v7251;

    // 0x14146a29f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4402;

    // 0x14146a2a6: mov r14, qword ptr [rbp - 0x30]
    r14 = v6055;

    // 0x14146a2aa: sub r14, rcx
    r14 = t148;

    // 0x14146a2ad: mov r8, qword ptr [rbp - 0x70]
    r8 = v4514;

    // 0x14146a2c5: mov rbx, rdi
    rbx = v7267;

    // 0x14146a2c8: sub r14, rsi
    r14 = v7305;

    // 0x14146a2d5: add rdi, r14
    rdi = t149;

    // 0x14146a2d8: add rsi, rcx
    rsi = v7315;

    // 0x14146a2ec: add rcx, rdi
    rcx = v7367;

    // 0x14146a31f: sub rdx, rax
    rdx = v7187;

    // 0x14146a32c: add rsi, rdx
    rsi = v7441;

    // 0x14146a333: sub rdx, rsi
    rdx = v7433;

    // 0x14146a340: add rdi, rdx
    rdi = v7463;

    // 0x14146a34e: sub rdx, rdi
    rdx = v7455;

    // 0x14146a35b: add r8, rdx
    r8 = v7493;

    // 0x14146a362: sub rdx, r8
    rdx = v7485;

    // 0x14146a36f: add r9, rdx
    r9 = v7515;

    // 0x14146a376: add rcx, qword ptr [rbp - 0x78]
    rcx = v3441;

    // 0x14146a37a: add rcx, rax
    rcx = v7529;

    // 0x14146a37d: add rcx, rsi
    rcx = v7537;

    // 0x14146a380: add rcx, rdi
    rcx = v7545;

    // 0x14146a383: add rcx, r8
    rcx = v7553;

    // 0x14146a386: add rcx, r9
    rcx = v7561;

    // 0x14146a399: mov r12, r10
    r12 = v7025;

    // 0x14146a3a3: pop rbp
    rbp = v2057;

    // 0x1403ff937: mov rsp, r12
    rsp = v7595;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6361;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7051;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7064;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6889;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6978;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7152;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7282;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7623;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7623;

    // 0x140016112: imul r9, r8
    r9 = t150;

    // 0x140016116: mov r10, r9
    r10 = v7739;

    // 0x140016119: shr r10, 0x20
    r10 = t151;

    // 0x14001611d: mov rcx, r9
    rcx = v7739;

    // 0x140016120: shr rcx, 0x3c
    rcx = t152;

    // 0x140016124: shr r10, cl
    r10 = t153;

    // 0x140016127: xor r10, r9
    r10 = t154;

    // 0x14001612a: imul r10, r8
    r10 = t155;

    // 0x14001612e: xor r10, rax
    r10 = t156;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t157;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t158;

    // 0x140016155: xor rcx, rax
    rcx = t159;

    // 0x140016158: xor rcx, rdx
    rcx = t160;

    // 0x140016165: imul rax, r10
    rax = t161;

    // 0x140016170: sub rdx, rax
    rdx = t162;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404134f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cb4de2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cb4df0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141cb4e05: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1414694d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414694eb: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x141469581: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141469589: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414695a3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3086;

    // 0x1414695b9: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1414695cb: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414695d4: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414695e2: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414695ee: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146962d: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v3319;

    // 0x14146963d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x71842559ecac5b54;

    // 0x141469652: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc3c06eb49a4cf43c;

    // 0x141469667: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc3c06eb49a4cf43b;

    // 0x141469670: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3396;

    // 0x1414696d3: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3441;

    // 0x141469701: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3552;

    // 0x141469711: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t247;
    *(uint8_t*)0x7fff001fedfe = t248;
    *(uint8_t*)0x7fff001fedfd = t249;
    *(uint8_t*)0x7fff001fedfc = t250;
    *(uint8_t*)0x7fff001fedfb = t251;
    *(uint8_t*)0x7fff001fedfa = t252;
    *(uint8_t*)0x7fff001fedf9 = t253;
    *(uint64_t*)0x7fff001fedf8 = v3571;

    // 0x141469732: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xeb33f7d8b7a7de73;

    // 0x141469735: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141469745: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xeb33f7d8b7a7de74;

    // 0x14146974c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3645;

    // 0x14146978f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3377;

    // 0x1414697c0: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3356;

    // 0x1414697d5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x3b;
    *(uint8_t*)0x7fff001fed9e = 0xce;
    *(uint8_t*)0x7fff001fed9d = 0x31;
    *(uint8_t*)0x7fff001fed9c = 0xe6;
    *(uint8_t*)0x7fff001fed9b = 0xec;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0xf3;
    *(uint64_t*)0x7fff001fed98 = v3249;

    // 0x141469892: cmp rdi, r14
    *(bytes<0>*)<sym> = v4009;

    // 0x14146989b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414698ad: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xb4;
    *(uint8_t*)0x7fff001fed16 = 0x73;
    *(uint8_t*)0x7fff001fed15 = 0xee;
    *(uint8_t*)0x7fff001fed14 = 0x7a;
    *(uint8_t*)0x7fff001fed13 = 0xc7;
    *(uint8_t*)0x7fff001fed12 = 0xc8;
    *(uint8_t*)0x7fff001fed11 = 0xba;
    *(uint64_t*)0x7fff001fed10 = v4084;

    // 0x1414699be: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xc7;
    *(uint8_t*)0x7fff001fed0e = 0xb9;
    *(uint8_t*)0x7fff001fed0d = 0xa6;
    *(uint8_t*)0x7fff001fed0c = 0xfc;
    *(uint8_t*)0x7fff001fed0b = 0x7;
    *(uint8_t*)0x7fff001fed0a = 0x38;
    *(uint8_t*)0x7fff001fed09 = 0x98;
    *(uint64_t*)0x7fff001fed08 = v4402;

    // 0x141469a15: cmp r11, rax
    *(bytes<0>*)<sym> = 0x84ccb21ee0143d8d;

    // 0x141469a1c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x26;
    *(uint8_t*)0x7fff001fedc6 = 0x1d;
    *(uint8_t*)0x7fff001fedc5 = 0x3d;
    *(uint8_t*)0x7fff001fedc4 = 0x7b;
    *(uint8_t*)0x7fff001fedc3 = 0xc1;
    *(uint8_t*)0x7fff001fedc2 = 0xd4;
    *(uint8_t*)0x7fff001fedc1 = 0x31;
    *(uint64_t*)0x7fff001fedc0 = v4514;

    // 0x141469a25: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t254;
    *(uint8_t*)0x7fff001fed7e = t255;
    *(uint8_t*)0x7fff001fed7d = t256;
    *(uint8_t*)0x7fff001fed7c = t257;
    *(uint8_t*)0x7fff001fed7b = t258;
    *(uint8_t*)0x7fff001fed7a = t259;
    *(uint8_t*)0x7fff001fed79 = t260;
    *(uint64_t*)0x7fff001fed78 = v4527;

    // 0x141469a31: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t261;
    *(uint8_t*)0x7fff001fedee = t262;
    *(uint8_t*)0x7fff001feded = t263;
    *(uint8_t*)0x7fff001fedec = t264;
    *(uint8_t*)0x7fff001fedeb = t265;
    *(uint8_t*)0x7fff001fedea = t266;
    *(uint8_t*)0x7fff001fede9 = t267;
    *(uint64_t*)0x7fff001fede8 = v4540;

    // 0x141469a3a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t268;
    *(uint8_t*)0x7fff001fed26 = t269;
    *(uint8_t*)0x7fff001fed25 = t270;
    *(uint8_t*)0x7fff001fed24 = t271;
    *(uint8_t*)0x7fff001fed23 = t272;
    *(uint8_t*)0x7fff001fed22 = t273;
    *(uint8_t*)0x7fff001fed21 = t274;
    *(uint64_t*)0x7fff001fed20 = v4553;

    // 0x141469a49: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t275;
    *(uint8_t*)0x7fff001fed96 = t276;
    *(uint8_t*)0x7fff001fed95 = t277;
    *(uint8_t*)0x7fff001fed94 = t278;
    *(uint8_t*)0x7fff001fed93 = t279;
    *(uint8_t*)0x7fff001fed92 = t280;
    *(uint8_t*)0x7fff001fed91 = t281;
    *(uint64_t*)0x7fff001fed90 = v4566;

    // 0x141469a58: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t282;
    *(uint8_t*)0x7fff001fed4e = t283;
    *(uint8_t*)0x7fff001fed4d = t284;
    *(uint8_t*)0x7fff001fed4c = t285;
    *(uint8_t*)0x7fff001fed4b = t286;
    *(uint8_t*)0x7fff001fed4a = t287;
    *(uint8_t*)0x7fff001fed49 = t288;
    *(uint64_t*)0x7fff001fed48 = v4579;

    // 0x141469a67: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t289;
    *(uint8_t*)0x7fff001fedce = t290;
    *(uint8_t*)0x7fff001fedcd = t291;
    *(uint8_t*)0x7fff001fedcc = t292;
    *(uint8_t*)0x7fff001fedcb = t293;
    *(uint8_t*)0x7fff001fedca = t294;
    *(uint8_t*)0x7fff001fedc9 = t295;
    *(uint64_t*)0x7fff001fedc8 = v4592;

    // 0x141469a7b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t296;
    *(uint8_t*)0x7fff001fed2e = t297;
    *(uint8_t*)0x7fff001fed2d = t298;
    *(uint8_t*)0x7fff001fed2c = t299;
    *(uint8_t*)0x7fff001fed2b = t300;
    *(uint8_t*)0x7fff001fed2a = t301;
    *(uint8_t*)0x7fff001fed29 = t302;
    *(uint64_t*)0x7fff001fed28 = v4607;

    // 0x141469a8a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc8;
    *(uint8_t*)0x7fff001fed3e = 0x55;
    *(uint8_t*)0x7fff001fed3d = 0xf2;
    *(uint8_t*)0x7fff001fed3c = 0x12;
    *(uint8_t*)0x7fff001fed3b = 0x4a;
    *(uint8_t*)0x7fff001fed3a = 0x60;
    *(uint8_t*)0x7fff001fed39 = 0x3e;
    *(uint64_t*)0x7fff001fed38 = v4620;

    // 0x141469a9d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4637;

    // 0x141469aae: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141469ac7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4667;

    // 0x141469adc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4684;

    // 0x141469b54: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t303;
    *(uint8_t*)0x7fff001fed56 = t304;
    *(uint8_t*)0x7fff001fed55 = t305;
    *(uint8_t*)0x7fff001fed54 = t306;
    *(uint8_t*)0x7fff001fed53 = t307;
    *(uint8_t*)0x7fff001fed52 = t308;
    *(uint8_t*)0x7fff001fed51 = t309;
    *(uint64_t*)0x7fff001fed50 = v4819;

    // 0x141469b97: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t310;
    *(uint8_t*)0x7fff001fed5e = t311;
    *(uint8_t*)0x7fff001fed5d = t312;
    *(uint8_t*)0x7fff001fed5c = t313;
    *(uint8_t*)0x7fff001fed5b = t314;
    *(uint8_t*)0x7fff001fed5a = t315;
    *(uint8_t*)0x7fff001fed59 = t316;
    *(uint64_t*)0x7fff001fed58 = v4899;

    // 0x141469bad: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xb8;

    // 0x141469bbb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4942;

    // 0x141469be9: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t317;
    *(uint8_t*)0x7fff001fed86 = t318;
    *(uint8_t*)0x7fff001fed85 = t319;
    *(uint8_t*)0x7fff001fed84 = t320;
    *(uint8_t*)0x7fff001fed83 = t321;
    *(uint8_t*)0x7fff001fed82 = t322;
    *(uint8_t*)0x7fff001fed81 = t323;
    *(uint64_t*)0x7fff001fed80 = v4750;

    // 0x141469c12: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4152;

    // 0x141469c32: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t324;
    *(uint8_t*)0x7fff001fed66 = t325;
    *(uint8_t*)0x7fff001fed65 = t326;
    *(uint8_t*)0x7fff001fed64 = t327;
    *(uint8_t*)0x7fff001fed63 = t328;
    *(uint8_t*)0x7fff001fed62 = t329;
    *(uint8_t*)0x7fff001fed61 = t330;
    *(uint64_t*)0x7fff001fed60 = v5078;

    // 0x141469c49: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5102;

    // 0x141469d5a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5428;

    // 0x141469d75: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5220;

    // 0x141469dad: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2e1ed8f61ea2bcf6;

    // 0x141469de1: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5593;

    // 0x141469def: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x10;
    *(uint8_t*)0x7fff001fed76 = 0xa0;
    *(uint8_t*)0x7fff001fed75 = 0x99;
    *(uint8_t*)0x7fff001fed74 = 0x19;
    *(uint8_t*)0x7fff001fed73 = 0xf3;
    *(uint8_t*)0x7fff001fed72 = 0x9a;
    *(uint8_t*)0x7fff001fed71 = 0x6b;
    *(uint64_t*)0x7fff001fed70 = v5622;

    // 0x141469f1c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5964;

    // 0x141469f5f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t331;
    *(uint8_t*)0x7fff001fee06 = t332;
    *(uint8_t*)0x7fff001fee05 = t333;
    *(uint8_t*)0x7fff001fee04 = t334;
    *(uint8_t*)0x7fff001fee03 = t335;
    *(uint8_t*)0x7fff001fee02 = t336;
    *(uint8_t*)0x7fff001fee01 = t337;
    *(uint64_t*)0x7fff001fee00 = v6055;

    // 0x141469f97: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x46;
    *(uint8_t*)0x7fff001feda6 = 0x48;
    *(uint8_t*)0x7fff001feda5 = 0xf4;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0x6c;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0xba;
    *(uint64_t*)0x7fff001feda0 = v6145;

    // 0x141469fa9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6166;

    // 0x14146a01a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6037;

    // 0x14146a02a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6369;

    // 0x14146a047: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6408;

    // 0x14146a05b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t338;
    *(uint8_t*)0x7fff001fedee = t339;
    *(uint8_t*)0x7fff001feded = t340;
    *(uint8_t*)0x7fff001fedec = t341;
    *(uint8_t*)0x7fff001fedeb = t342;
    *(uint8_t*)0x7fff001fedea = t343;
    *(uint8_t*)0x7fff001fede9 = t344;
    *(uint64_t*)0x7fff001fede8 = v6446;

    // 0x14146a074: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v6481;

    // 0x14146a07d: or eax, r15d
    *(bytes<0>*)<sym> = t345;

    // 0x14146a080: add r10d, r15d
    *(bytes<0>*)<sym> = t345;

    // 0x14146a095: and edi, ecx
    *(bytes<0>*)<sym> = t346;

    // 0x14146a0b4: lea ebx, [r11 + rcx]
    *(bytes<0>*)<sym> = t347;

    // 0x14146a0b8: or r11d, ecx
    *(bytes<0>*)<sym> = t347;

    // 0x14146a0bd: cmp eax, edi
    *(bytes<0>*)<sym> = t348;

    // 0x14146a0c4: cmp r10d, edi
    *(bytes<0>*)<sym> = t348;

    // 0x14146a0ca: add ebx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x14146a0ce: and edi, r8d
    *(bytes<0>*)<sym> = t350;

    // 0x14146a0d1: sub ebx, r11d
    *(bytes<0>*)<sym> = t351;

    // 0x14146a0d4: sub ebx, eax
    *(bytes<0>*)<sym> = t352;

    // 0x14146a0d6: and r8d, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x14146a0ed: cmp r15d, edi
    *(bytes<0>*)<sym> = t354;

    // 0x14146a0f4: add ecx, edx
    *(bytes<0>*)<sym> = t355;

    // 0x14146a0f6: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t356;

    // 0x14146a104: cmp r8d, edi
    *(bytes<0>*)<sym> = t357;

    // 0x14146a10a: add r11d, eax
    *(bytes<0>*)<sym> = t358;

    // 0x14146a10d: neg r11d
    *(bytes<0>*)<sym> = t359;

    // 0x14146a110: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t360;

    // 0x14146a138: movzx eax, sil
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x14146a1d4: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = 0x46;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0xf4;
    *(uint8_t*)0x7fff001fee44 = 0x23;
    *(uint8_t*)0x7fff001fee43 = 0x6c;
    *(uint8_t*)0x7fff001fee42 = 0xa;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v7027;

    // 0x14146a1d7: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t363;
    *(uint8_t*)0x7fff001fee4e = t364;
    *(uint8_t*)0x7fff001fee4d = t365;
    *(uint8_t*)0x7fff001fee4c = t366;
    *(uint8_t*)0x7fff001fee4b = t367;
    *(uint8_t*)0x7fff001fee4a = t368;
    *(uint8_t*)0x7fff001fee49 = t369;
    *(uint64_t*)0x7fff001fee48 = v6361;

    // 0x14146a1df: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t370;
    *(uint8_t*)0x7fff001fee76 = t371;
    *(uint8_t*)0x7fff001fee75 = t372;
    *(uint8_t*)0x7fff001fee74 = t373;
    *(uint8_t*)0x7fff001fee73 = t374;
    *(uint8_t*)0x7fff001fee72 = t375;
    *(uint8_t*)0x7fff001fee71 = t376;
    *(uint64_t*)0x7fff001fee70 = v7051;

    // 0x14146a1e7: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7064;

    // 0x14146a1eb: mov qword ptr [r10 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v6889;

    // 0x14146a1f2: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6978;

    // 0x14146a20f: movzx eax, al
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x14146a222: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t386;
    *(uint8_t*)0x7fff001fef46 = t387;
    *(uint8_t*)0x7fff001fef45 = t388;
    *(uint8_t*)0x7fff001fef44 = t389;
    *(uint8_t*)0x7fff001fef43 = t390;
    *(uint8_t*)0x7fff001fef42 = t391;
    *(uint8_t*)0x7fff001fef41 = t392;
    *(uint64_t*)0x7fff001fef40 = v7152;

    // 0x14146a298: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
    *(uint64_t*)0x7fff001fefb0 = v7282;

    // 0x14146a2ef: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe0;
    *(uint8_t*)0x7fff001fefde = 0x8b;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0x7e;
    *(uint8_t*)0x7fff001fefdb = 0x3b;
    *(uint8_t*)0x7fff001fefda = 0x20;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v7379;

    // 0x14146a30a: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x8e;
    *(uint8_t*)0x7fff001fefe6 = 0xf0;
    *(uint8_t*)0x7fff001fefe5 = 0xec;
    *(uint8_t*)0x7fff001fefe4 = 0xd5;
    *(uint8_t*)0x7fff001fefe3 = 0x85;
    *(uint8_t*)0x7fff001fefe2 = 0x25;
    *(uint8_t*)0x7fff001fefe1 = 0x16;
    *(uint64_t*)0x7fff001fefe0 = v7408;

    // 0x1403ff93a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ff93f;

    // 0x1403ff947: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ff94b;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t400;
    *(uint8_t*)0x7fff001feff6 = t401;
    *(uint8_t*)0x7fff001feff5 = t402;
    *(uint8_t*)0x7fff001feff4 = t403;
    *(uint8_t*)0x7fff001feff3 = t404;
    *(uint8_t*)0x7fff001feff2 = t405;
    *(uint8_t*)0x7fff001feff1 = t406;
    *(uint64_t*)0x7fff001feff0 = v7643;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t407;
    *(uint8_t*)0x7fff001fefee = t408;
    *(uint8_t*)0x7fff001fefed = t409;
    *(uint8_t*)0x7fff001fefec = t410;
    *(uint8_t*)0x7fff001fefeb = t411;
    *(uint8_t*)0x7fff001fefea = t412;
    *(uint8_t*)0x7fff001fefe9 = t413;
    *(uint64_t*)0x7fff001fefe8 = v7673;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xb12f600a071a9ce4: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t414;
    *(uint8_t*)0x110b7f54425cd8fc = t414;

    // 0xb12f600a071a9ce6: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t415;
    *(uint8_t*)0x110b7f54425cd8fc = t415;

    // 0xb12f600a071a9ce8: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t416;
    *(uint8_t*)0x110b7f54425cd8fc = t416;

    // 0xb12f600a071a9cea: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t417;
    *(uint8_t*)0x110b7f54425cd8fc = t417;

    // 0xb12f600a071a9cec: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t418;
    *(uint8_t*)0x110b7f54425cd8fc = t418;

    // 0xb12f600a071a9cee: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t419;
    *(uint8_t*)0x110b7f54425cd8fc = t419;

    // 0xb12f600a071a9cf0: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t420;
    *(uint8_t*)0x110b7f54425cd8fc = t420;

    // 0xb12f600a071a9cf2: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t421;
    *(uint8_t*)0x110b7f54425cd8fc = t421;

    // 0xb12f600a071a9cf4: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t422;
    *(uint8_t*)0x110b7f54425cd8fc = t422;

    // 0xb12f600a071a9cf6: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t423;
    *(uint8_t*)0x110b7f54425cd8fc = t423;

    // 0xb12f600a071a9cf8: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t424;
    *(uint8_t*)0x110b7f54425cd8fc = t424;

    // 0xb12f600a071a9cfa: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t425;
    *(uint8_t*)0x110b7f54425cd8fc = t425;

    // 0xb12f600a071a9cfc: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t426;
    *(uint8_t*)0x110b7f54425cd8fc = t426;

    // 0xb12f600a071a9cfe: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t427;
    *(uint8_t*)0x110b7f54425cd8fc = t427;

    // 0xb12f600a071a9d00: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t428;
    *(uint8_t*)0x110b7f54425cd8fc = t428;

    // 0xb12f600a071a9d02: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t429;
    *(uint8_t*)0x110b7f54425cd8fc = t429;

    // 0xb12f600a071a9d04: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t430;
    *(uint8_t*)0x110b7f54425cd8fc = t430;

    // 0xb12f600a071a9d06: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t431;
    *(uint8_t*)0x110b7f54425cd8fc = t431;

    // 0xb12f600a071a9d08: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t432;
    *(uint8_t*)0x110b7f54425cd8fc = t432;

    // 0xb12f600a071a9d0a: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t433;
    *(uint8_t*)0x110b7f54425cd8fc = t433;

    // 0xb12f600a071a9d0c: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t434;
    *(uint8_t*)0x110b7f54425cd8fc = t434;

    // 0xb12f600a071a9d0e: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t435;
    *(uint8_t*)0x110b7f54425cd8fc = t435;

    // 0xb12f600a071a9d10: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t436;
    *(uint8_t*)0x110b7f54425cd8fc = t436;

    // 0xb12f600a071a9d12: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t437;
    *(uint8_t*)0x110b7f54425cd8fc = t437;

    // 0xb12f600a071a9d14: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t438;
    *(uint8_t*)0x110b7f54425cd8fc = t438;

    // 0xb12f600a071a9d16: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t439;
    *(uint8_t*)0x110b7f54425cd8fc = t439;

    // 0xb12f600a071a9d18: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t440;
    *(uint8_t*)0x110b7f54425cd8fc = t440;

    // 0xb12f600a071a9d1a: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t441;
    *(uint8_t*)0x110b7f54425cd8fc = t441;

    // 0xb12f600a071a9d1c: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t442;
    *(uint8_t*)0x110b7f54425cd8fc = t442;

    // 0xb12f600a071a9d1e: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t443;
    *(uint8_t*)0x110b7f54425cd8fc = t443;

    // 0xb12f600a071a9d20: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t444;
    *(uint8_t*)0x110b7f54425cd8fc = t444;

    // 0xb12f600a071a9d22: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t445;
    *(uint8_t*)0x110b7f54425cd8fc = t445;

    // 0xb12f600a071a9d24: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t446;
    *(uint8_t*)0x110b7f54425cd8fc = t446;

    // 0xb12f600a071a9d26: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t447;
    *(uint8_t*)0x110b7f54425cd8fc = t447;

    // 0xb12f600a071a9d28: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t448;
    *(uint8_t*)0x110b7f54425cd8fc = t448;

    // 0xb12f600a071a9d2a: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t449;
    *(uint8_t*)0x110b7f54425cd8fc = t449;

    // 0xb12f600a071a9d2c: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t450;
    *(uint8_t*)0x110b7f54425cd8fc = t450;

    // 0xb12f600a071a9d2e: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t451;
    *(uint8_t*)0x110b7f54425cd8fc = t451;

    // 0xb12f600a071a9d30: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t452;
    *(uint8_t*)0x110b7f54425cd8fc = t452;

    // 0xb12f600a071a9d32: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t453;
    *(uint8_t*)0x110b7f54425cd8fc = t453;

    // 0xb12f600a071a9d34: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t454;
    *(uint8_t*)0x110b7f54425cd8fc = t454;

    // 0xb12f600a071a9d36: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t455;
    *(uint8_t*)0x110b7f54425cd8fc = t455;

    // 0xb12f600a071a9d38: add byte ptr [rax], al
    *(uint8_t*)0x110b7f54425cd8fc = t456;
    *(uint8_t*)0x110b7f54425cd8fc = t456;
```
