# Devirtualized pseudocode — chain driver_140440524

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140440524` |
| seed | `0x4fc08956bb91df2c` |
| insns_emulated | `3726` |
| expected_insns | `1566` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14039edad` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3285 |
| raw mem_writes | 3484 |
| stmts after lifting | 6769 |
| constant-only writes before fold | 4298 |
| constant-only writes after fold  | 4298 |
| byte-stores coalesced | 372 |
| stmts killed by DCE | 3251 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4230 * v3316)
    t2 = (v4232 - v4236)
    t3 = (v4238 + v4222)
    t4 = (v4254 - v4236)
    t5 = (v4278 + v4270)
    t6 = (v5003 + v4256)
    t7 = (v5018 + v5010)
    t8 = (v5095 + v4256)
    t9 = (v5151 + v5143)
   t10 = (v6061 ^ v6057)
   t11 = (v6063 * v6057)
   t12 = (v6074 >> 0x3c)
   t13 = (v6083 >> 0x20)
   t14 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
   t15 = (v6092 ^ v6070)
   t16 = (v6117 * v6057)
   t17 = (v6130 ^ v6128)
   t18 = (v6134 * v6128)
   t19 = (v6145 >> 0x3c)
   t20 = (v6154 >> 0x20)
   t21 = (v6156 >> (zext<64>(extract<7:0>(v6147)) & 0x3f))
   t22 = (v6163 ^ v6141)
   t23 = (v6170 * v6128)
   t24 = (v6177 ^ v6124)
   t25 = (v6262 ^ v6255)
   t26 = concat(0x0, ((v6276 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v6291)
   t28 = (v6303 ^ v6301)
   t29 = (v6305 * v6301)
   t30 = (v6316 >> 0x3c)
   t31 = (v6325 >> 0x20)
   t32 = (v6327 >> (zext<64>(extract<7:0>(v6318)) & 0x3f))
   t33 = (v6334 ^ v6312)
   t34 = (v6356 * v6301)
   t35 = (v6363 ^ v6124)
   t36 = (v6374 ^ v6367)
   t37 = concat(0x0, ((v6388 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6403)
   t39 = (v6415 ^ v6413)
   t40 = (v6417 * v6413)
   t41 = (v6428 >> 0x3c)
   t42 = (v6437 >> 0x20)
   t43 = (v6439 >> (zext<64>(extract<7:0>(v6430)) & 0x3f))
   t44 = (v6446 ^ v6424)
   t45 = (v6473 * v6413)
   t46 = concat(extract<63:8>(v6484), (((v6276 == 1) ? 0x1 : 0x0) & ((v6388 == 1) ? 0x1 : 0x0)))
   t47 = (v6480 ^ v6124)
   t48 = (v6509 ^ v6502)
   t49 = concat(0x0, ((v6523 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v6538)
   t51 = (v6550 ^ v6548)
   t52 = (v6552 * v6548)
   t53 = (v6563 >> 0x3c)
   t54 = (v6572 >> 0x20)
   t55 = (v6574 >> (zext<64>(extract<7:0>(v6565)) & 0x3f))
   t56 = (v6581 ^ v6559)
   t57 = (v6599 * v6548)
   t58 = (v6606 ^ v6124)
   t59 = (v6636 - v6628)
   t60 = (v6650 ^ v6646)
   t61 = (v6652 * v6646)
   t62 = (v6663 >> 0x3c)
   t63 = (v6672 >> 0x20)
   t64 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
   t65 = (v6688 + v6638)
   t66 = (v6681 ^ v6659)
   t67 = (v6698 * v6646)
   t68 = (v6711 ^ v6709)
   t69 = (v6713 * v6709)
   t70 = (v6724 >> 0x3c)
   t71 = (v6733 >> 0x20)
   t72 = (v6735 >> (zext<64>(extract<7:0>(v6726)) & 0x3f))
   t73 = (v6742 ^ v6720)
   t74 = (v6749 * v6709)
   t75 = (v6756 ^ v6705)
   t76 = (v6767 ^ v6760)
   t77 = (v6791 ^ v6789)
   t78 = (v6793 * v6789)
   t79 = (v6804 >> 0x3c)
   t80 = (v6813 >> 0x20)
   t81 = (v6815 >> (zext<64>(extract<7:0>(v6806)) & 0x3f))
   t82 = (v6822 ^ v6800)
   t83 = (v6829 * v6789)
   t84 = (v6836 ^ v6705)
   t85 = (v6847 ^ v6840)
   t86 = (v6871 ^ v6869)
   t87 = (v6873 * v6869)
   t88 = (v6884 >> 0x3c)
   t89 = (v6893 >> 0x20)
   t90 = (v6895 >> (zext<64>(extract<7:0>(v6886)) & 0x3f))
   t91 = (v6902 ^ v6880)
   t92 = (v6909 * v6869)
   t93 = (v6916 ^ v6705)
   t94 = (v6927 ^ v6920)
   t95 = (v6971 | v6776)
   t96 = (v6973 | v6929)
   t97 = concat(0x1a74e2c6e88d74, ((v6985 == 0) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v6856), 0x0)
   t99 = (v7519 - v7763)
  t100 = (v7755 - v7789)
  t101 = (v7837 - v7763)
  t102 = (v7951 - v7953)
  t103 = (v8332 - v7953)
  t104 = (v8334 - v8008)
  t105 = (v8350 - v8008)
  t106 = (v8008 + v7953)
  t107 = (v8426 - v8417)
  t108 = (v8436 + v8428)
  t109 = (v8491 + v8499)
  t110 = zext<?>(v8674)
  t111 = zext<?>(v8682)
  t112 = zext<?>(v8693)
  t113 = zext<?>(v8702)
  t114 = zext<?>(v8707)
  t115 = zext<?>(v8715)
  t116 = zext<?>(v8723)
  t117 = (v8731 >> 0x1c)
  t118 = zext<?>(v8740)
  t119 = zext<?>(v8743)
  t120 = zext<?>(v8762)
  t121 = zext<?>(v8765)
  t122 = concat(0x0, (((~(v8782) & ~(v8786)) == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, (((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v8807)
  t125 = zext<?>(v8818)
  t126 = zext<?>(v8827)
  t127 = (v8828 << 0x1c)
  t128 = (v8724 | v8838)
  t129 = zext<?>(v8852)
  t130 = zext<?>(v8860)
  t131 = (v8672 >> 0x38)
  t132 = concat(0x0, extract<7:0>(v8875))
  t133 = concat(extract<63:8>(v8744), (((~(v8893) & ~(v8897)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v8901)
  t135 = concat(extract<63:8>(v8902), ((v8915 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, ((((~(v8782) & ~(v8786)) == 1) ? 0x1 : 0x0) & ((v8915 == 1) ? 0x1 : 0x0)))
  t137 = concat(0x0, (((((~(v8782) & ~(v8786)) == 1) ? 0x1 : 0x0) & ((v8915 == 1) ? 0x1 : 0x0)) | (((~(v8893) & ~(v8897)) == 1) ? 0x1 : 0x0)))
  t138 = concat(extract<63:8>(v8902), (((~(v8935) & ~(v8939)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v8943)
  t140 = zext<?>(v8952)
  t141 = concat(extract<63:8>(v8953), ((v8966 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, (extract<7:0>(v8875) + (((((~(v8782) & ~(v8786)) == 1) ? 0x1 : 0x0) & ((v8915 == 1) ? 0x1 : 0x0)) | (((~(v8893) & ~(v8897)) == 1) ? 0x1 : 0x0))))
  t143 = concat(0x0, ((((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0) & ((v8966 == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, (((((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0) & ((v8966 == 1) ? 0x1 : 0x0)) | (((~(v8935) & ~(v8939)) == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, ((((((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0) & ((v8966 == 1) ? 0x1 : 0x0)) | (((~(v8935) & ~(v8939)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8875)))
  t146 = concat(0x0, ((extract<7:0>(v8875) + (((((~(v8782) & ~(v8786)) == 1) ? 0x1 : 0x0) & ((v8915 == 1) ? 0x1 : 0x0)) | (((~(v8893) & ~(v8897)) == 1) ? 0x1 : 0x0))) - ((((((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0) & ((v8966 == 1) ? 0x1 : 0x0)) | (((~(v8935) & ~(v8939)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8875))))
  t147 = zext<?>(v9017)
  t148 = (v9018 << 0x38)
  t149 = (v8845 & v9027)
  t150 = (v9029 | v9020)
  t151 = (v9043 - v9036)
  t152 = (v9280 - v9036)
  t153 = (v9304 - v9059)
  t154 = (v9059 + v9036)
  t155 = concat(extract<63:8>(v9055), 0x6c)
  t156 = (v9713 * v9715)
  t157 = (v9747 * v9715)
  t158 = (v9715 * v9727)
  t159 = (v9805 - v9807)
  t160 = (v9817 + v9807)
  t161 = (v9840 - v9842)
  t162 = (v9844 - v9833)
  t163 = (v9860 + v9852)
  t164 = (v9870 | v6383)
  t165 = concat(extract<63:8>(v9055), 0x6d)
  t166 = (v9872 | v6271)
  t167 = concat(extract<63:8>(v9888), ((v9893 == 0) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v9888), (((v9893 == 0) ? 0x1 : 0x0) | 0x1))
  t169 = concat(extract<63:8>(v9888), ((((v9893 == 0) ? 0x1 : 0x0) | 0x1) & 0x6d))
  t170 = zext<?>(v9912)
  t171 = (v9922 * v9862)
  t172 = (v9944 - v9929)
  t173 = (v9960 + v9952)
  t174 = (v9862 - v9929)
  t175 = (v9929 + v9842)
  t176 = (v9978 + v9833)
  t177 = (v10006 + v10018)
  t178 = (v10068 | v6849)
  t179 = (v10070 | v6769)
  t180 = concat(0x0, ((v10089 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v10243)
  t182 = zext<?>(v10253)
  t183 = zext<?>(v10256)
  t184 = zext<?>(v10273)
  t185 = (v9842 - v10426)
  t186 = (v10396 + v10434)
  t187 = (v10418 - v10454)
  t188 = (v10434 + v9935)
  t189 = (v10484 - v10426)
  t190 = (v10540 + v10532)
  t191 = (v10599 - v10597)
  t192 = (v10609 + v10601)
  t193 = (v11286 - v11189)
  t194 = (v11290 - v11325)
  t195 = (v11340 + v11332)
  t196 = (v11325 + v11189)
  t197 = (v11354 + v11350)
  t198 = (v11280 + v11478)
  t199 = (v15301 - v15299)
  t200 = (v15338 + v15299)
  t201 = -(v15381)
  t202 = (v15429 - v15421)
  t203 = (v15486 - v15484)
  t204 = concat(extract<63:8>(v15303), 0x8c)
  t205 = (v15534 + v15484)
  t206 = concat(extract<63:8>(v15538), 0x1)
  t207 = concat(extract<63:8>(v15538), 0x0)
  t208 = (v15741 & v15787)
  t209 = (v15730 >> 0x27)
  t210 = zext<?>(v15821)
  t211 = zext<?>(v15837)
  t212 = zext<?>(v15861)
  t213 = (v15862 << 0x27)
  t214 = (v15895 - v15888)
  t215 = (v15905 + v15888)
  t216 = zext<?>(v16045)
  t217 = (v16068 - v16062)
  t218 = -(v16090)
  t219 = (v16168 - v16166)
  t220 = (v16223 + v16166)
  t221 = (v16346 + v16344)
  t222 = (v16348 - v16340)
  t223 = (v16631 - v16623)
  t224 = (v16621 - v16623)
  t225 = (v16623 + v16370)
  t226 = zext<?>(v17138)
  t227 = zext<?>(v17349)
  t228 = zext<?>(v17380)
  t229 = zext<?>(v17411)
  t230 = zext<?>(v17742)
  t231 = zext<?>(v17833)
  t232 = (v18496 + v18488)
  t233 = (v18557 + v18538)
  t234 = concat(v17392, v17393, v17394, v17395, v17396, v17397, v17398, v17399)
  t235 = (v18740 >> 0x28)
  t236 = (v18749 * v18742)
  t237 = (v18755 & v18727)
  t238 = (v18764 * v18757)
  t239 = (v18766 + v18751)
  t240 = (v18812 + v18727)
  t241 = zext<?>(v18826)
  t242 = zext<?>(v18829)
  t243 = zext<?>(v18837)
  t244 = zext<?>(v18848)
  t245 = zext<?>(v18853)
  t246 = zext<?>(v18861)
  t247 = zext<?>(v18870)
  t248 = zext<?>(v18873)
  t249 = zext<?>(v18882)
  t250 = (v18890 >> 0x1c)
  t251 = (v18910 >> 0x1b)
  t252 = zext<?>(v18919)
  t253 = concat(0x0, ((v18936 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, (((~(v18953) & ~(v18957)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v18961)
  t256 = zext<?>(v18972)
  t257 = zext<?>(v18977)
  t258 = zext<?>(v18985)
  t259 = zext<?>(v18994)
  t260 = zext<?>(v19003)
  t261 = (v18995 << 0x1c)
  t262 = (v18883 | v19011)
  t263 = (v19025 >> 0x38)
  t264 = (v18770 >> 0x37)
  t265 = concat(extract<63:8>(v19034), (extract<7:0>(v19034) & 0x1f))
  t266 = concat(0xf5484, ((v19050 == 1) ? 0x1 : 0x0))
  t267 = concat(extract<63:8>(v18962), ((v19063 == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (((v18936 == 1) ? 0x1 : 0x0) & ((v19063 == 1) ? 0x1 : 0x0)))
  t269 = concat(0x0, ((((v18936 == 1) ? 0x1 : 0x0) & ((v19063 == 1) ? 0x1 : 0x0)) | ((v19050 == 1) ? 0x1 : 0x0)))
  t270 = concat(extract<63:8>(v18978), (((~(v19083) & ~(v19087)) == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v19091)
  t272 = zext<?>(v19100)
  t273 = concat(0xf5484, ((v19114 == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, ((((~(v18953) & ~(v18957)) == 1) ? 0x1 : 0x0) & ((v19114 == 1) ? 0x1 : 0x0)))
  t275 = concat(0x0, (((((~(v18953) & ~(v18957)) == 1) ? 0x1 : 0x0) & ((v19114 == 1) ? 0x1 : 0x0)) | (((~(v19083) & ~(v19087)) == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, ((((((~(v18953) & ~(v18957)) == 1) ? 0x1 : 0x0) & ((v19114 == 1) ? 0x1 : 0x0)) | (((~(v19083) & ~(v19087)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v19034) & 0x1f)))
  t277 = concat(0x0, (((((v18936 == 1) ? 0x1 : 0x0) & ((v19063 == 1) ? 0x1 : 0x0)) | ((v19050 == 1) ? 0x1 : 0x0)) + extract<7:0>(v19027)))
  t278 = concat(0x0, ((((((v18936 == 1) ? 0x1 : 0x0) & ((v19063 == 1) ? 0x1 : 0x0)) | ((v19050 == 1) ? 0x1 : 0x0)) + extract<7:0>(v19027)) - ((((((~(v18953) & ~(v18957)) == 1) ? 0x1 : 0x0) & ((v19114 == 1) ? 0x1 : 0x0)) | (((~(v19083) & ~(v19087)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v19034) & 0x1f))))
  t279 = (v19156 & v19018)
  t280 = concat(0x0, (((((((v18936 == 1) ? 0x1 : 0x0) & ((v19063 == 1) ? 0x1 : 0x0)) | ((v19050 == 1) ? 0x1 : 0x0)) + extract<7:0>(v19027)) - ((((((~(v18953) & ~(v18957)) == 1) ? 0x1 : 0x0) & ((v19114 == 1) ? 0x1 : 0x0)) | (((~(v19083) & ~(v19087)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v19034) & 0x1f))) + 0xf))
  t281 = zext<?>(v19174)
  t282 = (v19175 << 0x38)
  t283 = (v19158 | v19177)
  t284 = (v19202 + v19184)
  t285 = zext<?>(v20111)
  t286 = (v21308 - v21449)
  t287 = (v21461 + v21453)
  t288 = (v21587 + v21541)
  t289 = (v21626 * v21628)
  t290 = (v21647 * v21645)
  t291 = (v21649 + v21630)
  t292 = (v21641 * v21624)
  t293 = (v21665 * v21628)
  t294 = (v21667 + v21661)
  t295 = (v21671 + v19184)
  t296 = (v21628 * v21645)
  t297 = (v21687 + v21661)
  t298 = zext<?>(v21847)
  t299 = extract<63:0>(v20111)
  t300 = -(v21850)
  t301 = extract<63:0>(v21847)
  t302 = -((v21862 + zext<?>(v21856)))
  t303 = extract<127:64>(zext<?>(v21854))
  t304 = (v21979 + v21974)
  t305 = (v21978 + v21850)
  t306 = ((v21983 + v21862) + zext<?>(v21993))
  t307 = (v22038 - v22048)
  t308 = (v22060 + v22052)
  t309 = (v22048 + v21820)
  t310 = zext<?>(v22442)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v2403)
  t375 = extract<55:48>(v2403)
  t376 = extract<47:40>(v2403)
  t377 = extract<39:32>(v2403)
  t378 = extract<31:24>(v2403)
  t379 = extract<23:16>(v2403)
  t380 = extract<15:8>(v2403)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v3316)
  t396 = extract<55:48>(v3316)
  t397 = extract<47:40>(v3316)
  t398 = extract<39:32>(v3316)
  t399 = extract<31:24>(v3316)
  t400 = extract<23:16>(v3316)
  t401 = extract<15:8>(v3316)
  t402 = extract<63:56>(v3329)
  t403 = extract<55:48>(v3329)
  t404 = extract<47:40>(v3329)
  t405 = extract<39:32>(v3329)
  t406 = extract<31:24>(v3329)
  t407 = extract<23:16>(v3329)
  t408 = extract<15:8>(v3329)
  t409 = extract<63:56>(v3355)
  t410 = extract<55:48>(v3355)
  t411 = extract<47:40>(v3355)
  t412 = extract<39:32>(v3355)
  t413 = extract<31:24>(v3355)
  t414 = extract<23:16>(v3355)
  t415 = extract<15:8>(v3355)
  t416 = extract<63:56>(v3368)
  t417 = extract<55:48>(v3368)
  t418 = extract<47:40>(v3368)
  t419 = extract<39:32>(v3368)
  t420 = extract<31:24>(v3368)
  t421 = extract<23:16>(v3368)
  t422 = extract<15:8>(v3368)
  t423 = extract<63:56>(v3394)
  t424 = extract<55:48>(v3394)
  t425 = extract<47:40>(v3394)
  t426 = extract<39:32>(v3394)
  t427 = extract<31:24>(v3394)
  t428 = extract<23:16>(v3394)
  t429 = extract<15:8>(v3394)
  t430 = extract<63:56>(v3407)
  t431 = extract<55:48>(v3407)
  t432 = extract<47:40>(v3407)
  t433 = extract<39:32>(v3407)
  t434 = extract<31:24>(v3407)
  t435 = extract<23:16>(v3407)
  t436 = extract<15:8>(v3407)
  t437 = extract<63:56>(v3420)
  t438 = extract<55:48>(v3420)
  t439 = extract<47:40>(v3420)
  t440 = extract<39:32>(v3420)
  t441 = extract<31:24>(v3420)
  t442 = extract<23:16>(v3420)
  t443 = extract<15:8>(v3420)
  t444 = extract<63:56>(v3433)
  t445 = extract<55:48>(v3433)
  t446 = extract<47:40>(v3433)
  t447 = extract<39:32>(v3433)
  t448 = extract<31:24>(v3433)
  t449 = extract<23:16>(v3433)
  t450 = extract<15:8>(v3433)
  t451 = extract<63:56>(v3446)
  t452 = extract<55:48>(v3446)
  t453 = extract<47:40>(v3446)
  t454 = extract<39:32>(v3446)
  t455 = extract<31:24>(v3446)
  t456 = extract<23:16>(v3446)
  t457 = extract<15:8>(v3446)
  t458 = extract<63:56>(v3459)
  t459 = extract<55:48>(v3459)
  t460 = extract<47:40>(v3459)
  t461 = extract<39:32>(v3459)
  t462 = extract<31:24>(v3459)
  t463 = extract<23:16>(v3459)
  t464 = extract<15:8>(v3459)
  t465 = extract<63:56>(v3498)
  t466 = extract<55:48>(v3498)
  t467 = extract<47:40>(v3498)
  t468 = extract<39:32>(v3498)
  t469 = extract<31:24>(v3498)
  t470 = extract<23:16>(v3498)
  t471 = extract<15:8>(v3498)
  t472 = extract<63:56>(v6271)
  t473 = extract<55:48>(v6271)
  t474 = extract<47:40>(v6271)
  t475 = extract<39:32>(v6271)
  t476 = extract<31:24>(v6271)
  t477 = extract<23:16>(v6271)
  t478 = extract<15:8>(v6271)
  t479 = extract<31:0>(v6289)
  t480 = extract<63:56>(v6383)
  t481 = extract<55:48>(v6383)
  t482 = extract<47:40>(v6383)
  t483 = extract<39:32>(v6383)
  t484 = extract<31:24>(v6383)
  t485 = extract<23:16>(v6383)
  t486 = extract<15:8>(v6383)
  t487 = extract<31:0>(v6401)
  t488 = extract<63:56>(v6518)
  t489 = extract<55:48>(v6518)
  t490 = extract<47:40>(v6518)
  t491 = extract<39:32>(v6518)
  t492 = extract<31:24>(v6518)
  t493 = extract<23:16>(v6518)
  t494 = extract<15:8>(v6518)
  t495 = extract<31:0>(v6536)
  t496 = ((v6523 == 1) ? 0x1 : 0x0)
  t497 = extract<63:56>(v6610)
  t498 = extract<55:48>(v6610)
  t499 = extract<47:40>(v6610)
  t500 = extract<39:32>(v6610)
  t501 = extract<31:24>(v6610)
  t502 = extract<23:16>(v6610)
  t503 = extract<15:8>(v6610)
  t504 = extract<63:56>(v6769)
  t505 = extract<55:48>(v6769)
  t506 = extract<47:40>(v6769)
  t507 = extract<39:32>(v6769)
  t508 = extract<31:24>(v6769)
  t509 = extract<23:16>(v6769)
  t510 = extract<15:8>(v6769)
  t511 = extract<63:56>(v6849)
  t512 = extract<55:48>(v6849)
  t513 = extract<47:40>(v6849)
  t514 = extract<39:32>(v6849)
  t515 = extract<31:24>(v6849)
  t516 = extract<23:16>(v6849)
  t517 = extract<15:8>(v6849)
  t518 = extract<63:56>(v6929)
  t519 = extract<55:48>(v6929)
  t520 = extract<47:40>(v6929)
  t521 = extract<39:32>(v6929)
  t522 = extract<31:24>(v6929)
  t523 = extract<23:16>(v6929)
  t524 = extract<15:8>(v6929)
  t525 = extract<63:56>(v7932)
  t526 = extract<55:48>(v7932)
  t527 = extract<47:40>(v7932)
  t528 = extract<39:32>(v7932)
  t529 = extract<31:24>(v7932)
  t530 = extract<23:16>(v7932)
  t531 = extract<15:8>(v7932)
  t532 = extract<63:56>(v8396)
  t533 = extract<55:48>(v8396)
  t534 = extract<47:40>(v8396)
  t535 = extract<39:32>(v8396)
  t536 = extract<31:24>(v8396)
  t537 = extract<23:16>(v8396)
  t538 = extract<15:8>(v8396)
  t539 = extract<63:56>(v8503)
  t540 = extract<55:48>(v8503)
  t541 = extract<47:40>(v8503)
  t542 = extract<39:32>(v8503)
  t543 = extract<31:24>(v8503)
  t544 = extract<23:16>(v8503)
  t545 = extract<15:8>(v8503)
  t546 = extract<31:0>(v8672)
  t547 = extract<31:0>(v8424)
  t548 = (v8682 - v8674)
  t549 = (v8702 & 0xfffffff)
  t550 = (v8682 & 0xfffffff)
  t551 = (v8693 & 0xfffffff)
  t552 = extract<31:0>(v8733)
  t553 = (v8740 & 0xfffffff)
  t554 = (v8707 - v8715)
  t555 = (v8723 - v8715)
  t556 = (v8762 + extract<31:0>(v8788))
  t557 = (v8807 - v8765)
  t558 = (v8818 - extract<31:0>(v8805))
  t559 = (v8807 & 0xfffffff)
  t560 = (v8827 & 0xfffffff)
  t561 = (v8743 - v8852)
  t562 = extract<31:0>(v8788)
  t563 = (v8901 & 0xfffffff)
  t564 = (v8860 - v8852)
  t565 = (v8765 + extract<31:0>(v8805))
  t566 = -(v8943)
  t567 = (v8952 & 0xfffffff)
  t568 = ((extract<7:0>(v8875) + (((((~(v8782) & ~(v8786)) == 1) ? 0x1 : 0x0) & ((v8915 == 1) ? 0x1 : 0x0)) | (((~(v8893) & ~(v8897)) == 1) ? 0x1 : 0x0))) - ((((((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0) & ((v8966 == 1) ? 0x1 : 0x0)) | (((~(v8935) & ~(v8939)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8875)))
  t569 = zext<?>(v9016)
  t570 = extract<63:56>(v9368)
  t571 = extract<55:48>(v9368)
  t572 = extract<47:40>(v9368)
  t573 = extract<39:32>(v9368)
  t574 = extract<31:24>(v9368)
  t575 = extract<23:16>(v9368)
  t576 = extract<15:8>(v9368)
  t577 = extract<63:56>(v9692)
  t578 = extract<55:48>(v9692)
  t579 = extract<47:40>(v9692)
  t580 = extract<39:32>(v9692)
  t581 = extract<31:24>(v9692)
  t582 = extract<23:16>(v9692)
  t583 = extract<15:8>(v9692)
  t584 = ((((v9893 == 0) ? 0x1 : 0x0) | 0x1) & 0x6d)
  t585 = zext<?>(v9911)
  t586 = extract<63:56>(v10106)
  t587 = extract<55:48>(v10106)
  t588 = extract<47:40>(v10106)
  t589 = extract<39:32>(v10106)
  t590 = extract<31:24>(v10106)
  t591 = extract<23:16>(v10106)
  t592 = extract<15:8>(v10106)
  t593 = extract<63:56>(v10119)
  t594 = extract<55:48>(v10119)
  t595 = extract<47:40>(v10119)
  t596 = extract<39:32>(v10119)
  t597 = extract<31:24>(v10119)
  t598 = extract<23:16>(v10119)
  t599 = extract<15:8>(v10119)
  t600 = extract<63:56>(v10132)
  t601 = extract<55:48>(v10132)
  t602 = extract<47:40>(v10132)
  t603 = extract<39:32>(v10132)
  t604 = extract<31:24>(v10132)
  t605 = extract<23:16>(v10132)
  t606 = extract<15:8>(v10132)
  t607 = extract<63:56>(v10158)
  t608 = extract<55:48>(v10158)
  t609 = extract<47:40>(v10158)
  t610 = extract<39:32>(v10158)
  t611 = extract<31:24>(v10158)
  t612 = extract<23:16>(v10158)
  t613 = extract<15:8>(v10158)
  t614 = extract<63:56>(v9684)
  t615 = extract<55:48>(v9684)
  t616 = extract<47:40>(v9684)
  t617 = extract<39:32>(v9684)
  t618 = extract<31:24>(v9684)
  t619 = extract<23:16>(v9684)
  t620 = extract<15:8>(v9684)
  t621 = extract<63:56>(v10193)
  t622 = extract<55:48>(v10193)
  t623 = extract<47:40>(v10193)
  t624 = extract<39:32>(v10193)
  t625 = extract<31:24>(v10193)
  t626 = extract<23:16>(v10193)
  t627 = extract<15:8>(v10193)
  t628 = extract<63:56>(v9797)
  t629 = extract<55:48>(v9797)
  t630 = extract<47:40>(v9797)
  t631 = extract<39:32>(v9797)
  t632 = extract<31:24>(v9797)
  t633 = extract<23:16>(v9797)
  t634 = extract<15:8>(v9797)
  t635 = extract<63:56>(v9821)
  t636 = extract<55:48>(v9821)
  t637 = extract<47:40>(v9821)
  t638 = extract<39:32>(v9821)
  t639 = extract<31:24>(v9821)
  t640 = extract<23:16>(v9821)
  t641 = extract<15:8>(v9821)
  t642 = extract<63:56>(v10028)
  t643 = extract<55:48>(v10028)
  t644 = extract<47:40>(v10028)
  t645 = extract<39:32>(v10028)
  t646 = extract<31:24>(v10028)
  t647 = extract<23:16>(v10028)
  t648 = extract<15:8>(v10028)
  t649 = (v10253 & extract<31:0>(v6536))
  t650 = (extract<31:0>(v10241) | 0x1)
  t651 = extract<63:56>(v10578)
  t652 = extract<55:48>(v10578)
  t653 = extract<47:40>(v10578)
  t654 = extract<39:32>(v10578)
  t655 = extract<31:24>(v10578)
  t656 = extract<23:16>(v10578)
  t657 = extract<15:8>(v10578)
  t658 = extract<63:56>(v10954)
  t659 = extract<55:48>(v10954)
  t660 = extract<47:40>(v10954)
  t661 = extract<39:32>(v10954)
  t662 = extract<31:24>(v10954)
  t663 = extract<23:16>(v10954)
  t664 = extract<15:8>(v10954)
  t665 = extract<63:56>(v10994)
  t666 = extract<55:48>(v10994)
  t667 = extract<47:40>(v10994)
  t668 = extract<39:32>(v10994)
  t669 = extract<31:24>(v10994)
  t670 = extract<23:16>(v10994)
  t671 = extract<15:8>(v10994)
  t672 = extract<63:56>(v11007)
  t673 = extract<55:48>(v11007)
  t674 = extract<47:40>(v11007)
  t675 = extract<39:32>(v11007)
  t676 = extract<31:24>(v11007)
  t677 = extract<23:16>(v11007)
  t678 = extract<15:8>(v11007)
  t679 = extract<63:56>(v11111)
  t680 = extract<55:48>(v11111)
  t681 = extract<47:40>(v11111)
  t682 = extract<39:32>(v11111)
  t683 = extract<31:24>(v11111)
  t684 = extract<23:16>(v11111)
  t685 = extract<15:8>(v11111)
  t686 = extract<63:56>(v11148)
  t687 = extract<55:48>(v11148)
  t688 = extract<47:40>(v11148)
  t689 = extract<39:32>(v11148)
  t690 = extract<31:24>(v11148)
  t691 = extract<23:16>(v11148)
  t692 = extract<15:8>(v11148)
  t693 = extract<63:56>(v11163)
  t694 = extract<55:48>(v11163)
  t695 = extract<47:40>(v11163)
  t696 = extract<39:32>(v11163)
  t697 = extract<31:24>(v11163)
  t698 = extract<23:16>(v11163)
  t699 = extract<15:8>(v11163)
  t700 = extract<63:56>(v11189)
  t701 = extract<55:48>(v11189)
  t702 = extract<47:40>(v11189)
  t703 = extract<39:32>(v11189)
  t704 = extract<31:24>(v11189)
  t705 = extract<23:16>(v11189)
  t706 = extract<15:8>(v11189)
  t707 = extract<63:56>(v11202)
  t708 = extract<55:48>(v11202)
  t709 = extract<47:40>(v11202)
  t710 = extract<39:32>(v11202)
  t711 = extract<31:24>(v11202)
  t712 = extract<23:16>(v11202)
  t713 = extract<15:8>(v11202)
  t714 = extract<63:56>(v11215)
  t715 = extract<55:48>(v11215)
  t716 = extract<47:40>(v11215)
  t717 = extract<39:32>(v11215)
  t718 = extract<31:24>(v11215)
  t719 = extract<23:16>(v11215)
  t720 = extract<15:8>(v11215)
  t721 = extract<63:56>(v11228)
  t722 = extract<55:48>(v11228)
  t723 = extract<47:40>(v11228)
  t724 = extract<39:32>(v11228)
  t725 = extract<31:24>(v11228)
  t726 = extract<23:16>(v11228)
  t727 = extract<15:8>(v11228)
  t728 = extract<63:56>(v11241)
  t729 = extract<55:48>(v11241)
  t730 = extract<47:40>(v11241)
  t731 = extract<39:32>(v11241)
  t732 = extract<31:24>(v11241)
  t733 = extract<23:16>(v11241)
  t734 = extract<15:8>(v11241)
  t735 = extract<63:56>(v11486)
  t736 = extract<55:48>(v11486)
  t737 = extract<47:40>(v11486)
  t738 = extract<39:32>(v11486)
  t739 = extract<31:24>(v11486)
  t740 = extract<23:16>(v11486)
  t741 = extract<15:8>(v11486)
  t742 = extract<63:56>(v15473)
  t743 = extract<55:48>(v15473)
  t744 = extract<47:40>(v15473)
  t745 = extract<39:32>(v15473)
  t746 = extract<31:24>(v15473)
  t747 = extract<23:16>(v15473)
  t748 = extract<15:8>(v15473)
  t749 = extract<63:56>(v15538)
  t750 = extract<55:48>(v15538)
  t751 = extract<47:40>(v15538)
  t752 = extract<39:32>(v15538)
  t753 = extract<31:24>(v15538)
  t754 = extract<23:16>(v15538)
  t755 = extract<15:8>(v15538)
  t756 = extract<31:0>(v15805)
  t757 = (extract<31:0>(v15805) + zext<?>(v15831))
  t758 = (v15837 - (v15821 + zext<?>(v15855)))
  t759 = extract<63:56>(v15917)
  t760 = extract<55:48>(v15917)
  t761 = extract<47:40>(v15917)
  t762 = extract<39:32>(v15917)
  t763 = extract<31:24>(v15917)
  t764 = extract<23:16>(v15917)
  t765 = extract<15:8>(v15917)
  t766 = (extract<31:0>(v16043) * 0x43684ec9)
  t767 = extract<63:56>(v16112)
  t768 = extract<55:48>(v16112)
  t769 = extract<47:40>(v16112)
  t770 = extract<39:32>(v16112)
  t771 = extract<31:24>(v16045)
  t772 = extract<23:16>(v16045)
  t773 = extract<15:8>(v16045)
  t774 = extract<63:56>(v16227)
  t775 = extract<55:48>(v16227)
  t776 = extract<47:40>(v16227)
  t777 = extract<39:32>(v16227)
  t778 = extract<31:24>(v16227)
  t779 = extract<23:16>(v16227)
  t780 = extract<15:8>(v16227)
  t781 = extract<63:56>(v16687)
  t782 = extract<55:48>(v16687)
  t783 = extract<47:40>(v16687)
  t784 = extract<39:32>(v16687)
  t785 = extract<31:24>(v16687)
  t786 = extract<23:16>(v16687)
  t787 = extract<15:8>(v16687)
  t788 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v16696, v16697, v16698, v16699, v16700, v16701, v16702, v16703)
  t789 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v16236, v16237, v16238, v16239, v16240, v16241, v16242, v16243)
  t790 = concat(v16156, v16157, v16158, v16159, v16160, v16161, v16162, v16163, v16121, v16122, v16123, v16124, v16125, v16126, v16127, v16128)
  t791 = concat(v16033, v16034, v16035, v16036, v16037, v16038, v16039, v16040, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t792 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v15661, v15662, v15663, v15664, v15665, v15666, v15667, v15668)
  t793 = concat(v15650, v15651, v15652, v15653, v15654, v15655, v15656, v15657, v15639, v15640, v15641, v15642, v15643, v15644, v15645, v15646)
  t794 = extract<63:56>(v17048)
  t795 = extract<55:48>(v17048)
  t796 = extract<47:40>(v17048)
  t797 = extract<39:32>(v17048)
  t798 = extract<31:24>(v17048)
  t799 = extract<23:16>(v17048)
  t800 = extract<15:8>(v17048)
  t801 = extract<63:56>(v18498)
  t802 = extract<55:48>(v18498)
  t803 = extract<47:40>(v18498)
  t804 = extract<39:32>(v18498)
  t805 = extract<31:24>(v18498)
  t806 = extract<23:16>(v18498)
  t807 = extract<15:8>(v18498)
  t808 = extract<63:56>(v18559)
  t809 = extract<55:48>(v18559)
  t810 = extract<47:40>(v18559)
  t811 = extract<39:32>(v18559)
  t812 = extract<31:24>(v18559)
  t813 = extract<23:16>(v18559)
  t814 = extract<15:8>(v18559)
  t815 = extract<31:0>(v18770)
  t816 = (v18826 & 0x1099fd7)
  t817 = (v18829 + v18829)
  t818 = extract<31:0>((v18770 + v18846))
  t819 = (v18848 & 0xfffffff)
  t820 = -(v18837)
  t821 = extract<31:0>((v18770 + v18862))
  t822 = (v18870 + 0x9099fd7)
  t823 = (v18873 & 0xfffffff)
  t824 = (extract<31:0>(v18912) & 0xea90871)
  t825 = (v18853 - 0x9099fd7)
  t826 = (v18882 - v18853)
  t827 = (extract<31:0>(v18892) + extract<31:0>(v18942))
  t828 = extract<31:0>((v18970 + v18962))
  t829 = (v18972 & 0xfffffff)
  t830 = (v18972 - v18919)
  t831 = (v18985 - extract<31:0>(v18959))
  t832 = (0xfffffff & v18994)
  t833 = (v18977 - 0xf548438)
  t834 = (v18961 & 0xfffffff)
  t835 = (v19003 - v18977)
  t836 = (v18919 + extract<31:0>(v18959))
  t837 = -(v19091)
  t838 = (v19100 & 0xfffffff)
  t839 = (((((((v18936 == 1) ? 0x1 : 0x0) & ((v19063 == 1) ? 0x1 : 0x0)) | ((v19050 == 1) ? 0x1 : 0x0)) + extract<7:0>(v19027)) - ((((((~(v18953) & ~(v18957)) == 1) ? 0x1 : 0x0) & ((v19114 == 1) ? 0x1 : 0x0)) | (((~(v19083) & ~(v19087)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v19034) & 0x1f))) + 0xf)
  t840 = zext<?>(v19173)
  t841 = extract<63:56>(v19184)
  t842 = extract<55:48>(v19184)
  t843 = extract<47:40>(v19184)
  t844 = extract<39:32>(v19184)
  t845 = extract<31:24>(v19184)
  t846 = extract<23:16>(v19184)
  t847 = extract<15:8>(v19184)
  t848 = extract<63:56>(v19952)
  t849 = extract<55:48>(v19952)
  t850 = extract<47:40>(v19952)
  t851 = extract<39:32>(v19952)
  t852 = extract<31:24>(v19952)
  t853 = extract<23:16>(v19952)
  t854 = extract<15:8>(v19952)
  t855 = extract<63:56>(v19967)
  t856 = extract<55:48>(v19967)
  t857 = extract<47:40>(v19967)
  t858 = extract<39:32>(v19967)
  t859 = extract<31:24>(v19967)
  t860 = extract<23:16>(v19967)
  t861 = extract<15:8>(v19967)
  t862 = concat(v15016, v15017, v15018, v15019, v15020, v15021, v15022, v15023, v20026, v20027, v20028, v20029, v20030, v20031, v20032, v20033)
  t863 = extract<63:56>(v21505)
  t864 = extract<55:48>(v21505)
  t865 = extract<47:40>(v21505)
  t866 = extract<39:32>(v21505)
  t867 = extract<31:24>(v21505)
  t868 = extract<23:16>(v21505)
  t869 = extract<15:8>(v21505)
  t870 = extract<63:56>(v21591)
  t871 = extract<55:48>(v21591)
  t872 = extract<47:40>(v21591)
  t873 = extract<39:32>(v21591)
  t874 = extract<31:24>(v21591)
  t875 = extract<23:16>(v21591)
  t876 = extract<15:8>(v21591)
  t877 = extract<63:56>(v21723)
  t878 = extract<55:48>(v21723)
  t879 = extract<47:40>(v21723)
  t880 = extract<39:32>(v21723)
  t881 = extract<31:24>(v21723)
  t882 = extract<23:16>(v21723)
  t883 = extract<15:8>(v21723)
  t884 = concat(extract<31:0>((v20111 >> 0x60)), extract<31:0>((v20111 >> 0x40)), extract<31:0>((v20111 >> 0x60)), extract<31:0>((v20111 >> 0x40)))
  t885 = extract<63:56>(v21999)
  t886 = extract<55:48>(v21999)
  t887 = extract<47:40>(v21999)
  t888 = extract<39:32>(v21999)
  t889 = extract<31:24>(v21999)
  t890 = extract<23:16>(v21999)
  t891 = extract<15:8>(v21999)
  t892 = extract<63:56>(v21991)
  t893 = extract<55:48>(v21991)
  t894 = extract<47:40>(v21991)
  t895 = extract<39:32>(v21991)
  t896 = extract<31:24>(v21991)
  t897 = extract<23:16>(v21991)
  t898 = extract<15:8>(v21991)
  t899 = extract<63:56>(v22116)
  t900 = extract<55:48>(v22116)
  t901 = extract<47:40>(v22116)
  t902 = extract<39:32>(v22116)
  t903 = extract<31:24>(v22116)
  t904 = extract<23:16>(v22116)
  t905 = extract<15:8>(v22116)
  t906 = concat(v22008, v22009, v22010, v22011, v22012, v22013, v22014, v22015, v22019, v22020, v22021, v22022, v22023, v22024, v22025, v22026)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dd765: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428d2649: mov rbp, rsp
    rbp = v2770;

    // 0x1428d2653: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1428d265b: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1428d2663: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1428d2699: mov r8, r14
    r8 = v2794;

    // 0x1428d269c: xor r8, rdi
    r8 = v2827;

    // 0x1428d26a3: mov rcx, r8
    rcx = v2838;

    // 0x1428d26aa: mov r9, r8
    r9 = v2838;

    // 0x1428d26b7: mov r15, r9
    r15 = v2867;

    // 0x1428d26c4: mov r9, r14
    r9 = v2794;

    // 0x1428d26c7: xor r9, r8
    r9 = v2876;

    // 0x1428d26ce: mov rcx, r9
    rcx = v2887;

    // 0x1428d26d5: mov r10, r9
    r10 = v2887;

    // 0x1428d2710: mov r9, r14
    r9 = v2794;

    // 0x1428d2713: xor r9, rdi
    r9 = v2967;

    // 0x1428d271a: mov rcx, r9
    rcx = v2978;

    // 0x1428d2721: mov r10, r9
    r10 = v2978;

    // 0x1428d2755: or rcx, r8
    rcx = v2947;

    // 0x1428d2766: mov r9, r14
    r9 = v2794;

    // 0x1428d2769: xor r9, r8
    r9 = v3081;

    // 0x1428d2770: mov rcx, r9
    rcx = v3092;

    // 0x1428d2777: mov r10, r9
    r10 = v3092;

    // 0x1428d27b7: imul rcx, r8
    rcx = v3180;

    // 0x1428d27bb: mov r15, r8
    r15 = v3173;

    // 0x1428d27eb: mov r9, r8
    r9 = v3232;

    // 0x1428d2801: mov r8, r11
    r8 = v2792;

    // 0x1428d2812: add rdx, rsi
    rdx = v3272;

    // 0x1428d2815: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1428d2820: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1428d2829: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1428d2841: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1428d284a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1428d2859: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1428d2868: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1428d2877: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1428d2886: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1428d2895: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1428d28a4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1428d28b3: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1428d28e0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1428d2921: imul rax, r15
    rax = v3545;

    // 0x1428d292b: mov rdx, r8
    rdx = v3270;

    // 0x1428d293f: add r11, rcx
    r11 = v3594;

    // 0x1428d294f: mov rax, rdi
    rax = v3238;

    // 0x1428d299d: imul rcx, r13
    rcx = v3635;

    // 0x1428d29a7: mov rsi, r14
    rsi = v2794;

    // 0x1428d29b8: mov rax, rsi
    rax = v3736;

    // 0x1428d29be: mov r10, rax
    r10 = v3747;

    // 0x1428d29d5: mov rsi, r14
    rsi = v2794;

    // 0x1428d29d8: mov rax, r14
    rax = v2794;

    // 0x1428d29f6: mov rcx, rax
    rcx = v3799;

    // 0x1428d29ff: add rcx, r10
    rcx = v3752;

    // 0x1428d2a24: lea r9, [rcx + rax]
    r9 = v3853;

    // 0x1428d2a32: add rax, rcx
    rax = v3857;

    // 0x1428d2a45: mov r10, rax
    r10 = v3859;

    // 0x1428d2a4e: mov r11, rcx
    r11 = v3822;

    // 0x1428d2a68: mov r11, r9
    r11 = v3924;

    // 0x1428d2aa0: mov rsi, rcx
    rsi = v4037;

    // 0x1428d2ab4: mov r14, rbx
    r14 = v2796;

    // 0x1428d2aca: imul rcx, r13
    rcx = v4078;

    // 0x1428d2b20: mov r15, qword ptr [rbp - 0x100]
    r15 = v3270;

    // 0x1428d2b31: add rax, rsi
    rax = v4181;

    // 0x1428d2b4d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2794;

    // 0x1428d2b65: add rcx, rax
    rcx = v4215;

    // 0x1428d2b72: imul rax, qword ptr [rbp - 0x28]
    rax = t1;

    // 0x1428d2b7e: sub rax, rdx
    rax = t2;

    // 0x1428d2b81: add rax, rcx
    rax = t3;

    // 0x1428d2b84: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3459;

    // 0x1428d2b8b: sub rbx, rdx
    rbx = t4;

    // 0x1428d2b8e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3234;

    // 0x1428d2b99: sub rax, rcx
    rax = v4246;

    // 0x1428d2ba6: add rsi, rax
    rsi = t5;

    // 0x1428d2ba9: mov r8, rbx
    r8 = v4256;

    // 0x1428d2bac: sub r8, rcx
    r8 = v4288;

    // 0x1428d2baf: add rdx, rcx
    rdx = v4236;

    // 0x1428d2bb7: add rdx, rsi
    rdx = v4298;

    // 0x1428d2bba: sub r8, rsi
    r8 = v4290;

    // 0x1428d2bc2: mov r11, rdi
    r11 = v4121;

    // 0x1428d2bd2: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3485;

    // 0x1428d2bd9: sub rax, rsi
    rax = v4345;

    // 0x1428d2bdc: mov rcx, rax
    rcx = v4349;

    // 0x1428d2beb: mov r10, qword ptr [rbp - 0x160]
    r10 = v3472;

    // 0x1428d2bf2: sbb rax, r10
    rax = v4370;

    // 0x1428d2bfc: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3660;

    // 0x1428d2c03: or rdi, r11
    rdi = v4393;

    // 0x1428d2c0a: imul rcx, rdi
    rcx = v4357;

    // 0x1428d2c0e: add rcx, rsi
    rcx = v4406;

    // 0x1428d2c1e: mov rsi, r15
    rsi = v4171;

    // 0x1428d2c63: mov r11, rcx
    r11 = v4478;

    // 0x1428d2c66: mov r13, rcx
    r13 = v4478;

    // 0x1428d2c69: xor r11, r10
    r11 = v4482;

    // 0x1428d2c70: mov rcx, r11
    rcx = v4495;

    // 0x1428d2c77: mov r9, r11
    r9 = v4495;

    // 0x1428d2c95: mov r12, r13
    r12 = v4486;

    // 0x1428d2c98: xor r12, r15
    r12 = v4531;

    // 0x1428d2c9f: mov rcx, r12
    rcx = v4553;

    // 0x1428d2ca6: mov r11, r12
    r11 = v4553;

    // 0x1428d2ce1: mov r15, r13
    r15 = v4486;

    // 0x1428d2ceb: xor r15, r9
    r15 = v4633;

    // 0x1428d2cf2: mov rcx, r15
    rcx = v4655;

    // 0x1428d2cf9: mov r12, r15
    r12 = v4655;

    // 0x1428d2d46: mov r9, r13
    r9 = v4486;

    // 0x1428d2d49: xor r9, r8
    r9 = v4779;

    // 0x1428d2d50: mov rcx, r9
    rcx = v4790;

    // 0x1428d2d57: mov r10, r9
    r10 = v4790;

    // 0x1428d2d94: mov r8, rcx
    r8 = v4871;

    // 0x1428d2d9e: mov r10, r9
    r10 = v4884;

    // 0x1428d2dab: mov rcx, r10
    rcx = v4890;

    // 0x1428d2dae: sub rcx, rax
    rcx = v4898;

    // 0x1428d2db1: add rax, r12
    rax = v4888;

    // 0x1428d2db4: imul rcx, rdi
    rcx = v4900;

    // 0x1428d2e12: add rcx, rbx
    rcx = t6;

    // 0x1428d2e1f: add rax, rcx
    rax = t7;

    // 0x1428d2e3f: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3234;

    // 0x1428d2e4a: add r9, rax
    r9 = v4884;

    // 0x1428d2e51: mov rcx, r12
    rcx = v4888;

    // 0x1428d2e57: mov r11, r9
    r11 = v5061;

    // 0x1428d2e5a: add rcx, rdx
    rcx = v5075;

    // 0x1428d2e6a: add rdx, rbx
    rdx = t8;

    // 0x1428d2e6d: sub rdx, rax
    rdx = v5102;

    // 0x1428d2e70: mov r9, qword ptr [rbp - 0x10]
    r9 = v3690;

    // 0x1428d2e78: add r11, rcx
    r11 = v5083;

    // 0x1428d2e7f: sub rdx, rcx
    rdx = v5110;

    // 0x1428d2e8c: add rbx, rdx
    rbx = t9;

    // 0x1428d2eb9: mov r9, rdx
    r9 = v5216;

    // 0x1428d2f07: mov rax, r10
    rax = v4890;

    // 0x1428d2f0a: sub rax, r13
    rax = v5314;

    // 0x1428d2f0d: imul rax, rdi
    rax = v5316;

    // 0x1428d2f1c: mov rax, r10
    rax = v4890;

    // 0x1428d2f1f: sub rax, rcx
    rax = v5343;

    // 0x1428d2f22: imul rax, rdi
    rax = v5345;

    // 0x1428d2f2e: sub r10, rdx
    r10 = v4890;

    // 0x1428d2f31: mov rsi, rdx
    rsi = v5368;

    // 0x1428d2f34: imul r10, rdi
    r10 = v5372;

    // 0x1428d2f49: mov rax, r12
    rax = v4888;

    // 0x1428d2f4c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3381;

    // 0x1428d2f66: mov r10, r11
    r10 = v5428;

    // 0x1428d2f69: imul r10, qword ptr [rbp - 0x70]
    r10 = v5436;

    // 0x1428d2f8e: add r13, r12
    r13 = v4888;

    // 0x1428d2f91: mov rax, qword ptr [rbp - 0x40]
    rax = v4121;

    // 0x1428d2fb2: add rcx, r12
    rcx = v4888;

    // 0x1428d2fbc: add rsi, r12
    rsi = v4888;

    // 0x1428d2fca: mov r12, r15
    r12 = v5055;

    // 0x1428d2fdb: mov r15, rdx
    r15 = v5408;

    // 0x1428d2fec: mov r9, rcx
    r9 = v5571;

    // 0x1428d3039: add rax, r11
    rax = v5428;

    // 0x1428d303f: sub rax, rdi
    rax = v5725;

    // 0x1428d3042: mov r9, qword ptr [rbp - 0x10]
    r9 = v3690;

    // 0x1428d305a: sub rcx, rdi
    rcx = v5756;

    // 0x1428d305d: sub rcx, rax
    rcx = v5764;

    // 0x1428d3070: add r8, rdi
    r8 = v5790;

    // 0x1428d3073: add r8, rax
    r8 = v5798;

    // 0x1428d3076: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4121;

    // 0x1428d307e: add r8, rdx
    r8 = v5806;

    // 0x1428d30af: mov r8, r12
    r8 = v5567;

    // 0x1428d30b6: add rax, rcx
    rax = v5841;

    // 0x1428d30ea: sub rcx, rsi
    rcx = v5929;

    // 0x1428d3101: add rax, rsi
    rax = v5955;

    // 0x1428d3111: mov r10, rcx
    r10 = v5973;

    // 0x1428d311e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2794;

    // 0x1428d3125: xor rsi, rax
    rsi = v5983;

    // 0x1428d312c: mov rcx, rsi
    rcx = v5994;

    // 0x1428d3133: mov r9, rsi
    r9 = v5994;

    // 0x1428d3141: add r10, rdx
    r10 = v5981;

    // 0x1428d3159: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3446;

    // 0x1428d3160: mov rsi, rdi
    rsi = v6059;

    // 0x1428d3163: xor rsi, rdx
    rsi = t10;

    // 0x1428d3166: imul rsi, rdx
    rsi = t11;

    // 0x1428d316a: mov rcx, rsi
    rcx = v6070;

    // 0x1428d316d: shr rcx, 0x3c
    rcx = t12;

    // 0x1428d3171: mov rax, rsi
    rax = v6070;

    // 0x1428d3174: shr rax, 0x20
    rax = t13;

    // 0x1428d3178: shr rax, cl
    rax = t14;

    // 0x1428d3186: xor rax, rsi
    rax = t15;

    // 0x1428d3189: imul rax, rdx
    rax = t16;

    // 0x1428d3197: mov rsi, rdi
    rsi = v6059;

    // 0x1428d319a: mov r12, rdi
    r12 = v6059;

    // 0x1428d319d: xor rsi, rdx
    rsi = t17;

    // 0x1428d31a0: imul rsi, rdx
    rsi = t18;

    // 0x1428d31a4: mov rcx, rsi
    rcx = v6141;

    // 0x1428d31a7: shr rcx, 0x3c
    rcx = t19;

    // 0x1428d31ab: mov rdi, rsi
    rdi = v6141;

    // 0x1428d31ae: shr rdi, 0x20
    rdi = t20;

    // 0x1428d31b2: shr rdi, cl
    rdi = t21;

    // 0x1428d31b5: xor rdi, rsi
    rdi = t22;

    // 0x1428d31b8: imul rdi, rdx
    rdi = t23;

    // 0x1428d31c9: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6183;

    // 0x1428d31e8: mov r10, r8
    r10 = v5875;

    // 0x1428d31fc: xor rdi, rax
    rdi = t24;

    // 0x1428d320b: xor rsi, rdi
    rsi = t25;

    // 0x1428d3215: sete cl
    rcx = t26;

    // 0x1428d3218: mov r15d, ecx
    r15 = t27;

    // 0x1428d322b: mov rdi, r12
    rdi = v6132;

    // 0x1428d322e: xor rdi, rsi
    rdi = t28;

    // 0x1428d3231: imul rdi, rsi
    rdi = t29;

    // 0x1428d3235: mov rcx, rdi
    rcx = v6312;

    // 0x1428d3238: shr rcx, 0x3c
    rcx = t30;

    // 0x1428d323c: mov r8, rdi
    r8 = v6312;

    // 0x1428d323f: shr r8, 0x20
    r8 = t31;

    // 0x1428d3243: shr r8, cl
    r8 = t32;

    // 0x1428d3246: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4982;

    // 0x1428d324a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5324;

    // 0x1428d3255: xor r8, rdi
    r8 = t33;

    // 0x1428d3258: imul r8, rsi
    r8 = t34;

    // 0x1428d325c: xor r8, rax
    r8 = t35;

    // 0x1428d326b: xor rsi, r8
    rsi = t36;

    // 0x1428d3275: sete cl
    rcx = t37;

    // 0x1428d3278: mov r13d, ecx
    r13 = t38;

    // 0x1428d328b: mov rdi, r12
    rdi = v6132;

    // 0x1428d328e: xor rdi, rsi
    rdi = t39;

    // 0x1428d3291: imul rdi, rsi
    rdi = t40;

    // 0x1428d3295: mov rcx, rdi
    rcx = v6424;

    // 0x1428d3298: shr rcx, 0x3c
    rcx = t41;

    // 0x1428d329c: mov r9, rdi
    r9 = v6424;

    // 0x1428d329f: shr r9, 0x20
    r9 = t42;

    // 0x1428d32a3: shr r9, cl
    r9 = t43;

    // 0x1428d32a6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5226;

    // 0x1428d32ad: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5510;

    // 0x1428d32be: xor r9, rdi
    r9 = t44;

    // 0x1428d32c1: imul r9, rsi
    r9 = t45;

    // 0x1428d32c5: mov ecx, r15d
    rcx = t27;

    // 0x1428d32c8: and cl, r13b
    rcx = t46;

    // 0x1428d32d1: xor r9, rax
    r9 = t47;

    // 0x1428d32e0: xor rdi, r9
    rdi = t48;

    // 0x1428d32ea: sete cl
    rcx = t49;

    // 0x1428d32ed: mov r11d, ecx
    r11 = t50;

    // 0x1428d3300: mov r9, r12
    r9 = v6132;

    // 0x1428d3303: xor r9, rdi
    r9 = t51;

    // 0x1428d3306: imul r9, rdi
    r9 = t52;

    // 0x1428d330a: mov rcx, r9
    rcx = v6559;

    // 0x1428d330d: shr rcx, 0x3c
    rcx = t53;

    // 0x1428d3311: mov r10, r9
    r10 = v6559;

    // 0x1428d3314: shr r10, 0x20
    r10 = t54;

    // 0x1428d3318: shr r10, cl
    r10 = t55;

    // 0x1428d331b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5124;

    // 0x1428d331f: mov r14, qword ptr [rbp - 0x98]
    r14 = v5487;

    // 0x1428d332a: xor r10, r9
    r10 = t56;

    // 0x1428d332d: imul r10, rdi
    r10 = t57;

    // 0x1428d3331: xor r10, rax
    r10 = t58;

    // 0x1428d333b: add rbx, rdx
    rbx = v6191;

    // 0x1428d333e: mov rdx, r10
    rdx = v6610;

    // 0x1428d3341: sub rdx, rbx
    rdx = t59;

    // 0x1428d334e: mov r10, qword ptr [rbp - 0x38]
    r10 = v3355;

    // 0x1428d3352: mov r8, r10
    r8 = v6648;

    // 0x1428d3355: xor r8, rdi
    r8 = t60;

    // 0x1428d3358: imul r8, rdi
    r8 = t61;

    // 0x1428d335c: mov rcx, r8
    rcx = v6659;

    // 0x1428d335f: shr rcx, 0x3c
    rcx = t62;

    // 0x1428d3363: mov rax, r8
    rax = v6659;

    // 0x1428d3366: shr rax, 0x20
    rax = t63;

    // 0x1428d336a: shr rax, cl
    rax = t64;

    // 0x1428d3377: add r14, rdx
    r14 = t65;

    // 0x1428d337a: xor rax, r8
    rax = t66;

    // 0x1428d337d: imul rax, rdi
    rax = t67;

    // 0x1428d338b: mov rdi, r10
    rdi = v6648;

    // 0x1428d338e: xor rdi, rdx
    rdi = t68;

    // 0x1428d3391: imul rdi, rdx
    rdi = t69;

    // 0x1428d3395: mov rcx, rdi
    rcx = v6720;

    // 0x1428d3398: shr rcx, 0x3c
    rcx = t70;

    // 0x1428d339c: mov r8, rdi
    r8 = v6720;

    // 0x1428d339f: shr r8, 0x20
    r8 = t71;

    // 0x1428d33a3: shr r8, cl
    r8 = t72;

    // 0x1428d33a6: xor r8, rdi
    r8 = t73;

    // 0x1428d33a9: imul r8, rdx
    r8 = t74;

    // 0x1428d33ad: xor r8, rax
    r8 = t75;

    // 0x1428d33ba: xor rcx, r8
    rcx = t76;

    // 0x1428d33bd: mov r9, rcx
    r9 = v6769;

    // 0x1428d33d1: mov rdi, r10
    rdi = v6648;

    // 0x1428d33d4: xor rdi, rdx
    rdi = t77;

    // 0x1428d33d7: imul rdi, rdx
    rdi = t78;

    // 0x1428d33db: mov rcx, rdi
    rcx = v6800;

    // 0x1428d33de: shr rcx, 0x3c
    rcx = t79;

    // 0x1428d33e2: mov r8, rdi
    r8 = v6800;

    // 0x1428d33e5: shr r8, 0x20
    r8 = t80;

    // 0x1428d33e9: shr r8, cl
    r8 = t81;

    // 0x1428d33ec: xor r8, rdi
    r8 = t82;

    // 0x1428d33ef: imul r8, rdx
    r8 = t83;

    // 0x1428d33f3: xor r8, rax
    r8 = t84;

    // 0x1428d3400: xor rcx, r8
    rcx = t85;

    // 0x1428d3403: mov r15, rcx
    r15 = v6849;

    // 0x1428d3417: mov r8, r10
    r8 = v6648;

    // 0x1428d341a: xor r8, rdx
    r8 = t86;

    // 0x1428d341d: imul r8, rdx
    r8 = t87;

    // 0x1428d3421: mov rcx, r8
    rcx = v6880;

    // 0x1428d3424: shr rcx, 0x3c
    rcx = t88;

    // 0x1428d3428: mov rdi, r8
    rdi = v6880;

    // 0x1428d342b: shr rdi, 0x20
    rdi = t89;

    // 0x1428d342f: shr rdi, cl
    rdi = t90;

    // 0x1428d3432: xor rdi, r8
    rdi = t91;

    // 0x1428d3435: imul rdi, rdx
    rdi = t92;

    // 0x1428d3439: xor rdi, rax
    rdi = t93;

    // 0x1428d3446: xor rcx, rdi
    rcx = t94;

    // 0x1428d345f: mov rax, r15
    rax = v6856;

    // 0x1428d3462: or rax, r9
    rax = t95;

    // 0x1428d3465: or rax, rcx
    rax = t96;

    // 0x1428d3468: setne dl
    rdx = t97;

    // 0x1428d346b: add r14, rbx
    r14 = v6628;

    // 0x1428d346e: mov rax, qword ptr [rbp - 0x10]
    rax = v3690;

    // 0x1428d3474: mov r9, qword ptr [rbp - 0x20]
    r9 = v4882;

    // 0x1428d3489: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4486;

    // 0x1428d3490: xor rdi, rax
    rdi = v7026;

    // 0x1428d3497: mov rcx, rdi
    rcx = v7037;

    // 0x1428d349e: mov rsi, rdi
    rsi = v7037;

    // 0x1428d34ce: mov rax, r14
    rax = v6989;

    // 0x1428d34d5: sub rsi, r10
    rsi = v7111;

    // 0x1428d34e2: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3342;

    // 0x1428d34e9: mov r8, r13
    r8 = v7142;

    // 0x1428d34f3: mov rcx, r8
    rcx = v7153;

    // 0x1428d34fa: mov rbx, r8
    rbx = v7153;

    // 0x1428d3522: mov rdi, r13
    rdi = v7142;

    // 0x1428d352c: mov rcx, rdi
    rcx = v7214;

    // 0x1428d3533: mov r8, rdi
    r8 = v7214;

    // 0x1428d3548: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4121;

    // 0x1428d3553: add r14, rax
    r14 = v7119;

    // 0x1428d358c: mov rdi, r13
    rdi = v7142;

    // 0x1428d358f: mov rax, r13
    rax = v7142;

    // 0x1428d3599: mov rcx, rdi
    rcx = v7338;

    // 0x1428d35a0: mov r8, rdi
    r8 = v7338;

    // 0x1428d35c1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5353;

    // 0x1428d35c5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5525;

    // 0x1428d35d0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5382;

    // 0x1428d35d4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5544;

    // 0x1428d35e6: sete r15b
    r15 = t98;

    // 0x1428d35f8: mov rdi, rax
    rdi = v7329;

    // 0x1428d3602: mov rcx, rdi
    rcx = v7435;

    // 0x1428d3609: mov r9, rdi
    r9 = v7435;

    // 0x1428d361d: mov r8, qword ptr [rbp - 0x80]
    r8 = v5820;

    // 0x1428d3621: mov r12, qword ptr [rbp - 0x78]
    r12 = v6027;

    // 0x1428d3652: mov rdi, rax
    rdi = v7329;

    // 0x1428d3655: mov r12, rax
    r12 = v7329;

    // 0x1428d365f: mov rcx, rdi
    rcx = v7528;

    // 0x1428d3666: mov r8, rdi
    r8 = v7528;

    // 0x1428d366d: shr r8, cl
    r8 = v7543;

    // 0x1428d3681: mov rcx, r8
    rcx = v7568;

    // 0x1428d3688: sub rcx, r10
    rcx = v7588;

    // 0x1428d368b: sub rcx, rdx
    rcx = v7596;

    // 0x1428d368e: sub rcx, r11
    rcx = v7604;

    // 0x1428d36a5: add r14, r11
    r14 = v7630;

    // 0x1428d36a8: and r15b, byte ptr [rbp - 0x58]
    r15 = t98;

    // 0x1428d36ac: and r15b, r9b
    r15 = t98;

    // 0x1428d36ba: mov r15, rcx
    r15 = v7662;

    // 0x1428d36ce: add r14, rax
    r14 = v7688;

    // 0x1428d36d5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4059;

    // 0x1428d36e1: mov rax, qword ptr [rbp - 0x128]
    rax = v3513;

    // 0x1428d36eb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3316;

    // 0x1428d36ef: sub rdx, rax
    rdx = v7743;

    // 0x1428d36f2: mov rcx, rdx
    rcx = v7745;

    // 0x1428d36f5: mov r11, rdx
    r11 = v7745;

    // 0x1428d36f8: mov r8, qword ptr [rbp - 0x70]
    r8 = v3173;

    // 0x1428d36fc: imul rcx, r8
    rcx = v7753;

    // 0x1428d3700: add rax, rcx
    rax = v7759;

    // 0x1428d3703: mov r10, r12
    r10 = v7519;

    // 0x1428d3706: sub r12, rax
    r12 = t99;

    // 0x1428d3709: mov rdx, r12
    rdx = v7773;

    // 0x1428d370c: mov r9, qword ptr [rbp - 0x120]
    r9 = v6221;

    // 0x1428d3717: add rcx, rdx
    rcx = v7759;

    // 0x1428d371a: sub r11, rcx
    r11 = t100;

    // 0x1428d371d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6949;

    // 0x1428d3721: mov rsi, rbx
    rsi = v7805;

    // 0x1428d3724: mov r14, qword ptr [rbp - 0x10]
    r14 = v7094;

    // 0x1428d3728: or rsi, r14
    rsi = v7809;

    // 0x1428d3733: mov rdi, r13
    rdi = v7399;

    // 0x1428d373d: sub rdi, rax
    rdi = t101;

    // 0x1428d3740: sub rdi, rdx
    rdi = v7848;

    // 0x1428d3747: sub rdi, r11
    rdi = v7856;

    // 0x1428d374a: add rax, rcx
    rax = v7763;

    // 0x1428d374d: sub r12, rcx
    r12 = v7773;

    // 0x1428d3755: add rax, rdi
    rax = v7874;

    // 0x1428d3758: sub r12, rdi
    r12 = v7882;

    // 0x1428d375b: or r15, qword ptr [rbp - 0x38]
    r15 = v7287;

    // 0x1428d3767: add r12, rax
    r12 = v7894;

    // 0x1428d376e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3329;

    // 0x1428d3775: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3446;

    // 0x1428d377c: sub rcx, r15
    rcx = t102;

    // 0x1428d377f: or rbx, r9
    rbx = v7783;

    // 0x1428d3786: mov rax, r8
    rax = v7757;

    // 0x1428d3789: or rax, r14
    rax = v7981;

    // 0x1428d378c: or rax, rbx
    rax = v7983;

    // 0x1428d3793: imul rax, rcx
    rax = v7955;

    // 0x1428d3797: mov r8, rcx
    r8 = v7955;

    // 0x1428d37c8: mov rcx, r10
    rcx = v7771;

    // 0x1428d37d9: mov rdi, r10
    rdi = v7771;

    // 0x1428d380e: mov r9, r10
    r9 = v7771;

    // 0x1428d3860: mov rcx, r12
    rcx = v8314;

    // 0x1428d3863: sub rcx, r15
    rcx = t103;

    // 0x1428d3866: sub rcx, rax
    rcx = t104;

    // 0x1428d3869: mov rdx, r8
    rdx = v8012;

    // 0x1428d386c: sub rdx, rax
    rdx = t105;

    // 0x1428d386f: add rax, r15
    rax = t106;

    // 0x1428d3872: mov r11, qword ptr [rbp - 0x20]
    r11 = v7008;

    // 0x1428d387a: add rax, rcx
    rax = v8360;

    // 0x1428d387d: sub rdx, rcx
    rdx = v8352;

    // 0x1428d3880: mov r10, qword ptr [rbp - 0x30]
    r10 = v7910;

    // 0x1428d3888: add rdx, rax
    rdx = v8374;

    // 0x1428d38a0: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3368;

    // 0x1428d38a7: mov rcx, r8
    rcx = v8424;

    // 0x1428d38aa: sub rcx, rax
    rcx = t107;

    // 0x1428d38b7: add rdx, rcx
    rdx = t108;

    // 0x1428d38ba: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4750;

    // 0x1428d38c8: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4620;

    // 0x1428d38d6: or rsi, r10
    rsi = v8457;

    // 0x1428d38f0: imul rdx, rsi
    rdx = v8438;

    // 0x1428d38f4: add rcx, rdx
    rcx = t109;

    // 0x1428d38fe: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3156;

    // 0x1428d3905: or rax, qword ptr [rbp - 0xc0]
    rax = v3052;

    // 0x1428d390c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2954;

    // 0x1428d3913: or rdx, rax
    rdx = v8524;

    // 0x1428d3924: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3381;

    // 0x1428d392f: or rdx, qword ptr [rbp - 0x10]
    rdx = v7094;

    // 0x1428d3933: or rdx, qword ptr [rbp - 0x28]
    rdx = v7963;

    // 0x1428d394c: mov rsi, rdx
    rsi = v8575;

    // 0x1428d3953: add rsi, rcx
    rsi = v8546;

    // 0x1428d3968: add rax, rdx
    rax = v8601;

    // 0x1428d396f: add r9, rdx
    r9 = v8613;

    // 0x1428d3976: add rsi, rax
    rsi = v8587;

    // 0x1428d3979: sub r9, rax
    r9 = v8617;

    // 0x1428d3980: add r9, rsi
    r9 = v8629;

    // 0x1428d398a: mov r10, qword ptr [rbp - 0x128]
    r10 = v3513;

    // 0x1428d3994: mov r11, r8
    r11 = v8424;

    // 0x1428d3997: or eax, r11d
    rax = t110;

    // 0x1428d399a: add r8d, r10d
    r8 = t111;

    // 0x1428d399d: mov r9d, r8d
    r9 = t111;

    // 0x1428d39a0: sub r8d, eax
    r8 = t112;

    // 0x1428d39a3: mov eax, r11d
    rax = t113;

    // 0x1428d39ab: and eax, esi
    rax = t114;

    // 0x1428d39ad: and r9d, esi
    r9 = t115;

    // 0x1428d39b0: and r8d, esi
    r8 = t116;

    // 0x1428d39b3: mov rcx, r11
    rcx = v8672;

    // 0x1428d39b6: shr rcx, 0x1c
    rcx = t117;

    // 0x1428d39ba: mov edi, ecx
    rdi = t118;

    // 0x1428d39bc: and edi, esi
    rdi = t119;

    // 0x1428d39c4: mov rdx, r10
    rdx = v8668;

    // 0x1428d39cb: lea ebx, [rdx + rcx]
    rbx = t120;

    // 0x1428d39ce: or ecx, edx
    rcx = t121;

    // 0x1428d39d6: seta r15b
    r15 = t122;

    // 0x1428d39df: seta al
    rax = t123;

    // 0x1428d39e2: add ebx, r15d
    rbx = t124;

    // 0x1428d39e5: mov r9d, ebx
    r9 = t124;

    // 0x1428d39e8: sub ebx, ecx
    rbx = t125;

    // 0x1428d39ea: sub ebx, eax
    rbx = t126;

    // 0x1428d39ec: mov esi, ebx
    rsi = t126;

    // 0x1428d39ee: shl rbx, 0x1c
    rbx = t127;

    // 0x1428d39f2: or r8, rbx
    r8 = t128;

    // 0x1428d39f5: and r9d, r12d
    r9 = t129;

    // 0x1428d39f8: and esi, r12d
    rsi = t130;

    // 0x1428d39ff: shr r11, 0x38
    r11 = t131;

    // 0x1428d3a06: or bl, r11b
    rbx = t132;

    // 0x1428d3a0c: seta dil
    rdi = t133;

    // 0x1428d3a10: add edx, r15d
    rdx = t134;

    // 0x1428d3a19: sete dl
    rdx = t135;

    // 0x1428d3a1c: and r15b, dl
    r15 = t136;

    // 0x1428d3a1f: or r15b, dil
    r15 = t137;

    // 0x1428d3a25: seta dl
    rdx = t138;

    // 0x1428d3a28: add ecx, eax
    rcx = t139;

    // 0x1428d3a2a: neg ecx
    rcx = t140;

    // 0x1428d3a32: sete cl
    rcx = t141;

    // 0x1428d3a35: add r10b, r11b
    r10 = t132;

    // 0x1428d3a38: add r10b, r15b
    r10 = t142;

    // 0x1428d3a3b: and al, cl
    rax = t143;

    // 0x1428d3a3d: or al, dl
    rax = t144;

    // 0x1428d3a3f: add al, bl
    rax = t145;

    // 0x1428d3a41: sub r10b, al
    r10 = t146;

    // 0x1428d3a44: movzx eax, r10b
    rax = t147;

    // 0x1428d3a48: shl rax, 0x38
    rax = t148;

    // 0x1428d3a56: and r8, r10
    r8 = t149;

    // 0x1428d3a59: or r8, rax
    r8 = t150;

    // 0x1428d3a5c: mov rax, qword ptr [rbp - 0xf8]
    rax = v3394;

    // 0x1428d3a63: sub rax, r8
    rax = t151;

    // 0x1428d3a66: mov rcx, rax
    rcx = v9045;

    // 0x1428d3a69: mov r11, rax
    r11 = v9045;

    // 0x1428d3a6c: mov r14, qword ptr [rbp - 0x18]
    r14 = v7990;

    // 0x1428d3a70: imul rcx, r14
    rcx = v9053;

    // 0x1428d3a7a: mov rdi, r13
    rdi = v7399;

    // 0x1428d3b03: sub r13, r8
    r13 = t152;

    // 0x1428d3b06: sub r13, rcx
    r13 = t153;

    // 0x1428d3b09: add r13, rax
    r13 = v9312;

    // 0x1428d3b0c: lea rax, [rcx + r8]
    rax = t154;

    // 0x1428d3b10: mov rdx, r11
    rdx = v9055;

    // 0x1428d3b16: mov r9, qword ptr [rbp - 0x20]
    r9 = v7008;

    // 0x1428d3b1e: add rax, r13
    rax = v9328;

    // 0x1428d3b21: sub rdx, r13
    rdx = v9332;

    // 0x1428d3b24: mov r8, qword ptr [rbp - 0x30]
    r8 = v7910;

    // 0x1428d3b2c: add rdx, rax
    rdx = v9346;

    // 0x1428d3b40: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4486;

    // 0x1428d3b47: mov rdx, rdi
    rdx = v9389;

    // 0x1428d3b4a: xor rdx, rax
    rdx = v9387;

    // 0x1428d3b51: mov rcx, rdx
    rcx = v9400;

    // 0x1428d3b58: mov rsi, rdx
    rsi = v9400;

    // 0x1428d3b73: mov rdx, rdi
    rdx = v9389;

    // 0x1428d3b76: xor rdx, rax
    rdx = v9440;

    // 0x1428d3b7d: mov rcx, rdx
    rcx = v9451;

    // 0x1428d3b80: mov rdi, rdx
    rdi = v9451;

    // 0x1428d3ba5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2794;

    // 0x1428d3bac: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4037;

    // 0x1428d3bb3: sub rax, rsi
    rax = v9509;

    // 0x1428d3bc5: sub rdx, rax
    rdx = v9523;

    // 0x1428d3bcd: add rdx, rax
    rdx = v9519;

    // 0x1428d3beb: sub rdi, rdx
    rdi = v9557;

    // 0x1428d3bee: add rax, rdi
    rax = v9547;

    // 0x1428d3bf5: add rax, rdx
    rax = v9537;

    // 0x1428d3c03: add rax, rcx
    rax = v9589;

    // 0x1428d3c06: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3407;

    // 0x1428d3c0d: sub rcx, rsi
    rcx = v9611;

    // 0x1428d3c13: mov r11b, byte ptr [rbp - 2]
    r11 = t155;

    // 0x1428d3c20: mov r15, qword ptr [rbp - 0x48]
    r15 = v7662;

    // 0x1428d3c24: or rdi, r15
    rdi = v9634;

    // 0x1428d3c27: imul rdi, rcx
    rdi = v9613;

    // 0x1428d3c2b: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3420;

    // 0x1428d3c32: sub rcx, rsi
    rcx = v9654;

    // 0x1428d3c35: or r14, r8
    r14 = v9057;

    // 0x1428d3c38: mov r12, r8
    r12 = v9362;

    // 0x1428d3c3b: or r14, r9
    r14 = v9664;

    // 0x1428d3c3e: imul r14, rcx
    r14 = v9656;

    // 0x1428d3c42: add rdi, rsi
    rdi = v9650;

    // 0x1428d3c45: add r14, rsi
    r14 = v9680;

    // 0x1428d3c5a: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v3433;

    // 0x1428d3c61: imul rsi, r14
    rsi = t156;

    // 0x1428d3c65: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8557;

    // 0x1428d3c7a: mov rcx, r10
    rcx = v9723;

    // 0x1428d3c81: add rcx, rsi
    rcx = v9717;

    // 0x1428d3c92: imul rdx, r14
    rdx = t157;

    // 0x1428d3c96: imul r14, r8
    r14 = t158;

    // 0x1428d3c9a: add rdx, r10
    rdx = v9749;

    // 0x1428d3c9d: add r14, r10
    r14 = v9753;

    // 0x1428d3ca4: add rcx, rdx
    rcx = v9735;

    // 0x1428d3ca7: sub r14, rdx
    r14 = v9765;

    // 0x1428d3cae: add r14, rcx
    r14 = v9777;

    // 0x1428d3cb1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3446;

    // 0x1428d3cb8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v8314;

    // 0x1428d3cbf: sub r12, rcx
    r12 = t159;

    // 0x1428d3cc2: imul r12, qword ptr [rbp - 0x170]
    r12 = v9809;

    // 0x1428d3cca: add r12, rcx
    r12 = t160;

    // 0x1428d3cd7: mov r10, qword ptr [rbp - 0x68]
    r10 = v4059;

    // 0x1428d3cde: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3459;

    // 0x1428d3ce5: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3381;

    // 0x1428d3cec: sub rdx, r13
    rdx = t161;

    // 0x1428d3cef: sub rdx, rcx
    rdx = t162;

    // 0x1428d3cfc: add rsi, rdx
    rsi = t163;

    // 0x1428d3cff: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6518;

    // 0x1428d3d06: or rdx, qword ptr [rbp - 0x190]
    rdx = t164;

    // 0x1428d3d10: or r11b, bl
    r11 = t165;

    // 0x1428d3d13: or rdx, qword ptr [rbp - 0x198]
    rdx = t166;

    // 0x1428d3d1a: setne dl
    rdx = t167;

    // 0x1428d3d1d: or dl, bl
    rdx = t168;

    // 0x1428d3d1f: and dl, r11b
    rdx = t169;

    // 0x1428d3d22: movzx edx, dl
    rdx = t170;

    // 0x1428d3d25: or rdx, qword ptr [rbp - 0x10]
    rdx = v9913;

    // 0x1428d3d29: or rdx, r9
    rdx = v9915;

    // 0x1428d3d2c: imul rdx, rsi
    rdx = t171;

    // 0x1428d3d3d: mov r8, r11
    r8 = v9935;

    // 0x1428d3d43: sub r8, rdx
    r8 = t172;

    // 0x1428d3d50: add r9, r8
    r9 = t173;

    // 0x1428d3d53: sub rsi, rdx
    rsi = t174;

    // 0x1428d3d56: add rdx, r13
    rdx = t175;

    // 0x1428d3d59: add rdx, rcx
    rdx = t176;

    // 0x1428d3d61: sub rsi, r9
    rsi = v9970;

    // 0x1428d3d64: add rdx, r9
    rdx = v9986;

    // 0x1428d3d75: add rdx, r15
    rdx = t177;

    // 0x1428d3d78: add rdx, rsi
    rdx = v10020;

    // 0x1428d3d8d: mov r8, qword ptr [rbp - 0x180]
    r8 = v6929;

    // 0x1428d3d94: or r8, qword ptr [rbp - 0x188]
    r8 = t178;

    // 0x1428d3d9d: or r8, qword ptr [rbp - 0x98]
    r8 = t179;

    // 0x1428d3da4: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v2673;

    // 0x1428d3dab: mov r9, qword ptr [rbp - 0x60]
    r9 = v7696;

    // 0x1428d3db2: mov r9, qword ptr [rbp - 0x78]
    r9 = v7932;

    // 0x1428d3dba: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8396;

    // 0x1428d3dc5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8503;

    // 0x1428d3dd3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8649;

    // 0x1428d3de1: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9368;

    // 0x1428d3dfd: mov rax, qword ptr [rbp - 0x18]
    rax = v9692;

    // 0x1428d3e1d: mov r12, r8
    r12 = v10091;

    // 0x1428d3e20: sete bl
    rbx = t180;

    // 0x1428d3e23: mov eax, dword ptr [rbp - 0xb0]
    rax = t181;

    // 0x1428d3e2f: mov edx, dword ptr [rbp - 0x118]
    rdx = t182;

    // 0x1428d3e35: and edx, dword ptr [rbp - 0x114]
    rdx = t183;

    // 0x1428d3e3d: mov rax, qword ptr [rbp - 0x108]
    rax = v3660;

    // 0x1428d3e44: or ebx, eax
    rbx = t184;

    // 0x1428d3e46: mov r14, qword ptr [rbp - 0x120]
    r14 = v6221;

    // 0x1428d3e54: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4854;

    // 0x1428d3e5d: mov rax, qword ptr [rbp - 0x140]
    rax = v4750;

    // 0x1428d3e70: mov rdi, rax
    rdi = v10331;

    // 0x1428d3e7a: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4374;

    // 0x1428d3e85: or rdx, rsi
    rdx = v10347;

    // 0x1428d3e88: add rax, qword ptr [rbp - 0x158]
    rax = v3485;

    // 0x1428d3ea7: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3498;

    // 0x1428d3eae: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v3840;

    // 0x1428d3eb5: sub rdx, rdi
    rdx = v10404;

    // 0x1428d3eb8: mov rax, rdx
    rax = v10408;

    // 0x1428d3ebb: mov rsi, rdx
    rsi = v10408;

    // 0x1428d3ebe: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3173;

    // 0x1428d3ec2: imul rax, rbx
    rax = v10416;

    // 0x1428d3ec6: add rdi, rax
    rdi = v10422;

    // 0x1428d3ec9: sub r13, rdi
    r13 = t185;

    // 0x1428d3ecc: add rcx, r13
    rcx = t186;

    // 0x1428d3ed4: add rax, rcx
    rax = v10422;

    // 0x1428d3ed7: sub rsi, rax
    rsi = t187;

    // 0x1428d3eda: add r13, r11
    r13 = t188;

    // 0x1428d3edd: mov r8, qword ptr [rbp - 0x10]
    r8 = v7094;

    // 0x1428d3ee5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7405;

    // 0x1428d3eec: sub rdx, rdi
    rdx = t189;

    // 0x1428d3eef: sub rdx, rsi
    rdx = v10486;

    // 0x1428d3ef2: sub rdx, rcx
    rdx = v10494;

    // 0x1428d3ef5: mov r10, qword ptr [rbp - 0x20]
    r10 = v7008;

    // 0x1428d3efd: sub r13, rsi
    r13 = v10470;

    // 0x1428d3f00: sub r13, rcx
    r13 = v10516;

    // 0x1428d3f03: sub r13, rdx
    r13 = v10524;

    // 0x1428d3f10: add rax, r13
    rax = t190;

    // 0x1428d3f18: add rcx, rdi
    rcx = v10426;

    // 0x1428d3f1b: add rcx, rsi
    rcx = v10554;

    // 0x1428d3f1e: add rcx, rdx
    rcx = v10562;

    // 0x1428d3f21: add rcx, rax
    rcx = v10570;

    // 0x1428d3f2c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v6099;

    // 0x1428d3f33: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6610;

    // 0x1428d3f3a: sub rdx, rcx
    rdx = t191;

    // 0x1428d3f47: add rax, rdx
    rax = t192;

    // 0x1428d3f4a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6949;

    // 0x1428d3f52: add rax, rcx
    rax = v10597;

    // 0x1428d3f66: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7568;

    // 0x1428d3f70: sub rdx, rcx
    rdx = v10649;

    // 0x1428d3f73: mov rsi, rdx
    rsi = v10657;

    // 0x1428d3f8a: add rax, rcx
    rax = v10677;

    // 0x1428d3f9a: mov r11, qword ptr [rbp - 0x48]
    r11 = v7662;

    // 0x1428d3fa2: add rcx, rdx
    rcx = v10695;

    // 0x1428d3fb7: mov rax, rbx
    rax = v10420;

    // 0x1428d3fba: imul rdx, rbx
    rdx = v10728;

    // 0x1428d3fd9: imul rax, rsi
    rax = v10750;

    // 0x1428d3fdd: sub rdx, rcx
    rdx = v10732;

    // 0x1428d3fe7: sub rdx, rsi
    rdx = v10756;

    // 0x1428d4002: sub rdx, rdi
    rdx = v10776;

    // 0x1428d4016: sub rdx, r8
    rdx = v10806;

    // 0x1428d402b: sub rdx, r9
    rdx = v10828;

    // 0x1428d4046: add rax, rcx
    rax = v10872;

    // 0x1428d4049: add rax, rsi
    rax = v10880;

    // 0x1428d404c: add rax, rdi
    rax = v10888;

    // 0x1428d404f: add rax, r8
    rax = v10896;

    // 0x1428d4052: add rax, r9
    rax = v10904;

    // 0x1428d4055: add rax, r10
    rax = v10912;

    // 0x1428d4070: pop rbp
    rbp = v2057;

    // 0x141bf7f04: mov rbp, rsp
    rbp = v10959;

    // 0x141bf7f0e: mov rax, qword ptr [r12]
    rax = v10093;

    // 0x141bf7f19: mov rax, qword ptr [r12 + 8]
    rax = v10106;

    // 0x141bf7f22: mov rax, qword ptr [r12 + 0x30]
    rax = v10119;

    // 0x141bf7f34: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141bf7f3c: mov r15, qword ptr [r12 + 0x198]
    r15 = v10709;

    // 0x141bf7f7c: mov rcx, rdx
    rcx = v11079;

    // 0x141bf7f7f: mov r11, rdx
    r11 = v11079;

    // 0x141bf7f95: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141bf7fa1: imul rdx, rdi
    rdx = v11103;

    // 0x141bf7fa5: mov r10, rdi
    r10 = v11077;

    // 0x141bf7fab: mov rdi, rsi
    rdi = v11033;

    // 0x141bf7fb1: mov rcx, qword ptr [r12 + 0x88]
    rcx = v10132;

    // 0x141bf7fc0: mov r9, qword ptr [r12 + 0xa8]
    r9 = v10145;

    // 0x141bf7fc8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v10158;

    // 0x141bf7fd7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9603;

    // 0x141bf7fe3: mov r8, qword ptr [r12 + 0xf8]
    r8 = v9684;

    // 0x141bf7ff2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v10193;

    // 0x141bf8001: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9797;

    // 0x141bf8010: mov rcx, qword ptr [r12 + 0x150]
    rcx = v9821;

    // 0x141bf801f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v10028;

    // 0x141bf802e: mov rcx, qword ptr [r12 + 0x168]
    rcx = v10366;

    // 0x141bf803d: mov rcx, qword ptr [r12 + 0x160]
    rcx = v10358;

    // 0x141bf804c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v10578;

    // 0x141bf8063: mov rax, r11
    rax = v11083;

    // 0x141bf8066: mov r14, r11
    r14 = v11083;

    // 0x141bf8069: sub rax, r8
    rax = t193;

    // 0x141bf806c: mov rcx, r10
    rcx = v11128;

    // 0x141bf806f: imul rcx, rax
    rcx = v11290;

    // 0x141bf8086: sub rax, rcx
    rax = t194;

    // 0x141bf8093: add rdx, rax
    rdx = t195;

    // 0x141bf8096: imul rdx, r10
    rdx = v11342;

    // 0x141bf809a: add rcx, r8
    rcx = t196;

    // 0x141bf809d: add rcx, rdx
    rcx = t197;

    // 0x141bf80c4: mov rax, r9
    rax = v11161;

    // 0x141bf811c: add rsi, rdx
    rsi = t198;

    // 0x141bf8126: mov r11, rdx
    r11 = v11478;

    // 0x141bf8130: imul rcx, r10
    rcx = v11440;

    // 0x141bf8134: mov r13, r10
    r13 = v11128;

    // 0x141bf8151: mov r8, rsi
    r8 = v11552;

    // 0x141bf8154: mov r10, r14
    r10 = v11288;

    // 0x141bf8157: mov rdx, r14
    rdx = v11288;

    // 0x141bf817a: mov r14, r8
    r14 = v11554;

    // 0x141bf817d: add rax, rsi
    rax = v11602;

    // 0x141bf818a: mov r8, r15
    r8 = v11035;

    // 0x141bf81c7: imul rsi, r13
    rsi = v11673;

    // 0x141bf81f3: mov rcx, r9
    rcx = v11161;

    // 0x141bf81fe: mov rsi, rax
    rsi = v11741;

    // 0x141bf8218: mov r13, r9
    r13 = v11161;

    // 0x141bf8222: mov r15, rbx
    r15 = v11770;

    // 0x141bf8236: add rdx, rdi
    rdx = v11804;

    // 0x141bf825b: mov rsi, rax
    rsi = v11741;

    // 0x141bf8275: add rdx, rdi
    rdx = v11868;

    // 0x141bf829a: mov rsi, rax
    rsi = v11741;

    // 0x141bf82b4: add rdx, rdi
    rdx = v11932;

    // 0x141bf82c4: mov rsi, rax
    rsi = v11741;

    // 0x141bf82de: add rbx, rdi
    rbx = v11981;

    // 0x141bf8300: mov rdx, rax
    rdx = v11741;

    // 0x141bf831a: add rbx, rsi
    rbx = v12045;

    // 0x141bf832e: mov rdx, rax
    rdx = v11741;

    // 0x141bf8348: add rbx, rsi
    rbx = v12105;

    // 0x141bf8370: add rdi, r11
    rdi = v11505;

    // 0x141bf83ac: mov rdi, qword ptr [rbp - 0x98]
    rdi = v11138;

    // 0x141bf83bc: sub rax, rdx
    rax = v12242;

    // 0x141bf83d6: add rsi, rdx
    rsi = v12279;

    // 0x141bf83dd: add rsi, rcx
    rsi = v12287;

    // 0x141bf83fe: mov rax, r15
    rax = v11787;

    // 0x141bf8407: imul rcx, qword ptr [rbp - 0x90]
    rcx = v12347;

    // 0x141bf840f: mov rax, r13
    rax = v11774;

    // 0x141bf8459: add rcx, rsi
    rcx = v12437;

    // 0x141bf8460: sub rdi, rsi
    rdi = v12429;

    // 0x141bf8470: mov rbx, rcx
    rbx = v12489;

    // 0x141bf84a8: add r10, rdx
    r10 = v11556;

    // 0x141bf84af: sub rcx, rdx
    rcx = v12546;

    // 0x141bf84bf: mov rsi, rax
    rsi = v12587;

    // 0x141bf84c7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11176;

    // 0x141bf84cb: mov r10, rdx
    r10 = v12599;

    // 0x141bf84df: mov rax, r13
    rax = v12624;

    // 0x141bf84ed: mov r9, rdi
    r9 = v12637;

    // 0x141bf84ff: add r9, rcx
    r9 = v12650;

    // 0x141bf8509: mov r12, r9
    r12 = v12665;

    // 0x141bf850c: add r9, rax
    r9 = v12630;

    // 0x141bf8561: mov rcx, rsi
    rcx = v12744;

    // 0x141bf85de: mov rax, qword ptr [rbp - 0x70]
    rax = v11176;

    // 0x141bf85f1: mov rdx, rsi
    rdx = v12744;

    // 0x141bf8668: mov r14, qword ptr [rbp - 0x68]
    r14 = v11626;

    // 0x141bf8679: mov r10, rcx
    r10 = v13239;

    // 0x141bf869a: mov rax, qword ptr [rbp - 0x70]
    rax = v11176;

    // 0x141bf869e: mov rsi, rax
    rsi = v13298;

    // 0x141bf86a1: xor rsi, rdx
    rsi = v13296;

    // 0x141bf86a8: mov rcx, rsi
    rcx = v13309;

    // 0x141bf86af: mov r9, rsi
    r9 = v13309;

    // 0x141bf86c3: mov r8, rax
    r8 = v13298;

    // 0x141bf86c6: mov rbx, rax
    rbx = v13298;

    // 0x141bf86c9: xor r8, rdi
    r8 = v13338;

    // 0x141bf86d0: mov rcx, r8
    rcx = v13351;

    // 0x141bf86d7: mov rax, r8
    rax = v13351;

    // 0x141bf86f9: mov rsi, rbx
    rsi = v13342;

    // 0x141bf86fc: xor rsi, rdx
    rsi = v13402;

    // 0x141bf8703: mov rcx, rsi
    rcx = v13413;

    // 0x141bf870a: mov rdi, rsi
    rdi = v13413;

    // 0x141bf8723: add r11, r10
    r11 = v13273;

    // 0x141bf8759: mov r8, rdx
    r8 = v13528;

    // 0x141bf876d: mov r9, rbx
    r9 = v13342;

    // 0x141bf8770: mov rsi, rbx
    rsi = v13342;

    // 0x141bf8773: xor rsi, rdx
    rsi = v13543;

    // 0x141bf877a: mov rcx, rsi
    rcx = v13556;

    // 0x141bf8781: mov rdi, rsi
    rdi = v13556;

    // 0x141bf87b2: mov rsi, r9
    rsi = v13545;

    // 0x141bf87b5: xor rsi, rdx
    rsi = v13619;

    // 0x141bf87bc: mov rcx, rsi
    rcx = v13630;

    // 0x141bf87c3: mov rdi, rsi
    rdi = v13630;

    // 0x141bf87f5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11989;

    // 0x141bf880b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12053;

    // 0x141bf8824: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12113;

    // 0x141bf883d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12299;

    // 0x141bf885a: mov r8, r13
    r8 = v13758;

    // 0x141bf885d: xor r8, rax
    r8 = v13771;

    // 0x141bf8864: mov rcx, r8
    rcx = v13782;

    // 0x141bf886b: mov rsi, r8
    rsi = v13782;

    // 0x141bf8872: shr rsi, cl
    rsi = v13797;

    // 0x141bf8886: mov r9, r13
    r9 = v13758;

    // 0x141bf8889: xor r9, r8
    r9 = v13822;

    // 0x141bf8890: mov rcx, r9
    rcx = v13833;

    // 0x141bf8897: mov rax, r9
    rax = v13833;

    // 0x141bf88b8: mov r10, rcx
    r10 = v13882;

    // 0x141bf88cc: mov r8, r13
    r8 = v13758;

    // 0x141bf88cf: xor r8, rsi
    r8 = v13902;

    // 0x141bf88d6: mov rcx, r8
    rcx = v13913;

    // 0x141bf88dd: mov r9, r8
    r9 = v13913;

    // 0x141bf8915: mov rdi, qword ptr [rbp - 0x90]
    rdi = v11128;

    // 0x141bf892c: sub rdx, r11
    rdx = v14026;

    // 0x141bf892f: imul rdx, rcx
    rdx = v14028;

    // 0x141bf8933: mov rcx, r10
    rcx = v13889;

    // 0x141bf8946: mov r8, r13
    r8 = v13758;

    // 0x141bf8949: xor r8, rsi
    r8 = v14051;

    // 0x141bf8950: mov rcx, r8
    rcx = v14062;

    // 0x141bf8957: mov r10, r8
    r10 = v14062;

    // 0x141bf8961: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12460;

    // 0x141bf8965: mov r9, qword ptr [rbp - 0x50]
    r9 = v12705;

    // 0x141bf899c: mov rbx, rsi
    rbx = v14148;

    // 0x141bf89ad: mov r8, r13
    r8 = v13758;

    // 0x141bf89b0: xor r8, rsi
    r8 = v14168;

    // 0x141bf89b7: mov rcx, r8
    rcx = v14179;

    // 0x141bf89be: mov rdi, r8
    rdi = v14179;

    // 0x141bf89d9: add rdx, r11
    rdx = v14036;

    // 0x141bf89dc: mov rax, rdi
    rax = v14219;

    // 0x141bf89f9: mov r10, r12
    r10 = v14095;

    // 0x141bf89fc: xor r10, rax
    r10 = v14265;

    // 0x141bf8a03: mov rcx, r10
    rcx = v14276;

    // 0x141bf8a0a: mov rsi, r10
    rsi = v14276;

    // 0x141bf8a18: add r8, rdx
    r8 = v14237;

    // 0x141bf8a2c: mov r10, r12
    r10 = v14095;

    // 0x141bf8a2f: xor r10, rdx
    r10 = v14328;

    // 0x141bf8a36: mov rcx, r10
    rcx = v14339;

    // 0x141bf8a3d: mov rax, r10
    rax = v14339;

    // 0x141bf8a5b: mov r10, r12
    r10 = v14095;

    // 0x141bf8a5e: xor r10, rdx
    r10 = v14386;

    // 0x141bf8a65: mov rcx, r10
    rcx = v14397;

    // 0x141bf8a6c: mov r11, r10
    r11 = v14397;

    // 0x141bf8a9a: mov rsi, r14
    rsi = v13248;

    // 0x141bf8aa7: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v11614;

    // 0x141bf8ac9: mov r14, r10
    r14 = v14511;

    // 0x141bf8adc: mov r10, r12
    r10 = v14095;

    // 0x141bf8adf: xor r10, rsi
    r10 = v14526;

    // 0x141bf8ae6: mov rcx, r10
    rcx = v14537;

    // 0x141bf8aed: mov rbx, r10
    rbx = v14537;

    // 0x141bf8b1f: mov r11, rsi
    r11 = v14607;

    // 0x141bf8b33: mov rsi, r12
    rsi = v14095;

    // 0x141bf8b36: xor rsi, rdx
    rsi = v14627;

    // 0x141bf8b3d: mov rcx, rsi
    rcx = v14638;

    // 0x141bf8b44: mov rdi, rsi
    rdi = v14638;

    // 0x141bf8b5f: mov rax, rdi
    rax = v14678;

    // 0x141bf8b6c: sub rax, r14
    rax = v14698;

    // 0x141bf8b8d: mov rax, r12
    rax = v14095;

    // 0x141bf8b90: xor rax, rdi
    rax = v14746;

    // 0x141bf8b97: mov rcx, rax
    rcx = v14757;

    // 0x141bf8b9e: mov rdx, rax
    rdx = v14757;

    // 0x141bf8bb5: mov rbx, r12
    rbx = v14095;

    // 0x141bf8bb8: xor r12, r10
    r12 = v14793;

    // 0x141bf8bbf: mov rcx, r12
    rcx = v14804;

    // 0x141bf8bc6: mov rsi, r12
    rsi = v14804;

    // 0x141bf8bdf: mov rax, qword ptr [rbp - 0x68]
    rax = v11626;

    // 0x141bf8be5: mov r9, qword ptr [rbp - 0x88]
    r9 = v12213;

    // 0x141bf8bf3: add rdi, r8
    rdi = v14309;

    // 0x141bf8c30: mov rax, rbx
    rax = v14795;

    // 0x141bf8c33: xor rax, rdx
    rax = v14925;

    // 0x141bf8c3a: mov rcx, rax
    rcx = v14936;

    // 0x141bf8c41: mov r12, rax
    r12 = v14936;

    // 0x141bf8c48: shr r12, cl
    r12 = v14951;

    // 0x141bf8c79: mov r12, rbx
    r12 = v14795;

    // 0x141bf8c80: xor r12, r8
    r12 = v15011;

    // 0x141bf8c87: mov rcx, r12
    rcx = v15033;

    // 0x141bf8c8e: mov rdx, r12
    rdx = v15033;

    // 0x141bf8ccd: mov rdx, rbx
    rdx = v14795;

    // 0x141bf8cd0: xor rdx, r8
    rdx = v15122;

    // 0x141bf8cd7: mov rcx, rdx
    rcx = v15133;

    // 0x141bf8cde: mov rax, rdx
    rax = v15133;

    // 0x141bf8ce8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12558;

    // 0x141bf8cec: mov r12, qword ptr [rbp - 0x30]
    r12 = v12720;

    // 0x141bf8cf0: mov r11, qword ptr [rbp - 0xf8]
    r11 = v13457;

    // 0x141bf8d0c: sub rax, qword ptr [rbp - 0xd8]
    rax = v15197;

    // 0x141bf8d13: sub rax, r15
    rax = v15205;

    // 0x141bf8d16: sub rax, r10
    rax = v15213;

    // 0x141bf8d2d: add rdi, r10
    rdi = v15239;

    // 0x141bf8d48: mov r15, rdx
    r15 = v15267;

    // 0x141bf8d4b: add rax, rcx
    rax = v15257;

    // 0x141bf8d52: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11020;

    // 0x141bf8d56: mov r8, qword ptr [rbp - 0x28]
    r8 = v10994;

    // 0x141bf8d5a: sub r8, rdi
    r8 = t199;

    // 0x141bf8d5d: mov rax, qword ptr [rbp - 0x50]
    rax = v14148;

    // 0x141bf8d61: or rax, qword ptr [rbp - 0x10]
    rax = v14008;

    // 0x141bf8d69: or rax, qword ptr [rbp - 0x60]
    rax = v15313;

    // 0x141bf8d6d: imul rax, r8
    rax = v15303;

    // 0x141bf8d71: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11626;

    // 0x141bf8d7b: mov rdx, r13
    rdx = v13758;

    // 0x141bf8d81: mov r9, qword ptr [rbp - 0xb0]
    r9 = v14607;

    // 0x141bf8d88: mov r14, r9
    r14 = v15368;

    // 0x141bf8d8b: mov r11, qword ptr [rbp - 0x18]
    r11 = v14498;

    // 0x141bf8d8f: or r14, r11
    r14 = v15372;

    // 0x141bf8d92: lea rcx, [rax + rdi]
    rcx = t200;

    // 0x141bf8d96: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14795;

    // 0x141bf8d9a: sub rsi, rcx
    rsi = t201;

    // 0x141bf8da1: sub rdx, rcx
    rdx = t201;

    // 0x141bf8da4: add rcx, rsi
    rcx = v15381;

    // 0x141bf8da7: sub rdx, rsi
    rdx = v15397;

    // 0x141bf8daa: add rsi, rax
    rsi = v15338;

    // 0x141bf8dad: mov rax, r8
    rax = v15303;

    // 0x141bf8db0: sub rax, rsi
    rax = t202;

    // 0x141bf8db3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14885;

    // 0x141bf8dbb: add rcx, rdx
    rcx = v15405;

    // 0x141bf8dbe: sub rax, rdx
    rax = v15431;

    // 0x141bf8dc5: add rax, rcx
    rax = v15445;

    // 0x141bf8dc8: mov rcx, rax
    rcx = v15465;

    // 0x141bf8dcb: mov r12, qword ptr [rbp - 0xe0]
    r12 = v14124;

    // 0x141bf8dd9: mov rax, qword ptr [rbp - 0xc0]
    rax = v11228;

    // 0x141bf8de0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11007;

    // 0x141bf8de4: sub rdx, rax
    rdx = t203;

    // 0x141bf8dea: mov r8b, byte ptr [rbp - 2]
    r8 = t204;

    // 0x141bf8dfd: or r10, r15
    r10 = v15509;

    // 0x141bf8e00: imul rdx, r10
    rdx = v15488;

    // 0x141bf8e04: add rdx, rax
    rdx = t205;

    // 0x141bf8e07: mov rax, rdi
    rax = v15299;

    // 0x141bf8e0a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v13724;

    // 0x141bf8e11: sub rax, rdi
    rax = v15546;

    // 0x141bf8e14: mov rbx, r15
    rbx = v15278;

    // 0x141bf8e17: or rbx, rsi
    rbx = v15439;

    // 0x141bf8e1e: or rbx, r9
    rbx = v15368;

    // 0x141bf8e25: mov rsi, rbx
    rsi = v15578;

    // 0x141bf8e28: or rsi, r11
    rsi = v15372;

    // 0x141bf8e2b: mov r9, rsi
    r9 = v15598;

    // 0x141bf8e35: or r8b, bl
    r8 = t204;

    // 0x141bf8e3f: mov r12, qword ptr [rbp - 0x130]
    r12 = v10239;

    // 0x141bf8e46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15280;

    // 0x141bf8e58: setne dl
    rdx = t206;

    // 0x141bf8e5b: or dl, bl
    rdx = t206;

    // 0x141bf8e5d: and dl, r8b
    rdx = t207;

    // 0x141bf8e63: mov r11, r9
    r11 = v15605;

    // 0x141bf8e66: or r11, rdx
    r11 = v15687;

    // 0x141bf8e6d: add rax, rdi
    rax = v15548;

    // 0x141bf8e75: or r14, rdx
    r14 = v15687;

    // 0x141bf8e78: mov rdx, r13
    rdx = v13758;

    // 0x141bf8e7b: mov r9, qword ptr [rbp - 0x170]
    r9 = v11148;

    // 0x141bf8e82: or rdx, r9
    rdx = v15730;

    // 0x141bf8e85: lea r8, [r9 + r13]
    r8 = v15730;

    // 0x141bf8e89: mov rdi, r8
    rdi = v15739;

    // 0x141bf8e8f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v11111;

    // 0x141bf8e96: sub rsi, r13
    rsi = v15751;

    // 0x141bf8e9d: add rsi, r13
    rsi = v13758;

    // 0x141bf8ea0: mov rdx, r9
    rdx = v15730;

    // 0x141bf8ea3: sub rdx, qword ptr [rbp - 0x58]
    rdx = v15773;

    // 0x141bf8eb5: mov rbx, r13
    rbx = v13758;

    // 0x141bf8ebb: and rdi, rcx
    rdi = t208;

    // 0x141bf8ebe: shr r9, 0x27
    r9 = t209;

    // 0x141bf8ec9: or eax, r9d
    rax = t210;

    // 0x141bf8ecf: adc r13d, r9d
    r13 = t211;

    // 0x141bf8ed8: sbb r13d, eax
    r13 = t212;

    // 0x141bf8ee0: shl r13, 0x27
    r13 = t213;

    // 0x141bf8ee4: or r13, r8
    r13 = v15881;

    // 0x141bf8ee7: mov rax, qword ptr [rbp - 0x180]
    rax = v11163;

    // 0x141bf8eee: sub rax, r13
    rax = t214;

    // 0x141bf8ef1: imul rax, r10
    rax = v15897;

    // 0x141bf8ef5: add rax, r13
    rax = t215;

    // 0x141bf8ef8: mov rcx, rax
    rcx = v15909;

    // 0x141bf8efb: mov rax, qword ptr [rbp - 0x58]
    rax = v13707;

    // 0x141bf8eff: sub r13, rax
    r13 = v15888;

    // 0x141bf8f02: add rax, r14
    rax = v15783;

    // 0x141bf8f05: sub r13, r14
    r13 = v15921;

    // 0x141bf8f08: sub rdx, r14
    rdx = v15775;

    // 0x141bf8f10: add rax, r13
    rax = v15953;

    // 0x141bf8f13: sub rdx, r13
    rdx = v15945;

    // 0x141bf8f1b: add rdx, rax
    rdx = v15957;

    // 0x141bf8f3f: add rax, qword ptr [rbp - 0x148]
    rax = v11787;

    // 0x141bf8f56: mov rdx, qword ptr [rbp - 0x190]
    rdx = v11215;

    // 0x141bf8f5d: imul eax, edx, 0x43684ec9
    rax = t216;

    // 0x141bf8f63: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11176;

    // 0x141bf8f67: sub rax, rdi
    rax = v16046;

    // 0x141bf8f6a: mov r8, qword ptr [rbp - 0x28]
    r8 = v15313;

    // 0x141bf8f6e: imul rax, r8
    rax = v16052;

    // 0x141bf8f72: mov rcx, qword ptr [rbp - 0x120]
    rcx = v13239;

    // 0x141bf8f79: sub rcx, rdi
    rcx = v16066;

    // 0x141bf8f7c: sub rcx, rax
    rcx = t217;

    // 0x141bf8f7f: mov r9, qword ptr [rbp - 0x18]
    r9 = v14498;

    // 0x141bf8f87: add rcx, rax
    rcx = v16062;

    // 0x141bf8f8a: lea rax, [rcx + rdi]
    rax = v16090;

    // 0x141bf8f8e: neg rcx
    rcx = t218;

    // 0x141bf8f96: add rcx, rax
    rcx = v16098;

    // 0x141bf8fa1: mov rax, qword ptr [rbp - 0x188]
    rax = v11189;

    // 0x141bf8fa8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v13741;

    // 0x141bf8faf: sub rax, rcx
    rax = v16131;

    // 0x141bf8fb6: add rax, rcx
    rax = v16133;

    // 0x141bf8fc1: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v11241;

    // 0x141bf8fc8: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v11202;

    // 0x141bf8fcf: sub rsi, rcx
    rsi = t219;

    // 0x141bf8fd2: mov rax, qword ptr [rbp - 0x10]
    rax = v14008;

    // 0x141bf8fd6: or rax, r9
    rax = v16178;

    // 0x141bf8fdd: mov r14, qword ptr [rbp - 0x50]
    r14 = v14148;

    // 0x141bf8fe1: or rax, r14
    rax = v16180;

    // 0x141bf8fe4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v14607;

    // 0x141bf8feb: or rax, r13
    rax = v16200;

    // 0x141bf8fee: or rax, qword ptr [rbp - 0x38]
    rax = v16209;

    // 0x141bf8ff2: imul rax, rsi
    rax = v16170;

    // 0x141bf8ff6: add rax, rcx
    rax = t220;

    // 0x141bf9001: mov rsi, qword ptr [rbp - 0x160]
    rsi = v11886;

    // 0x141bf9008: sub rsi, rdi
    rsi = v16246;

    // 0x141bf900f: sub rdx, rdi
    rdx = v16043;

    // 0x141bf9016: sub rdx, rsi
    rdx = v16260;

    // 0x141bf9019: mov rsi, qword ptr [rbp - 0x80]
    rsi = v15598;

    // 0x141bf9021: add rdx, rax
    rdx = v16268;

    // 0x141bf902c: mov rax, qword ptr [rbp - 0xc0]
    rax = v11228;

    // 0x141bf9033: mov rdx, qword ptr [rbp - 0x168]
    rdx = v11822;

    // 0x141bf903a: sub rax, rdx
    rax = v16303;

    // 0x141bf9041: add rax, rdx
    rax = v16305;

    // 0x141bf904c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v12163;

    // 0x141bf9053: imul rdx, r8
    rdx = v16338;

    // 0x141bf9057: mov r11, qword ptr [rbp - 0x158]
    r11 = v11478;

    // 0x141bf905e: mov rax, rcx
    rax = v16166;

    // 0x141bf9061: add rax, r11
    rax = t221;

    // 0x141bf9064: sub rax, rdx
    rax = t222;

    // 0x141bf907f: add rdx, rax
    rdx = v16364;

    // 0x141bf9094: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v11267;

    // 0x141bf909b: sub r9, rsi
    r9 = v16409;

    // 0x141bf90a3: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v11254;

    // 0x141bf90ad: mov rax, qword ptr [rbp - 0x90]
    rax = v11128;

    // 0x141bf90b4: mov r10, qword ptr [rbp - 0x88]
    r10 = v12213;

    // 0x141bf90c4: mov rdx, rax
    rdx = v16442;

    // 0x141bf90d3: mov rbx, qword ptr [rbp - 0x128]
    rbx = v13528;

    // 0x141bf90df: mov r15, qword ptr [rbp - 0x68]
    r15 = v11626;

    // 0x141bf90e8: mov rdx, rbx
    rdx = v16482;

    // 0x141bf9102: mov rax, rdx
    rax = v16489;

    // 0x141bf910d: imul r8, rax
    r8 = v16423;

    // 0x141bf9114: add rdx, r8
    rdx = v16541;

    // 0x141bf9117: add rax, rsi
    rax = v16407;

    // 0x141bf912d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v13982;

    // 0x141bf9131: mov rsi, qword ptr [rbp - 0x10]
    rsi = v16180;

    // 0x141bf9135: or rsi, rdi
    rsi = v16598;

    // 0x141bf9138: or rsi, r14
    rsi = v16600;

    // 0x141bf913b: or rsi, r13
    rsi = v16607;

    // 0x141bf913e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v11486;

    // 0x141bf9145: imul rsi, rax
    rsi = v16621;

    // 0x141bf9149: mov rdx, r11
    rdx = v16344;

    // 0x141bf914c: mov r9, qword ptr [rbp - 0x48]
    r9 = v14795;

    // 0x141bf9150: add rdx, r9
    rdx = v16627;

    // 0x141bf9153: sub rdx, rsi
    rdx = t223;

    // 0x141bf915b: sub rax, rsi
    rax = t224;

    // 0x141bf915e: sub rax, rdx
    rax = v16651;

    // 0x141bf9166: add rsi, rcx
    rsi = t225;

    // 0x141bf9169: add rsi, rdx
    rsi = v16671;

    // 0x141bf916c: add rsi, rax
    rsi = v16679;

    // 0x141bf9177: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10981;

    // 0x141bf917e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v13476;

    // 0x141bf9199: mov r9, qword ptr [rbp - 0x108]
    r9 = v14678;

    // 0x141bf91a3: mov r11, qword ptr [rbp - 0x28]
    r11 = v15313;

    // 0x141bf91a7: imul rcx, r11
    rcx = v16722;

    // 0x141bf91cf: add rax, rdx
    rax = v16782;

    // 0x141bf9211: mov rdx, rsi
    rdx = v16706;

    // 0x141bf9214: mov r9, qword ptr [rbp - 0x98]
    r9 = v11138;

    // 0x141bf922b: add rcx, rax
    rcx = v16863;

    // 0x141bf925c: add rcx, rdx
    rcx = v16902;

    // 0x141bf925f: imul rcx, r11
    rcx = v16904;

    // 0x141bf9278: sub rdx, rsi
    rdx = v16916;

    // 0x141bf928c: sub rdx, rdi
    rdx = v16938;

    // 0x141bf92a1: add rax, r9
    rax = v16851;

    // 0x141bf92a7: add rax, rsi
    rax = v16990;

    // 0x141bf92aa: add rax, rdi
    rax = v16998;

    // 0x141bf92ad: add rax, r8
    rax = v17006;

    // 0x141bf92c8: pop rbp
    rbp = v10954;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v16816;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v16871;

    // 0x14038d65a: mov rsp, r12
    rsp = v15634;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t226;
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;
    zmm0 = t231;

    // 0x14038d691: mov r12, rsp
    r12 = v17856;

    // 0x141c3ca87: mov rbp, rsp
    rbp = v17948;

    // 0x141c3ca99: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v17909;

    // 0x141c3caf7: mov rbx, r8
    rbx = v18051;

    // 0x141c3cb14: mov r11, rsi
    r11 = v18030;

    // 0x141c3cb21: mov rcx, rsi
    rcx = v18093;

    // 0x141c3cb24: mov r9, rsi
    r9 = v18093;

    // 0x141c3cb3a: imul rsi, rax
    rsi = v18117;

    // 0x141c3cb55: mov rcx, r9
    rcx = v18097;

    // 0x141c3cb6f: imul rsi, rax
    rsi = v18196;

    // 0x141c3cb76: mov r8, rdi
    r8 = v18032;

    // 0x141c3cb88: mov rdi, r9
    rdi = v18097;

    // 0x141c3cb8b: mov rcx, r9
    rcx = v18097;

    // 0x141c3cb8e: sub rcx, r10
    rcx = v18241;

    // 0x141c3cb95: mov rsi, rax
    rsi = v18091;

    // 0x141c3cb98: imul rsi, rcx
    rsi = v18243;

    // 0x141c3cbbd: imul rsi, rax
    rsi = v18298;

    // 0x141c3cbc1: add r9, r10
    r9 = v18281;

    // 0x141c3cbdb: mov rsi, rax
    rsi = v18346;

    // 0x141c3cbe8: mov r10, rdi
    r10 = v18239;

    // 0x141c3cc26: add r10, rax
    r10 = v18375;

    // 0x141c3cc29: mov rcx, r8
    rcx = v18216;

    // 0x141c3cc2c: mov r9, r8
    r9 = v18216;

    // 0x141c3cc5a: mov r8, qword ptr [r12 + 0x30]
    r8 = v15538;

    // 0x141c3cc5f: add r8, rcx
    r8 = t232;

    // 0x141c3cc69: add rcx, qword ptr [r12 + 0x120]
    rcx = v18488;

    // 0x141c3cc8c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v16687;

    // 0x141c3cc94: add rcx, r8
    rcx = t233;

    // 0x141c3ccb8: add r10, rdi
    r10 = v18427;

    // 0x141c3cce3: mov r10, rsi
    r10 = v18667;

    // 0x141c3ccfa: sub rcx, rax
    rcx = v18691;

    // 0x141c3ccfd: sub rcx, rdi
    rcx = v18699;

    // 0x141c3cd0d: mov rsi, rax
    rsi = v18717;

    // 0x141c3cd10: mov rdx, qword ptr [r12 + 0xf0]
    rdx = t234;

    // 0x141c3cd1f: mov rax, rdx
    rax = v18727;

    // 0x141c3cd22: shr rax, 0x28
    rax = t235;

    // 0x141c3cd30: imul rcx, rax
    rcx = t236;

    // 0x141c3cd3e: and rax, rdx
    rax = t237;

    // 0x141c3cd4b: imul r8, rax
    r8 = t238;

    // 0x141c3cd4f: add r8, rcx
    r8 = t239;

    // 0x141c3cd77: lea rdi, [rcx + rdx]
    rdi = t240;

    // 0x141c3cd7f: mov eax, r8d
    rax = t241;

    // 0x141c3cd82: and eax, 0x1099fd7
    rax = t242;

    // 0x141c3cd87: add eax, eax
    rax = t243;

    // 0x141c3cd8f: lea edx, [r8 + r14]
    rdx = t244;

    // 0x141c3cd99: and edx, r11d
    rdx = t245;

    // 0x141c3cd9c: neg eax
    rax = t246;

    // 0x141c3cd9e: lea r10d, [r8 + rax]
    r10 = t247;

    // 0x141c3cda2: add r10d, 0x9099fd7
    r10 = t248;

    // 0x141c3cda9: and r10d, r11d
    r10 = t249;

    // 0x141c3cdac: mov r13, r8
    r13 = v18770;

    // 0x141c3cdaf: shr r13, 0x1c
    r13 = t250;

    // 0x141c3cdba: mov r12, r8
    r12 = v18770;

    // 0x141c3cdbd: shr r12, 0x1b
    r12 = t251;

    // 0x141c3cdc1: and r12d, 0xea90871
    r12 = t252;

    // 0x141c3cdcd: setb bl
    rbx = t253;

    // 0x141c3cdd6: seta r14b
    r14 = t254;

    // 0x141c3cdda: add r13d, ebx
    r13 = t255;

    // 0x141c3cde3: lea edx, [r9 + r13]
    rdx = t256;

    // 0x141c3cde7: mov eax, edx
    rax = t256;

    // 0x141c3cde9: and eax, r11d
    rax = t257;

    // 0x141c3cdec: sub edx, r12d
    rdx = t258;

    // 0x141c3cdef: sub edx, r14d
    rdx = t259;

    // 0x141c3cdf2: and r11d, edx
    r11 = t260;

    // 0x141c3cdf5: shl rdx, 0x1c
    rdx = t261;

    // 0x141c3cdf9: or r10, rdx
    r10 = t262;

    // 0x141c3cdfc: mov rdx, r8
    rdx = v18770;

    // 0x141c3cdff: shr rdx, 0x38
    rdx = t263;

    // 0x141c3ce03: shr r8, 0x37
    r8 = t264;

    // 0x141c3ce07: and r8b, 0x1f
    r8 = t265;

    // 0x141c3ce0e: setb r9b
    r9 = t266;

    // 0x141c3ce19: sete r13b
    r13 = t267;

    // 0x141c3ce1d: and bl, r13b
    rbx = t268;

    // 0x141c3ce20: or bl, r9b
    rbx = t269;

    // 0x141c3ce26: seta al
    rax = t270;

    // 0x141c3ce29: add r12d, r14d
    r12 = t271;

    // 0x141c3ce2c: neg r12d
    r12 = t272;

    // 0x141c3ce36: sete r9b
    r9 = t273;

    // 0x141c3ce3a: and r14b, r9b
    r14 = t274;

    // 0x141c3ce3d: or r14b, al
    r14 = t275;

    // 0x141c3ce40: add r14b, r8b
    r14 = t276;

    // 0x141c3ce43: add bl, dl
    rbx = t277;

    // 0x141c3ce45: sub bl, r14b
    rbx = t278;

    // 0x141c3ce52: and rdx, r10
    rdx = t279;

    // 0x141c3ce55: add bl, 0xf
    rbx = t280;

    // 0x141c3ce58: movzx eax, bl
    rax = t281;

    // 0x141c3ce5b: shl rax, 0x38
    rax = t282;

    // 0x141c3ce5f: or rdx, rax
    rdx = t283;

    // 0x141c3ce69: sub rcx, rdi
    rcx = v18812;

    // 0x141c3ce6c: add rdi, rsi
    rdi = v18802;

    // 0x141c3ce7c: add rcx, rdx
    rcx = t284;

    // 0x141c3ce7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18667;

    // 0x141c3ce87: add rax, rcx
    rax = v19220;

    // 0x141c3ce9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18167;

    // 0x141c3ceaf: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v18000;

    // 0x141c3ceb6: or rdx, rsi
    rdx = v19290;

    // 0x141c3ceb9: imul rdx, rax
    rdx = v19282;

    // 0x141c3cecb: mov r8, qword ptr [rbp - 0x68]
    r8 = v18237;

    // 0x141c3cecf: mov rdi, r8
    rdi = v19313;

    // 0x141c3ced2: xor rdi, rax
    rdi = v19311;

    // 0x141c3ced9: mov rcx, rdi
    rcx = v19324;

    // 0x141c3cee0: mov rsi, rdi
    rsi = v19324;

    // 0x141c3cf05: mov rdi, r8
    rdi = v19313;

    // 0x141c3cf08: mov r9, r8
    r9 = v19313;

    // 0x141c3cf0b: xor rdi, rax
    rdi = v19383;

    // 0x141c3cf12: mov rcx, rdi
    rcx = v19396;

    // 0x141c3cf19: mov rdx, rdi
    rdx = v19396;

    // 0x141c3cf44: xor r8, rdi
    r8 = v19453;

    // 0x141c3cf4b: mov rcx, r8
    rcx = v19462;

    // 0x141c3cf52: mov rsi, r8
    rsi = v19462;

    // 0x141c3cf70: mov r8, r9
    r8 = v19387;

    // 0x141c3cf73: mov r10, r9
    r10 = v19387;

    // 0x141c3cf76: xor r8, rdi
    r8 = v19509;

    // 0x141c3cf7d: mov rcx, r8
    rcx = v19522;

    // 0x141c3cf84: mov r9, r8
    r9 = v19522;

    // 0x141c3cfd1: mov r8, r10
    r8 = v19513;

    // 0x141c3cfd4: xor r8, rdi
    r8 = v19624;

    // 0x141c3cfdb: mov rcx, r8
    rcx = v19635;

    // 0x141c3cfe2: mov r9, r8
    r9 = v19635;

    // 0x141c3d011: mov r11, qword ptr [rbp - 0x88]
    r11 = v17865;

    // 0x141c3d026: mov rsi, r14
    rsi = v19714;

    // 0x141c3d029: xor rsi, rdx
    rsi = v19716;

    // 0x141c3d030: mov rcx, rsi
    rcx = v19727;

    // 0x141c3d037: mov rax, rsi
    rax = v19727;

    // 0x141c3d04e: mov rdi, r14
    rdi = v19714;

    // 0x141c3d051: xor rdi, rsi
    rdi = v19763;

    // 0x141c3d058: mov rcx, rdi
    rcx = v19774;

    // 0x141c3d05f: mov r9, rdi
    r9 = v19774;

    // 0x141c3d080: mov r12, r15
    r12 = v17972;

    // 0x141c3d083: mov r10, qword ptr [rbp - 0x20]
    r10 = v18051;

    // 0x141c3d09b: sub rdx, r8
    rdx = v19855;

    // 0x141c3d0c7: mov r9, r14
    r9 = v19714;

    // 0x141c3d0ca: xor r9, rsi
    r9 = v19897;

    // 0x141c3d0d1: mov rcx, r9
    rcx = v19908;

    // 0x141c3d0d8: mov r13, r9
    r13 = v19908;

    // 0x141c3d0e2: mov rcx, r11
    rcx = v19712;

    // 0x141c3d0e5: mov r11, qword ptr [r11]
    r11 = v17888;

    // 0x141c3d0ec: mov r11, qword ptr [rcx + 8]
    r11 = v15473;

    // 0x141c3d0fb: mov r11, qword ptr [rcx + 0x100]
    r11 = v16227;

    // 0x141c3d13d: mov r11, qword ptr [rbp - 0x98]
    r11 = v18727;

    // 0x141c3d144: mov r15, qword ptr [rbp - 0x18]
    r15 = v18137;

    // 0x141c3d171: mov r9, r14
    r9 = v19714;

    // 0x141c3d174: xor r9, rsi
    r9 = v20067;

    // 0x141c3d17b: mov rcx, r9
    rcx = v20078;

    // 0x141c3d182: mov r13, r9
    r13 = v20078;

    // 0x141c3d196: mov r11, qword ptr [rbp - 0x38]
    r11 = v18218;

    // 0x141c3d19a: movdqu xmm0, xmmword ptr [rcx + r11]
    zmm0 = t285;

    // 0x141c3d1cc: mov r9, rcx
    r9 = v20163;

    // 0x141c3d1dd: xor r14, rsi
    r14 = v20183;

    // 0x141c3d1e4: mov rcx, r14
    rcx = v20192;

    // 0x141c3d1eb: mov rdi, r14
    rdi = v20192;

    // 0x141c3d1ff: add rdx, r8
    rdx = v19708;

    // 0x141c3d202: sub rdi, rdx
    rdi = v20232;

    // 0x141c3d216: mov rdi, rax
    rdi = v20265;

    // 0x141c3d223: mov rsi, rbx
    rsi = v19965;

    // 0x141c3d226: xor rsi, rax
    rsi = v20271;

    // 0x141c3d22d: mov rcx, rsi
    rcx = v20282;

    // 0x141c3d234: mov r14, rsi
    r14 = v20282;

    // 0x141c3d23e: add rdi, rdx
    rdi = v20239;

    // 0x141c3d241: mov r8, rdi
    r8 = v20311;

    // 0x141c3d255: mov rdx, rbx
    rdx = v19965;

    // 0x141c3d258: xor rdx, rax
    rdx = v20332;

    // 0x141c3d25f: mov rcx, rdx
    rcx = v20343;

    // 0x141c3d266: mov rsi, rdx
    rsi = v20343;

    // 0x141c3d291: mov rdi, rbx
    rdi = v19965;

    // 0x141c3d294: xor rdi, rsi
    rdi = v20399;

    // 0x141c3d29b: mov rcx, rdi
    rcx = v20410;

    // 0x141c3d2a2: mov rdx, rdi
    rdx = v20410;

    // 0x141c3d2c0: mov rdi, rbx
    rdi = v19965;

    // 0x141c3d2c3: xor rdi, rsi
    rdi = v20457;

    // 0x141c3d2ca: mov rcx, rdi
    rcx = v20468;

    // 0x141c3d2d1: mov r9, rdi
    r9 = v20468;

    // 0x141c3d302: mov r9, qword ptr [rbp - 0x80]
    r9 = v18089;

    // 0x141c3d31a: sub rdi, r8
    rdi = v20562;

    // 0x141c3d33c: mov rdx, rbx
    rdx = v19965;

    // 0x141c3d33f: xor rdx, rax
    rdx = v20605;

    // 0x141c3d346: mov rcx, rdx
    rcx = v20616;

    // 0x141c3d34d: mov rsi, rdx
    rsi = v20616;

    // 0x141c3d368: mov rax, rsi
    rax = v20656;

    // 0x141c3d36b: sub rax, r8
    rax = v20674;

    // 0x141c3d375: sub rax, rdi
    rax = v20676;

    // 0x141c3d38f: mov rsi, rbx
    rsi = v19965;

    // 0x141c3d392: xor rsi, rdx
    rsi = v20713;

    // 0x141c3d399: mov rcx, rsi
    rcx = v20724;

    // 0x141c3d3a0: mov r15, rsi
    r15 = v20724;

    // 0x141c3d3a7: shr r15, cl
    r15 = v20739;

    // 0x141c3d3b4: mov r11, rbx
    r11 = v19965;

    // 0x141c3d3b7: xor r11, r13
    r11 = v20753;

    // 0x141c3d3be: mov rcx, r11
    rcx = v20764;

    // 0x141c3d3c5: mov rax, r11
    rax = v20764;

    // 0x141c3d3eb: mov rcx, qword ptr [rbp - 0x48]
    rcx = v18667;

    // 0x141c3d3f6: add rdx, r8
    rdx = v20319;

    // 0x141c3d403: sub rsi, rdx
    rsi = v20856;

    // 0x141c3d421: mov rcx, qword ptr [rbp - 0x28]
    rcx = v18264;

    // 0x141c3d425: mov r10, qword ptr [rbp - 0x68]
    r10 = v18237;

    // 0x141c3d43d: mov r15, rbx
    r15 = v19965;

    // 0x141c3d440: mov r8, rbx
    r8 = v19965;

    // 0x141c3d443: xor r15, r11
    r15 = v20927;

    // 0x141c3d44a: mov rcx, r15
    rcx = v20940;

    // 0x141c3d451: mov r13, r15
    r13 = v20940;

    // 0x141c3d465: mov r10, qword ptr [rbp - 0x30]
    r10 = v18318;

    // 0x141c3d471: mov rcx, qword ptr [rbp - 0x60]
    rcx = v18617;

    // 0x141c3d475: mov r10, qword ptr [rbp - 0x58]
    r10 = v18778;

    // 0x141c3d479: mov r12, qword ptr [rbp - 0x50]
    r12 = v19242;

    // 0x141c3d4aa: mov r15, rbx
    r15 = v19965;

    // 0x141c3d4ad: xor r15, r11
    r15 = v21033;

    // 0x141c3d4b4: mov rcx, r15
    rcx = v21044;

    // 0x141c3d4bb: mov r13, r15
    r13 = v21044;

    // 0x141c3d4cf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v19353;

    // 0x141c3d505: mov r11, r8
    r11 = v20931;

    // 0x141c3d508: xor r11, r10
    r11 = v21117;

    // 0x141c3d50f: mov rcx, r11
    rcx = v21128;

    // 0x141c3d516: mov r13, r11
    r13 = v21128;

    // 0x141c3d52a: sub r13, qword ptr [rbp - 0xa8]
    r13 = v21168;

    // 0x141c3d531: sub r13, rdi
    r13 = v21175;

    // 0x141c3d534: sub r13, r14
    r13 = v21183;

    // 0x141c3d537: sub r13, rsi
    r13 = v21191;

    // 0x141c3d547: add rdx, qword ptr [rbp - 0x40]
    rdx = v19939;

    // 0x141c3d54b: add rdx, rsi
    rdx = v21217;

    // 0x141c3d56e: add rsi, rax
    rsi = v21235;

    // 0x141c3d575: mov rsi, qword ptr [rbp - 0x70]
    rsi = v18216;

    // 0x141c3d579: sub rsi, r8
    rsi = v21289;

    // 0x141c3d59f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v19952;

    // 0x141c3d5a6: sub r15, r8
    r15 = v21343;

    // 0x141c3d5a9: mov rax, r8
    rax = v20931;

    // 0x141c3d5ba: mov r12, qword ptr [rbp - 0x18]
    r12 = v20866;

    // 0x141c3d5be: mov rdi, r12
    rdi = v21377;

    // 0x141c3d5c1: mov r11, qword ptr [rbp - 0x20]
    r11 = v20572;

    // 0x141c3d5c5: or rdi, r11
    rdi = v21381;

    // 0x141c3d5c8: mov r14, qword ptr [rbp - 0xb0]
    r14 = v20815;

    // 0x141c3d5cf: or rdi, r14
    rdi = v21390;

    // 0x141c3d5d2: or rdi, r10
    rdi = v21259;

    // 0x141c3d5d5: mov r8, qword ptr [rbp - 0x90]
    r8 = v19837;

    // 0x141c3d5dc: or r8, qword ptr [rbp - 0x38]
    r8 = v20163;

    // 0x141c3d5e0: or r8, rdi
    r8 = v21399;

    // 0x141c3d5e7: or rdi, r9
    rdi = v21422;

    // 0x141c3d5ea: or r9, r14
    r9 = v21422;

    // 0x141c3d5ed: or r9, r11
    r9 = v21431;

    // 0x141c3d5f0: mov r11, r9
    r11 = v21438;

    // 0x141c3d5f3: mov rbx, r15
    rbx = v21345;

    // 0x141c3d5f6: imul r11, r15
    r11 = v21345;

    // 0x141c3d5fa: sub rsi, r11
    rsi = t286;

    // 0x141c3d607: add r13, rsi
    r13 = t287;

    // 0x141c3d60a: lea rsi, [r11 + rax]
    rsi = v21449;

    // 0x141c3d615: add rsi, r13
    rsi = v21471;

    // 0x141c3d618: sub rbx, r13
    rbx = v21473;

    // 0x141c3d61f: add rbx, rsi
    rbx = v21485;

    // 0x141c3d622: mov r15, qword ptr [rbp - 0x88]
    r15 = v17865;

    // 0x141c3d629: mov rcx, qword ptr [rbp - 0x30]
    rcx = v21270;

    // 0x141c3d652: or r11, r10
    r11 = v21560;

    // 0x141c3d659: mov rax, qword ptr [rbp - 0x100]
    rax = v18498;

    // 0x141c3d660: imul rax, r11
    rax = v21585;

    // 0x141c3d664: add rax, rsi
    rax = t288;

    // 0x141c3d66e: or rdx, qword ptr [rbp - 0xa0]
    rdx = v18000;

    // 0x141c3d684: mov rax, qword ptr [rbp - 0x98]
    rax = v18727;

    // 0x141c3d68b: imul r13, rax
    r13 = t289;

    // 0x141c3d68f: or rdx, r14
    rdx = v21617;

    // 0x141c3d692: imul rdx, rax
    rdx = v21628;

    // 0x141c3d6a0: mov rcx, rdx
    rcx = v21641;

    // 0x141c3d6a3: imul rcx, rbx
    rcx = t290;

    // 0x141c3d6a7: add rcx, r13
    rcx = t291;

    // 0x141c3d6aa: imul rdx, r12
    rdx = t292;

    // 0x141c3d6b2: imul r12, rax
    r12 = t293;

    // 0x141c3d6b6: add r12, rdx
    r12 = t294;

    // 0x141c3d6b9: add r12, qword ptr [rbp - 0xf0]
    r12 = t295;

    // 0x141c3d6c0: imul rax, rbx
    rax = t296;

    // 0x141c3d6c4: add rax, rdx
    rax = t297;

    // 0x141c3d6cc: add rcx, r12
    rcx = v21653;

    // 0x141c3d6cf: sub rax, r12
    rax = v21691;

    // 0x141c3d6d6: add rax, rcx
    rax = v21703;

    // 0x141c3d6e0: mov rax, qword ptr [rbp - 0xd8]
    rax = v19967;

    // 0x141c3d6e7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v20006;

    // 0x141c3d6ee: sub rax, rcx
    rax = v21742;

    // 0x141c3d6f5: add r8, rcx
    r8 = v21744;

    // 0x141c3d6ff: imul r11, qword ptr [rbp - 0x110]
    r11 = v18517;

    // 0x141c3d711: mov r12, r15
    r12 = v21513;

    // 0x141c3d714: mov rax, qword ptr [rbp - 0x108]
    rax = v18538;

    // 0x141c3d71b: add rax, qword ptr [rbp - 0x68]
    rax = v21802;

    // 0x141c3d71f: imul rdi, rax
    rdi = v21804;

    // 0x141c3d72d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v18346;

    // 0x141c3d741: pshufd xmm1, xmm0, 0xee
    zmm1 = t298;

    // 0x141c3d746: movq rdi, xmm0
    rdi = t299;

    // 0x141c3d74b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v19993;

    // 0x141c3d752: sub r13, rdi
    r13 = t300;

    // 0x141c3d755: movq r8, xmm1
    r8 = t301;

    // 0x141c3d75a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v19980;

    // 0x141c3d761: sbb r11, r8
    r11 = t302;

    // 0x141c3d770: mov rax, qword ptr [rbp - 0x48]
    rax = v18667;

    // 0x141c3d77c: mov r10, qword ptr [rbp - 0x78]
    r10 = v19833;

    // 0x141c3d79f: or rax, rdx
    rax = v21965;

    // 0x141c3d7a2: imul r11, rax
    r11 = v21866;

    // 0x141c3d7a6: mul r13
    rax = v21854;
    rdx = t303;

    // 0x141c3d7a9: add rdx, r11
    rdx = t304;

    // 0x141c3d7ac: add rax, rdi
    rax = t305;

    // 0x141c3d7af: adc rdx, r8
    rdx = t306;

    // 0x141c3d7d2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v18559;

    // 0x141c3d7d9: imul r9, rdi
    r9 = v22046;

    // 0x141c3d7dd: sub rax, r9
    rax = t307;

    // 0x141c3d7ea: add rdx, rax
    rdx = t308;

    // 0x141c3d7ed: mov rax, rdi
    rax = v22046;

    // 0x141c3d7f3: add r9, rsi
    r9 = t309;

    // 0x141c3d7f6: mov r10, qword ptr [rbp - 0x18]
    r10 = v20866;

    // 0x141c3d7fe: sub rax, rdx
    rax = v22072;

    // 0x141c3d801: add r9, rdx
    r9 = v22080;

    // 0x141c3d804: mov r11, qword ptr [rbp - 0x50]
    r11 = v21259;

    // 0x141c3d80c: add r9, rax
    r9 = v22102;

    // 0x141c3d83a: add rcx, rax
    rcx = v22147;

    // 0x141c3d84f: mov r8, qword ptr [rbp - 0x90]
    r8 = v19837;

    // 0x141c3d872: add rcx, r8
    rcx = v22192;

    // 0x141c3d87a: sub r8, rcx
    r8 = v22188;

    // 0x141c3d887: add rdx, r8
    rdx = v22214;

    // 0x141c3d88f: sub r8, rdx
    r8 = v22206;

    // 0x141c3d89c: add rsi, r8
    rsi = v22236;

    // 0x141c3d8a3: sub r8, rsi
    r8 = v22228;

    // 0x141c3d8b0: add rdi, r8
    rdi = v22258;

    // 0x141c3d8b7: sub r8, rdi
    r8 = v22250;

    // 0x141c3d8ba: mov r9, r8
    r9 = v22272;

    // 0x141c3d8c7: add r8, r9
    r8 = v22282;

    // 0x141c3d8ce: add rax, qword ptr [rbp - 0x70]
    rax = v18216;

    // 0x141c3d8d2: add rax, rcx
    rax = v22296;

    // 0x141c3d8d5: add rax, rdx
    rax = v22304;

    // 0x141c3d8d8: add rax, rsi
    rax = v22312;

    // 0x141c3d8db: add rax, rdi
    rax = v22320;

    // 0x141c3d8de: add rax, r8
    rax = v22328;

    // 0x141c3d8f9: pop rbp
    rbp = v17048;

    // 0x14039ed9d: mov rsp, r12
    rsp = v21800;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v21505;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v21591;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15917;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v21723;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v21758;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v21781;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v21828;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t310;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v22116;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039edad: ret
    rsp = 0x7fff001ff0f0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t353;
    *(uint8_t*)0x7fff001fef3e = t354;
    *(uint8_t*)0x7fff001fef3d = t355;
    *(uint8_t*)0x7fff001fef3c = t356;
    *(uint8_t*)0x7fff001fef3b = t357;
    *(uint8_t*)0x7fff001fef3a = t358;
    *(uint8_t*)0x7fff001fef39 = t359;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14044053b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dd776: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dd787: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428d2648: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428d26ff: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v2954;

    // 0x1428d2735: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x1428d274c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3052;

    // 0x1428d2798: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d279f: mov qword ptr [rbp - 0x1b0], r8
    *(uint64_t*)0x7fff001fec80 = v3156;

    // 0x1428d27be: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x1428d27cc: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf62899c48521d4f3;

    // 0x1428d27e4: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf62899c48521d4f4;

    // 0x1428d280b: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3234;

    // 0x1428d2819: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3303;

    // 0x1428d2825: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t395;
    *(uint8_t*)0x7fff001fee0e = t396;
    *(uint8_t*)0x7fff001fee0d = t397;
    *(uint8_t*)0x7fff001fee0c = t398;
    *(uint8_t*)0x7fff001fee0b = t399;
    *(uint8_t*)0x7fff001fee0a = t400;
    *(uint8_t*)0x7fff001fee09 = t401;
    *(uint64_t*)0x7fff001fee08 = v3316;

    // 0x1428d282e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t402;
    *(uint8_t*)0x7fff001fed56 = t403;
    *(uint8_t*)0x7fff001fed55 = t404;
    *(uint8_t*)0x7fff001fed54 = t405;
    *(uint8_t*)0x7fff001fed53 = t406;
    *(uint8_t*)0x7fff001fed52 = t407;
    *(uint8_t*)0x7fff001fed51 = t408;
    *(uint64_t*)0x7fff001fed50 = v3329;

    // 0x1428d283a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3342;

    // 0x1428d2846: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t409;
    *(uint8_t*)0x7fff001fedfe = t410;
    *(uint8_t*)0x7fff001fedfd = t411;
    *(uint8_t*)0x7fff001fedfc = t412;
    *(uint8_t*)0x7fff001fedfb = t413;
    *(uint8_t*)0x7fff001fedfa = t414;
    *(uint8_t*)0x7fff001fedf9 = t415;
    *(uint64_t*)0x7fff001fedf8 = v3355;

    // 0x1428d2852: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t416;
    *(uint8_t*)0x7fff001fec8e = t417;
    *(uint8_t*)0x7fff001fec8d = t418;
    *(uint8_t*)0x7fff001fec8c = t419;
    *(uint8_t*)0x7fff001fec8b = t420;
    *(uint8_t*)0x7fff001fec8a = t421;
    *(uint8_t*)0x7fff001fec89 = t422;
    *(uint64_t*)0x7fff001fec88 = v3368;

    // 0x1428d2861: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3381;

    // 0x1428d2870: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t423;
    *(uint8_t*)0x7fff001fed3e = t424;
    *(uint8_t*)0x7fff001fed3d = t425;
    *(uint8_t*)0x7fff001fed3c = t426;
    *(uint8_t*)0x7fff001fed3b = t427;
    *(uint8_t*)0x7fff001fed3a = t428;
    *(uint8_t*)0x7fff001fed39 = t429;
    *(uint64_t*)0x7fff001fed38 = v3394;

    // 0x1428d287f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t430;
    *(uint8_t*)0x7fff001fec5e = t431;
    *(uint8_t*)0x7fff001fec5d = t432;
    *(uint8_t*)0x7fff001fec5c = t433;
    *(uint8_t*)0x7fff001fec5b = t434;
    *(uint8_t*)0x7fff001fec5a = t435;
    *(uint8_t*)0x7fff001fec59 = t436;
    *(uint64_t*)0x7fff001fec58 = v3407;

    // 0x1428d288e: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t437;
    *(uint8_t*)0x7fff001fec56 = t438;
    *(uint8_t*)0x7fff001fec55 = t439;
    *(uint8_t*)0x7fff001fec54 = t440;
    *(uint8_t*)0x7fff001fec53 = t441;
    *(uint8_t*)0x7fff001fec52 = t442;
    *(uint8_t*)0x7fff001fec51 = t443;
    *(uint64_t*)0x7fff001fec50 = v3420;

    // 0x1428d289d: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t444;
    *(uint8_t*)0x7fff001fec4e = t445;
    *(uint8_t*)0x7fff001fec4d = t446;
    *(uint8_t*)0x7fff001fec4c = t447;
    *(uint8_t*)0x7fff001fec4b = t448;
    *(uint8_t*)0x7fff001fec4a = t449;
    *(uint8_t*)0x7fff001fec49 = t450;
    *(uint64_t*)0x7fff001fec48 = v3433;

    // 0x1428d28ac: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t451;
    *(uint8_t*)0x7fff001fed6e = t452;
    *(uint8_t*)0x7fff001fed6d = t453;
    *(uint8_t*)0x7fff001fed6c = t454;
    *(uint8_t*)0x7fff001fed6b = t455;
    *(uint8_t*)0x7fff001fed6a = t456;
    *(uint8_t*)0x7fff001fed69 = t457;
    *(uint64_t*)0x7fff001fed68 = v3446;

    // 0x1428d28bb: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t458;
    *(uint8_t*)0x7fff001fece6 = t459;
    *(uint8_t*)0x7fff001fece5 = t460;
    *(uint8_t*)0x7fff001fece4 = t461;
    *(uint8_t*)0x7fff001fece3 = t462;
    *(uint8_t*)0x7fff001fece2 = t463;
    *(uint8_t*)0x7fff001fece1 = t464;
    *(uint64_t*)0x7fff001fece0 = v3459;

    // 0x1428d28ca: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3472;

    // 0x1428d28d9: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3485;

    // 0x1428d28e8: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t465;
    *(uint8_t*)0x7fff001fec3e = t466;
    *(uint8_t*)0x7fff001fec3d = t467;
    *(uint8_t*)0x7fff001fec3c = t468;
    *(uint8_t*)0x7fff001fec3b = t469;
    *(uint8_t*)0x7fff001fec3a = t470;
    *(uint8_t*)0x7fff001fec39 = t471;
    *(uint64_t*)0x7fff001fec38 = v3498;

    // 0x1428d28fd: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3513;

    // 0x1428d292e: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3270;

    // 0x1428d296e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd33b575a0f95f709;

    // 0x1428d2975: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v3660;

    // 0x1428d2988: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd33b575a0f95f70a;

    // 0x1428d298f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3690;

    // 0x1428d29de: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x1428d2a13: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3840;

    // 0x1428d2a62: cmp r11, r9
    *(bytes<0>*)<sym> = 0xfffffff94bd3ed44;

    // 0x1428d2a85: cmp r10, r9
    *(bytes<0>*)<sym> = 0x3146d7b004;

    // 0x1428d2a8d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8082008;

    // 0x1428d2aa3: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v4037;

    // 0x1428d2ad8: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x77686b3594268c0f;

    // 0x1428d2aeb: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x77686b3594268c10;

    // 0x1428d2afc: mov qword ptr [rdx + r8], rsi
    *(uint64_t*)0x7fff001fec20 = v4044;

    // 0x1428d2bc5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4121;

    // 0x1428d2bdf: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v4349;

    // 0x1428d2bf5: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v4374;

    // 0x1428d2c8e: mov qword ptr [rbp - 0x1c0], r12
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x1428d2cd0: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4620;

    // 0x1428d2ce4: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v4486;

    // 0x1428d2d07: movdqu xmmword ptr [r8 + rdx], xmm1
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint128_t*)0x7fff001fec20 = 0x133ec837f2fba2b8;

    // 0x1428d2d14: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4593;

    // 0x1428d2d2d: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v4750;

    // 0x1428d2d78: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdf49cc19469f2722;

    // 0x1428d2d7f: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4854;

    // 0x1428d2e01: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4982;

    // 0x1428d2e7b: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5124;

    // 0x1428d2ebe: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5226;

    // 0x1428d2eff: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4882;

    // 0x1428d2f11: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5324;

    // 0x1428d2f26: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5353;

    // 0x1428d2f38: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5382;

    // 0x1428d2f99: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v5487;

    // 0x1428d2fab: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v5510;

    // 0x1428d2fb5: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5525;

    // 0x1428d2fbf: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5544;

    // 0x1428d2ff8: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1428d300e: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d3081: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5820;

    // 0x1428d3144: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v6027;

    // 0x1428d317f: mov qword ptr [rbp - 0x1a0], r9
    *(uint64_t*)0x7fff001fec90 = v6099;

    // 0x1428d31ce: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4059;

    // 0x1428d31e1: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v6221;

    // 0x1428d320e: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t472;
    *(uint8_t*)0x7fff001fec9e = t473;
    *(uint8_t*)0x7fff001fec9d = t474;
    *(uint8_t*)0x7fff001fec9c = t475;
    *(uint8_t*)0x7fff001fec9b = t476;
    *(uint8_t*)0x7fff001fec9a = t477;
    *(uint8_t*)0x7fff001fec99 = t478;
    *(uint64_t*)0x7fff001fec98 = v6271;

    // 0x1428d3218: mov r15d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x1428d321b: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = t479;

    // 0x1428d3251: mov qword ptr [r9 + r13], rcx
    *(uint8_t*)0x7fff001fec27 = 0x5b;
    *(uint8_t*)0x7fff001fec26 = 0xc3;
    *(uint8_t*)0x7fff001fec25 = 0xb5;
    *(uint8_t*)0x7fff001fec24 = 0xe0;
    *(uint64_t*)0x7fff001fec20 = v6341;

    // 0x1428d326e: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t480;
    *(uint8_t*)0x7fff001feca6 = t481;
    *(uint8_t*)0x7fff001feca5 = t482;
    *(uint8_t*)0x7fff001feca4 = t483;
    *(uint8_t*)0x7fff001feca3 = t484;
    *(uint8_t*)0x7fff001feca2 = t485;
    *(uint8_t*)0x7fff001feca1 = t486;
    *(uint64_t*)0x7fff001feca0 = v6383;

    // 0x1428d3278: mov r13d, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x1428d327b: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = t487;

    // 0x1428d32e3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t488;
    *(uint8_t*)0x7fff001fed96 = t489;
    *(uint8_t*)0x7fff001fed95 = t490;
    *(uint8_t*)0x7fff001fed94 = t491;
    *(uint8_t*)0x7fff001fed93 = t492;
    *(uint8_t*)0x7fff001fed92 = t493;
    *(uint8_t*)0x7fff001fed91 = t494;
    *(uint64_t*)0x7fff001fed90 = v6518;

    // 0x1428d32ed: mov r11d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x1428d32f0: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1c = t496;
    *(uint32_t*)0x7fff001fed1c = t495;

    // 0x1428d3326: mov dword ptr [r14 + rcx], r8d
    *(uint8_t*)0x7fff001fec23 = 0xdf;
    *(uint8_t*)0x7fff001fec22 = 0xe5;
    *(uint8_t*)0x7fff001fec21 = 0xba;
    *(uint32_t*)0x7fff001fec20 = 0xdfe5ba6c;

    // 0x1428d3334: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t497;
    *(uint8_t*)0x7fff001fed7e = t498;
    *(uint8_t*)0x7fff001fed7d = t499;
    *(uint8_t*)0x7fff001fed7c = t500;
    *(uint8_t*)0x7fff001fed7b = t501;
    *(uint8_t*)0x7fff001fed7a = t502;
    *(uint8_t*)0x7fff001fed79 = t503;
    *(uint64_t*)0x7fff001fed78 = v6610;

    // 0x1428d33c0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t504;
    *(uint8_t*)0x7fff001fed9e = t505;
    *(uint8_t*)0x7fff001fed9d = t506;
    *(uint8_t*)0x7fff001fed9c = t507;
    *(uint8_t*)0x7fff001fed9b = t508;
    *(uint8_t*)0x7fff001fed9a = t509;
    *(uint8_t*)0x7fff001fed99 = t510;
    *(uint64_t*)0x7fff001fed98 = v6769;

    // 0x1428d3406: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t511;
    *(uint8_t*)0x7fff001fecae = t512;
    *(uint8_t*)0x7fff001fecad = t513;
    *(uint8_t*)0x7fff001fecac = t514;
    *(uint8_t*)0x7fff001fecab = t515;
    *(uint8_t*)0x7fff001fecaa = t516;
    *(uint8_t*)0x7fff001feca9 = t517;
    *(uint64_t*)0x7fff001feca8 = v6849;

    // 0x1428d3449: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t518;
    *(uint8_t*)0x7fff001fecb6 = t519;
    *(uint8_t*)0x7fff001fecb5 = t520;
    *(uint8_t*)0x7fff001fecb4 = t521;
    *(uint8_t*)0x7fff001fecb3 = t522;
    *(uint8_t*)0x7fff001fecb2 = t523;
    *(uint8_t*)0x7fff001fecb1 = t524;
    *(uint64_t*)0x7fff001fecb0 = v6929;

    // 0x1428d3457: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6949;

    // 0x1428d347b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7008;

    // 0x1428d34c3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7094;

    // 0x1428d34d1: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6989;

    // 0x1428d3566: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7287;

    // 0x1428d357b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa918b98bea4f5d13;

    // 0x1428d35be: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xef3257bfe056cdb5;

    // 0x1428d35df: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7405;

    // 0x1428d3625: mov qword ptr [rcx + r8], r12
    *(uint64_t*)0x7fff001fed20 = v7468;

    // 0x1428d363d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x56954fb8ab893a16;

    // 0x1428d367a: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v7568;

    // 0x1428d36bd: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7662;

    // 0x1428d36d1: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v7696;

    // 0x1428d375f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v7910;

    // 0x1428d376a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t525;
    *(uint8_t*)0x7fff001fedbe = t526;
    *(uint8_t*)0x7fff001fedbd = t527;
    *(uint8_t*)0x7fff001fedbc = t528;
    *(uint8_t*)0x7fff001fedbb = t529;
    *(uint8_t*)0x7fff001fedba = t530;
    *(uint8_t*)0x7fff001fedb9 = t531;
    *(uint64_t*)0x7fff001fedb8 = v7932;

    // 0x1428d3782: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7963;

    // 0x1428d378f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7990;

    // 0x1428d37e8: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d37ef: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x1913065;

    // 0x1428d3820: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d3834: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x139d555;

    // 0x1428d3859: mov qword ptr [rbp - 0x178], r12
    *(uint64_t*)0x7fff001fecb8 = v8314;

    // 0x1428d388b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t532;
    *(uint8_t*)0x7fff001fed56 = t533;
    *(uint8_t*)0x7fff001fed55 = t534;
    *(uint8_t*)0x7fff001fed54 = t535;
    *(uint8_t*)0x7fff001fed53 = t536;
    *(uint8_t*)0x7fff001fed52 = t537;
    *(uint8_t*)0x7fff001fed51 = t538;
    *(uint64_t*)0x7fff001fed50 = v8396;

    // 0x1428d38dc: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v8471;

    // 0x1428d38f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t539;
    *(uint8_t*)0x7fff001fed8e = t540;
    *(uint8_t*)0x7fff001fed8d = t541;
    *(uint8_t*)0x7fff001fed8c = t542;
    *(uint8_t*)0x7fff001fed8b = t543;
    *(uint8_t*)0x7fff001fed8a = t544;
    *(uint8_t*)0x7fff001fed89 = t545;
    *(uint64_t*)0x7fff001fed88 = v8503;

    // 0x1428d3937: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v8557;

    // 0x1428d3983: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v8649;

    // 0x1428d3997: or eax, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x1428d399a: add r8d, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x1428d39a0: sub r8d, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1428d39a3: mov eax, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x1428d39ab: and eax, esi
    *(bytes<0>*)<sym> = t549;

    // 0x1428d39ad: and r9d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1428d39b0: and r8d, esi
    *(bytes<0>*)<sym> = t551;

    // 0x1428d39ba: mov edi, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x1428d39bc: and edi, esi
    *(bytes<0>*)<sym> = t553;

    // 0x1428d39cb: lea ebx, [rdx + rcx]
    *(bytes<0>*)<sym> = t552;

    // 0x1428d39ce: or ecx, edx
    *(bytes<0>*)<sym> = t552;

    // 0x1428d39d3: cmp eax, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x1428d39dc: cmp r8d, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x1428d39e2: add ebx, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x1428d39e8: sub ebx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x1428d39ea: sub ebx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x1428d39f5: and r9d, r12d
    *(bytes<0>*)<sym> = t559;

    // 0x1428d39f8: and esi, r12d
    *(bytes<0>*)<sym> = t560;

    // 0x1428d3a09: cmp edi, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x1428d3a10: add edx, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x1428d3a13: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t563;

    // 0x1428d3a22: cmp esi, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x1428d3a28: add ecx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x1428d3a2a: neg ecx
    *(bytes<0>*)<sym> = t566;

    // 0x1428d3a2c: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t567;

    // 0x1428d3a44: movzx eax, r10b
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x1428d3a96: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xffe5ba6c;

    // 0x1428d3a9e: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1428d3ac4: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xc3b5e0e;

    // 0x1428d3acb: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0xc3b5e0e;

    // 0x1428d3ae1: test r15d, 0xff00001
    *(bytes<0>*)<sym> = 0x3c00000;

    // 0x1428d3aef: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xf3c00000;

    // 0x1428d3b2f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t570;
    *(uint8_t*)0x7fff001fed3e = t571;
    *(uint8_t*)0x7fff001fed3d = t572;
    *(uint8_t*)0x7fff001fed3c = t573;
    *(uint8_t*)0x7fff001fed3b = t574;
    *(uint8_t*)0x7fff001fed3a = t575;
    *(uint8_t*)0x7fff001fed39 = t576;
    *(uint64_t*)0x7fff001fed38 = v9368;

    // 0x1428d3c48: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t577;
    *(uint8_t*)0x7fff001fee1e = t578;
    *(uint8_t*)0x7fff001fee1d = t579;
    *(uint8_t*)0x7fff001fee1c = t580;
    *(uint8_t*)0x7fff001fee1b = t581;
    *(uint8_t*)0x7fff001fee1a = t582;
    *(uint8_t*)0x7fff001fee19 = t583;
    *(uint64_t*)0x7fff001fee18 = v9692;

    // 0x1428d3d22: movzx edx, dl
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x1428d3daf: mov qword ptr [r8], r9
    *(uint64_t*)0x7fff001fee40 = v10093;

    // 0x1428d3db6: mov qword ptr [r8 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v10106;

    // 0x1428d3dc1: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t593;
    *(uint8_t*)0x7fff001fee76 = t594;
    *(uint8_t*)0x7fff001fee75 = t595;
    *(uint8_t*)0x7fff001fee74 = t596;
    *(uint8_t*)0x7fff001fee73 = t597;
    *(uint8_t*)0x7fff001fee72 = t598;
    *(uint8_t*)0x7fff001fee71 = t599;
    *(uint64_t*)0x7fff001fee70 = v10119;

    // 0x1428d3dcc: mov qword ptr [r8 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t600;
    *(uint8_t*)0x7fff001feece = t601;
    *(uint8_t*)0x7fff001feecd = t602;
    *(uint8_t*)0x7fff001feecc = t603;
    *(uint8_t*)0x7fff001feecb = t604;
    *(uint8_t*)0x7fff001feeca = t605;
    *(uint8_t*)0x7fff001feec9 = t606;
    *(uint64_t*)0x7fff001feec8 = v10132;

    // 0x1428d3dda: mov qword ptr [r8 + 0xa8], r9
    *(uint64_t*)0x7fff001feee8 = v10145;

    // 0x1428d3de8: mov qword ptr [r8 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t607;
    *(uint8_t*)0x7fff001fef2e = t608;
    *(uint8_t*)0x7fff001fef2d = t609;
    *(uint8_t*)0x7fff001fef2c = t610;
    *(uint8_t*)0x7fff001fef2b = t611;
    *(uint8_t*)0x7fff001fef2a = t612;
    *(uint8_t*)0x7fff001fef29 = t613;
    *(uint64_t*)0x7fff001fef28 = v10158;

    // 0x1428d3def: mov qword ptr [r8 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v9603;

    // 0x1428d3df6: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t614;
    *(uint8_t*)0x7fff001fef3e = t615;
    *(uint8_t*)0x7fff001fef3d = t616;
    *(uint8_t*)0x7fff001fef3c = t617;
    *(uint8_t*)0x7fff001fef3b = t618;
    *(uint8_t*)0x7fff001fef3a = t619;
    *(uint8_t*)0x7fff001fef39 = t620;
    *(uint64_t*)0x7fff001fef38 = v9684;

    // 0x1428d3e01: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t621;
    *(uint8_t*)0x7fff001fef46 = t622;
    *(uint8_t*)0x7fff001fef45 = t623;
    *(uint8_t*)0x7fff001fef44 = t624;
    *(uint8_t*)0x7fff001fef43 = t625;
    *(uint8_t*)0x7fff001fef42 = t626;
    *(uint8_t*)0x7fff001fef41 = t627;
    *(uint64_t*)0x7fff001fef40 = v10193;

    // 0x1428d3e08: mov qword ptr [r8 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t628;
    *(uint8_t*)0x7fff001fef66 = t629;
    *(uint8_t*)0x7fff001fef65 = t630;
    *(uint8_t*)0x7fff001fef64 = t631;
    *(uint8_t*)0x7fff001fef63 = t632;
    *(uint8_t*)0x7fff001fef62 = t633;
    *(uint8_t*)0x7fff001fef61 = t634;
    *(uint64_t*)0x7fff001fef60 = v9797;

    // 0x1428d3e0f: mov qword ptr [r8 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t635;
    *(uint8_t*)0x7fff001fef96 = t636;
    *(uint8_t*)0x7fff001fef95 = t637;
    *(uint8_t*)0x7fff001fef94 = t638;
    *(uint8_t*)0x7fff001fef93 = t639;
    *(uint8_t*)0x7fff001fef92 = t640;
    *(uint8_t*)0x7fff001fef91 = t641;
    *(uint64_t*)0x7fff001fef90 = v9821;

    // 0x1428d3e16: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t642;
    *(uint8_t*)0x7fff001fef9e = t643;
    *(uint8_t*)0x7fff001fef9d = t644;
    *(uint8_t*)0x7fff001fef9c = t645;
    *(uint8_t*)0x7fff001fef9b = t646;
    *(uint8_t*)0x7fff001fef9a = t647;
    *(uint8_t*)0x7fff001fef99 = t648;
    *(uint64_t*)0x7fff001fef98 = v10028;

    // 0x1428d3e23: mov eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t487;

    // 0x1428d3e2f: mov edx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t479;

    // 0x1428d3e35: and edx, dword ptr [rbp - 0x114]
    *(bytes<0>*)<sym> = t649;

    // 0x1428d3e44: or ebx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x1428d3e96: mov qword ptr [r8 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10366;

    // 0x1428d3e9d: mov qword ptr [r8 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v10358;

    // 0x1428d3f24: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t651;
    *(uint8_t*)0x7fff001fefb6 = t652;
    *(uint8_t*)0x7fff001fefb5 = t653;
    *(uint8_t*)0x7fff001fefb4 = t654;
    *(uint8_t*)0x7fff001fefb3 = t655;
    *(uint8_t*)0x7fff001fefb2 = t656;
    *(uint8_t*)0x7fff001fefb1 = t657;
    *(uint64_t*)0x7fff001fefb0 = v10578;

    // 0x1428d3fa5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10709;

    // 0x141bf7f03: push rbp
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v10954;

    // 0x141bf7f12: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfc;
    *(uint8_t*)0x7fff001fed6e = 0x69;
    *(uint8_t*)0x7fff001fed6d = 0x9d;
    *(uint8_t*)0x7fff001fed6c = 0x10;
    *(uint8_t*)0x7fff001fed6b = 0x51;
    *(uint8_t*)0x7fff001fed6a = 0xe0;
    *(uint8_t*)0x7fff001fed69 = 0xdc;
    *(uint64_t*)0x7fff001fed68 = v10981;

    // 0x141bf7f1e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t665;
    *(uint8_t*)0x7fff001fee0e = t666;
    *(uint8_t*)0x7fff001fee0d = t667;
    *(uint8_t*)0x7fff001fee0c = t668;
    *(uint8_t*)0x7fff001fee0b = t669;
    *(uint8_t*)0x7fff001fee0a = t670;
    *(uint8_t*)0x7fff001fee09 = t671;
    *(uint64_t*)0x7fff001fee08 = v10994;

    // 0x141bf7f27: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t672;
    *(uint8_t*)0x7fff001fedfe = t673;
    *(uint8_t*)0x7fff001fedfd = t674;
    *(uint8_t*)0x7fff001fedfc = t675;
    *(uint8_t*)0x7fff001fedfb = t676;
    *(uint8_t*)0x7fff001fedfa = t677;
    *(uint8_t*)0x7fff001fedf9 = t678;
    *(uint64_t*)0x7fff001fedf8 = v11007;

    // 0x141bf7f30: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v11020;

    // 0x141bf7f5b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd633fa6b324a7d5;

    // 0x141bf7f6e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd633fa6b324a7d6;

    // 0x141bf7f9a: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t679;
    *(uint8_t*)0x7fff001fecbe = t680;
    *(uint8_t*)0x7fff001fecbd = t681;
    *(uint8_t*)0x7fff001fecbc = t682;
    *(uint8_t*)0x7fff001fecbb = t683;
    *(uint8_t*)0x7fff001fecba = t684;
    *(uint8_t*)0x7fff001fecb9 = t685;
    *(uint64_t*)0x7fff001fecb8 = v11111;

    // 0x141bf7fb9: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t686;
    *(uint8_t*)0x7fff001fecc6 = t687;
    *(uint8_t*)0x7fff001fecc5 = t688;
    *(uint8_t*)0x7fff001fecc4 = t689;
    *(uint8_t*)0x7fff001fecc3 = t690;
    *(uint8_t*)0x7fff001fecc2 = t691;
    *(uint8_t*)0x7fff001fecc1 = t692;
    *(uint64_t*)0x7fff001fecc0 = v11148;

    // 0x141bf7fd0: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t693;
    *(uint8_t*)0x7fff001fecb6 = t694;
    *(uint8_t*)0x7fff001fecb5 = t695;
    *(uint8_t*)0x7fff001fecb4 = t696;
    *(uint8_t*)0x7fff001fecb3 = t697;
    *(uint8_t*)0x7fff001fecb2 = t698;
    *(uint8_t*)0x7fff001fecb1 = t699;
    *(uint64_t*)0x7fff001fecb0 = v11163;

    // 0x141bf7fdf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11176;

    // 0x141bf7feb: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t700;
    *(uint8_t*)0x7fff001fecae = t701;
    *(uint8_t*)0x7fff001fecad = t702;
    *(uint8_t*)0x7fff001fecac = t703;
    *(uint8_t*)0x7fff001fecab = t704;
    *(uint8_t*)0x7fff001fecaa = t705;
    *(uint8_t*)0x7fff001feca9 = t706;
    *(uint64_t*)0x7fff001feca8 = v11189;

    // 0x141bf7ffa: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t707;
    *(uint8_t*)0x7fff001fec8e = t708;
    *(uint8_t*)0x7fff001fec8d = t709;
    *(uint8_t*)0x7fff001fec8c = t710;
    *(uint8_t*)0x7fff001fec8b = t711;
    *(uint8_t*)0x7fff001fec8a = t712;
    *(uint8_t*)0x7fff001fec89 = t713;
    *(uint64_t*)0x7fff001fec88 = v11202;

    // 0x141bf8009: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t714;
    *(uint8_t*)0x7fff001feca6 = t715;
    *(uint8_t*)0x7fff001feca5 = t716;
    *(uint8_t*)0x7fff001feca4 = t717;
    *(uint8_t*)0x7fff001feca3 = t718;
    *(uint8_t*)0x7fff001feca2 = t719;
    *(uint8_t*)0x7fff001feca1 = t720;
    *(uint64_t*)0x7fff001feca0 = v11215;

    // 0x141bf8018: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t721;
    *(uint8_t*)0x7fff001fed76 = t722;
    *(uint8_t*)0x7fff001fed75 = t723;
    *(uint8_t*)0x7fff001fed74 = t724;
    *(uint8_t*)0x7fff001fed73 = t725;
    *(uint8_t*)0x7fff001fed72 = t726;
    *(uint8_t*)0x7fff001fed71 = t727;
    *(uint64_t*)0x7fff001fed70 = v11228;

    // 0x141bf8027: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t728;
    *(uint8_t*)0x7fff001fec96 = t729;
    *(uint8_t*)0x7fff001fec95 = t730;
    *(uint8_t*)0x7fff001fec94 = t731;
    *(uint8_t*)0x7fff001fec93 = t732;
    *(uint8_t*)0x7fff001fec92 = t733;
    *(uint8_t*)0x7fff001fec91 = t734;
    *(uint64_t*)0x7fff001fec90 = v11241;

    // 0x141bf8036: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v11254;

    // 0x141bf8045: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11267;

    // 0x141bf8073: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x13;
    *(uint8_t*)0x7fff001fec6e = 0x3e;
    *(uint8_t*)0x7fff001fec6d = 0xc8;
    *(uint8_t*)0x7fff001fec6c = 0x37;
    *(uint8_t*)0x7fff001fec6b = 0xf2;
    *(uint8_t*)0x7fff001fec6a = 0xfb;
    *(uint8_t*)0x7fff001fec69 = 0xa2;
    *(uint128_t*)0x7fff001fec60 = 0x133ec837f2fba2b80000000000000000;

    // 0x141bf80b7: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001fec60 = 0x92a8c5d5;

    // 0x141bf8108: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x11;
    *(uint8_t*)0x7fff001fec9e = 0x21;
    *(uint8_t*)0x7fff001fec9d = 0xa5;
    *(uint8_t*)0x7fff001fec9c = 0x97;
    *(uint8_t*)0x7fff001fec9b = 0xf4;
    *(uint8_t*)0x7fff001fec9a = 0x9a;
    *(uint8_t*)0x7fff001fec99 = 0x68;
    *(uint64_t*)0x7fff001fec98 = v11457;

    // 0x141bf811f: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t735;
    *(uint8_t*)0x7fff001fec86 = t736;
    *(uint8_t*)0x7fff001fec85 = t737;
    *(uint8_t*)0x7fff001fec84 = t738;
    *(uint8_t*)0x7fff001fec83 = t739;
    *(uint8_t*)0x7fff001fec82 = t740;
    *(uint8_t*)0x7fff001fec81 = t741;
    *(uint64_t*)0x7fff001fec80 = v11486;

    // 0x141bf8129: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x7b;
    *(uint8_t*)0x7fff001fecde = 0x32;
    *(uint8_t*)0x7fff001fecdd = 0xb;
    *(uint8_t*)0x7fff001fecdc = 0xd3;
    *(uint8_t*)0x7fff001fecdb = 0x9a;
    *(uint8_t*)0x7fff001fecda = 0x16;
    *(uint8_t*)0x7fff001fecd9 = 0x7b;
    *(uint64_t*)0x7fff001fecd8 = v11478;

    // 0x141bf8137: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11128;

    // 0x141bf814a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc20540dfb1bf7f36;

    // 0x141bf819d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v11138;

    // 0x141bf81d8: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001ff0a0 = v11703;

    // 0x141bf821b: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x6d;
    *(uint8_t*)0x7fff001fecf6 = 0x1a;
    *(uint8_t*)0x7fff001fecf5 = 0xe3;
    *(uint8_t*)0x7fff001fecf4 = 0xa9;
    *(uint8_t*)0x7fff001fecf3 = 0xb6;
    *(uint8_t*)0x7fff001fecf2 = 0xaa;
    *(uint8_t*)0x7fff001fecf1 = 0xd0;
    *(uint64_t*)0x7fff001fecf0 = v11161;

    // 0x141bf8247: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11822;

    // 0x141bf8286: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11886;

    // 0x141bf82e1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v11989;

    // 0x141bf831d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v12053;

    // 0x141bf834b: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v12113;

    // 0x141bf8373: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x7b;
    *(uint8_t*)0x7fff001fece6 = 0x32;
    *(uint8_t*)0x7fff001fece5 = 0xb;
    *(uint8_t*)0x7fff001fece4 = 0xd3;
    *(uint8_t*)0x7fff001fece3 = 0x9a;
    *(uint8_t*)0x7fff001fece2 = 0x16;
    *(uint8_t*)0x7fff001fece1 = 0x7b;
    *(uint64_t*)0x7fff001fece0 = v12163;

    // 0x141bf8384: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5e673881c7bb5cd3;

    // 0x141bf8398: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5e673881c7bb5cd4;

    // 0x141bf83cc: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v11787;

    // 0x141bf83e0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v12299;

    // 0x141bf844e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11614;

    // 0x141bf845c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12460;

    // 0x141bf847d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x3b;
    *(uint8_t*)0x7fff001fedce = 0x80;
    *(uint8_t*)0x7fff001fedcd = 0x28;
    *(uint8_t*)0x7fff001fedcc = 0xa0;
    *(uint8_t*)0x7fff001fedcb = 0x63;
    *(uint8_t*)0x7fff001fedca = 0x82;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v11626;

    // 0x141bf84ab: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v12558;

    // 0x141bf84fb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12650;

    // 0x141bf8502: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v10239;

    // 0x141bf850f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12213;

    // 0x141bf851a: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v12705;

    // 0x141bf8522: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12720;

    // 0x141bf8576: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf8580: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85a8: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85bc: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85fa: cmp qword ptr [rbp - 0x58], r12
    *(bytes<0>*)<sym> = v12650;

    // 0x141bf8602: cmp rsi, r12
    *(bytes<0>*)<sym> = v12744;

    // 0x141bf8623: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf8632: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf867c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xb4;
    *(uint8_t*)0x7fff001fed16 = 0x73;
    *(uint8_t*)0x7fff001fed15 = 0xee;
    *(uint8_t*)0x7fff001fed14 = 0x7a;
    *(uint8_t*)0x7fff001fed13 = 0xc7;
    *(uint8_t*)0x7fff001fed12 = 0xc8;
    *(uint8_t*)0x7fff001fed11 = 0xba;
    *(uint64_t*)0x7fff001fed10 = v13239;

    // 0x141bf8726: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xb4;
    *(uint8_t*)0x7fff001fed3e = 0x73;
    *(uint8_t*)0x7fff001fed3d = 0xee;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0xc8;
    *(uint8_t*)0x7fff001fed39 = 0xba;
    *(uint64_t*)0x7fff001fed38 = v13457;

    // 0x141bf8730: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x37;
    *(uint8_t*)0x7fff001fecfe = 0x30;
    *(uint8_t*)0x7fff001fecfd = 0x71;
    *(uint8_t*)0x7fff001fecfc = 0xe5;
    *(uint8_t*)0x7fff001fecfb = 0xad;
    *(uint8_t*)0x7fff001fecfa = 0x5d;
    *(uint8_t*)0x7fff001fecf9 = 0xbe;
    *(uint64_t*)0x7fff001fecf8 = v13476;

    // 0x141bf8753: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6558364cfc7e8f9d;

    // 0x141bf875c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13528;

    // 0x141bf879f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb0d64a5f2e29af97;

    // 0x141bf87e8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc67533bdd323e2f9;

    // 0x141bf87fd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13707;

    // 0x141bf8813: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13724;

    // 0x141bf882c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13741;

    // 0x141bf884a: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141bf88bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xd7;
    *(uint8_t*)0x7fff001fed46 = 0x6;
    *(uint8_t*)0x7fff001fed45 = 0xcc;
    *(uint8_t*)0x7fff001fed44 = 0xc;
    *(uint8_t*)0x7fff001fed43 = 0x79;
    *(uint8_t*)0x7fff001fed42 = 0xdd;
    *(uint8_t*)0x7fff001fed41 = 0xa7;
    *(uint64_t*)0x7fff001fed40 = v13882;

    // 0x141bf88fe: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x9f;
    *(uint8_t*)0x7fff001fed4e = 0xf7;
    *(uint8_t*)0x7fff001fed4d = 0x42;
    *(uint8_t*)0x7fff001fed4c = 0x4c;
    *(uint8_t*)0x7fff001fed4b = 0x45;
    *(uint8_t*)0x7fff001fed4a = 0x61;
    *(uint8_t*)0x7fff001fed49 = 0x15;
    *(uint64_t*)0x7fff001fed48 = v13962;

    // 0x141bf890a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13982;

    // 0x141bf891e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v14008;

    // 0x141bf8987: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x86;
    *(uint8_t*)0x7fff001fed56 = 0xd;
    *(uint8_t*)0x7fff001fed55 = 0x96;
    *(uint8_t*)0x7fff001fed54 = 0x60;
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0xc;
    *(uint64_t*)0x7fff001fed50 = v14124;

    // 0x141bf899f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v14148;

    // 0x141bf89d2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xaf;
    *(uint8_t*)0x7fff001fed1e = 0xeb;
    *(uint8_t*)0x7fff001fed1d = 0xe6;
    *(uint8_t*)0x7fff001fed1c = 0x5a;
    *(uint8_t*)0x7fff001fed1b = 0x4c;
    *(uint8_t*)0x7fff001fed1a = 0x56;
    *(uint8_t*)0x7fff001fed19 = 0x4b;
    *(uint64_t*)0x7fff001fed18 = v14219;

    // 0x141bf8ac1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v14498;

    // 0x141bf8b0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x843b6c6dd2af257f;

    // 0x141bf8b22: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14607;

    // 0x141bf8b58: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xa7;
    *(uint8_t*)0x7fff001fed2e = 0xac;
    *(uint8_t*)0x7fff001fed2d = 0x89;
    *(uint8_t*)0x7fff001fed2c = 0x93;
    *(uint8_t*)0x7fff001fed2b = 0x80;
    *(uint8_t*)0x7fff001fed2a = 0xc9;
    *(uint8_t*)0x7fff001fed29 = 0xa9;
    *(uint64_t*)0x7fff001fed28 = v14678;

    // 0x141bf8b65: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x22;
    *(uint8_t*)0x7fff001fed66 = 0x7b;
    *(uint8_t*)0x7fff001fed65 = 0x9;
    *(uint8_t*)0x7fff001fed64 = 0x8;
    *(uint8_t*)0x7fff001fed63 = 0x82;
    *(uint8_t*)0x7fff001fed62 = 0xba;
    *(uint8_t*)0x7fff001fed61 = 0x9c;
    *(uint64_t*)0x7fff001fed60 = v14309;

    // 0x141bf8b6f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14515;

    // 0x141bf8c06: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14885;

    // 0x141bf8c1b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2183341fd0ff0390;

    // 0x141bf8c61: cmp r12, rax
    *(bytes<0>*)<sym> = 0x324f3c2ff0b0911e;

    // 0x141bf8c69: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141bf8c7c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v14795;

    // 0x141bf8cb4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xddf5679c49e8f9a6;

    // 0x141bf8cbd: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141bf8cf7: mov qword ptr [r12 + rcx], r11
    *(uint8_t*)0x7fff001fec67 = 0xb4;
    *(uint8_t*)0x7fff001fec66 = 0x73;
    *(uint8_t*)0x7fff001fec65 = 0xee;
    *(uint8_t*)0x7fff001fec64 = 0x7a;
    *(uint8_t*)0x7fff001fec63 = 0xc7;
    *(uint8_t*)0x7fff001fec62 = 0xc8;
    *(uint8_t*)0x7fff001fec61 = 0xba;
    *(uint64_t*)0x7fff001fec60 = v15166;

    // 0x141bf8d4e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v15280;

    // 0x141bf8d65: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15313;

    // 0x141bf8df9: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v15278;

    // 0x141bf8e1a: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v15560;

    // 0x141bf8e21: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15578;

    // 0x141bf8e2e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15598;

    // 0x141bf8e4a: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v15636;

    // 0x141bf8e4e: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t742;
    *(uint8_t*)0x7fff001fee4e = t743;
    *(uint8_t*)0x7fff001fee4d = t744;
    *(uint8_t*)0x7fff001fee4c = t745;
    *(uint8_t*)0x7fff001fee4b = t746;
    *(uint8_t*)0x7fff001fee4a = t747;
    *(uint8_t*)0x7fff001fee49 = t748;
    *(uint64_t*)0x7fff001fee48 = v15473;

    // 0x141bf8e53: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t749;
    *(uint8_t*)0x7fff001fee76 = t750;
    *(uint8_t*)0x7fff001fee75 = t751;
    *(uint8_t*)0x7fff001fee74 = t752;
    *(uint8_t*)0x7fff001fee73 = t753;
    *(uint8_t*)0x7fff001fee72 = t754;
    *(uint8_t*)0x7fff001fee71 = t755;
    *(uint64_t*)0x7fff001fee70 = v15538;

    // 0x141bf8e70: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v15702;

    // 0x141bf8ec9: or eax, r9d
    *(bytes<0>*)<sym> = t756;

    // 0x141bf8ecc: cmp rdi, rbx
    *(bytes<0>*)<sym> = v15798;

    // 0x141bf8ecf: adc r13d, r9d
    *(bytes<0>*)<sym> = t757;

    // 0x141bf8ed5: cmp rdi, r8
    *(bytes<0>*)<sym> = v15798;

    // 0x141bf8ed8: sbb r13d, eax
    *(bytes<0>*)<sym> = t758;

    // 0x141bf8edb: mov qword ptr [r12 + 0x50], rsi
    *(uint64_t*)0x7fff001fee90 = v15765;

    // 0x141bf8f1e: mov qword ptr [r12 + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v15977;

    // 0x141bf8f46: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v16013;

    // 0x141bf8f4e: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t759;
    *(uint8_t*)0x7fff001fef2e = t760;
    *(uint8_t*)0x7fff001fef2d = t761;
    *(uint8_t*)0x7fff001fef2c = t762;
    *(uint8_t*)0x7fff001fef2b = t763;
    *(uint8_t*)0x7fff001fef2a = t764;
    *(uint8_t*)0x7fff001fef29 = t765;
    *(uint64_t*)0x7fff001fef28 = v15917;

    // 0x141bf8f5d: imul eax, edx, 0x43684ec9
    *(bytes<0>*)<sym> = t766;

    // 0x141bf8f99: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t767;
    *(uint8_t*)0x7fff001fef36 = t768;
    *(uint8_t*)0x7fff001fef35 = t769;
    *(uint8_t*)0x7fff001fef34 = t770;
    *(uint8_t*)0x7fff001fef33 = t771;
    *(uint8_t*)0x7fff001fef32 = t772;
    *(uint8_t*)0x7fff001fef31 = t773;
    *(uint64_t*)0x7fff001fef30 = v16112;

    // 0x141bf8fb9: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v16147;

    // 0x141bf8fd9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16180;

    // 0x141bf8ff9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t774;
    *(uint8_t*)0x7fff001fef46 = t775;
    *(uint8_t*)0x7fff001fef45 = t776;
    *(uint8_t*)0x7fff001fef44 = t777;
    *(uint8_t*)0x7fff001fef43 = t778;
    *(uint8_t*)0x7fff001fef42 = t779;
    *(uint8_t*)0x7fff001fef41 = t780;
    *(uint64_t*)0x7fff001fef40 = v16227;

    // 0x141bf9024: mov qword ptr [r12 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v16284;

    // 0x141bf9044: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v16319;

    // 0x141bf9082: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v16386;

    // 0x141bf911d: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v16558;

    // 0x141bf9125: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v16566;

    // 0x141bf916f: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t781;
    *(uint8_t*)0x7fff001fefb6 = t782;
    *(uint8_t*)0x7fff001fefb5 = t783;
    *(uint8_t*)0x7fff001fefb4 = t784;
    *(uint8_t*)0x7fff001fefb3 = t785;
    *(uint8_t*)0x7fff001fefb2 = t786;
    *(uint8_t*)0x7fff001fefb1 = t787;
    *(uint64_t*)0x7fff001fefb0 = v16687;

    // 0x141bf91d2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v16786;

    // 0x141bf91f4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v16816;

    // 0x141bf922e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v16871;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v17052;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t788;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2644;
    *(uint8_t*)0x7fff001ff0a6 = v2645;
    *(uint8_t*)0x7fff001ff0a5 = v2646;
    *(uint8_t*)0x7fff001ff0a4 = v2647;
    *(uint8_t*)0x7fff001ff0a3 = v2648;
    *(uint8_t*)0x7fff001ff0a2 = v2649;
    *(uint8_t*)0x7fff001ff0a1 = v2650;
    *(uint8_t*)0x7fff001ff09f = v16696;
    *(uint8_t*)0x7fff001ff09e = v16697;
    *(uint8_t*)0x7fff001ff09d = v16698;
    *(uint8_t*)0x7fff001ff09c = v16699;
    *(uint8_t*)0x7fff001ff09b = v16700;
    *(uint8_t*)0x7fff001ff09a = v16701;
    *(uint8_t*)0x7fff001ff099 = v16702;
    *(uint128_t*)0x7fff001ff098 = v17138;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t789;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2494;
    *(uint8_t*)0x7fff001ff036 = v2495;
    *(uint8_t*)0x7fff001ff035 = v2496;
    *(uint8_t*)0x7fff001ff034 = v2497;
    *(uint8_t*)0x7fff001ff033 = v2498;
    *(uint8_t*)0x7fff001ff032 = v2499;
    *(uint8_t*)0x7fff001ff031 = v2500;
    *(uint8_t*)0x7fff001ff030 = v2501;
    *(uint8_t*)0x7fff001ff02f = v16236;
    *(uint8_t*)0x7fff001ff02e = v16237;
    *(uint8_t*)0x7fff001ff02d = v16238;
    *(uint8_t*)0x7fff001ff02c = v16239;
    *(uint8_t*)0x7fff001ff02b = v16240;
    *(uint8_t*)0x7fff001ff02a = v16241;
    *(uint8_t*)0x7fff001ff029 = v16242;
    *(uint128_t*)0x7fff001ff028 = v17349;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t790;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v16156;
    *(uint8_t*)0x7fff001ff026 = v16157;
    *(uint8_t*)0x7fff001ff025 = v16158;
    *(uint8_t*)0x7fff001ff024 = v16159;
    *(uint8_t*)0x7fff001ff023 = v16160;
    *(uint8_t*)0x7fff001ff022 = v16161;
    *(uint8_t*)0x7fff001ff021 = v16162;
    *(uint8_t*)0x7fff001ff020 = v16163;
    *(uint8_t*)0x7fff001ff01f = v16121;
    *(uint8_t*)0x7fff001ff01e = v16122;
    *(uint8_t*)0x7fff001ff01d = v16123;
    *(uint8_t*)0x7fff001ff01c = v16124;
    *(uint8_t*)0x7fff001ff01b = v16125;
    *(uint8_t*)0x7fff001ff01a = v16126;
    *(uint8_t*)0x7fff001ff019 = v16127;
    *(uint128_t*)0x7fff001ff018 = v17380;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t791;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v16033;
    *(uint8_t*)0x7fff001ff016 = v16034;
    *(uint8_t*)0x7fff001ff015 = v16035;
    *(uint8_t*)0x7fff001ff014 = v16036;
    *(uint8_t*)0x7fff001ff013 = v16037;
    *(uint8_t*)0x7fff001ff012 = v16038;
    *(uint8_t*)0x7fff001ff011 = v16039;
    *(uint8_t*)0x7fff001ff010 = v16040;
    *(uint8_t*)0x7fff001ff00f = v2431;
    *(uint8_t*)0x7fff001ff00e = v2432;
    *(uint8_t*)0x7fff001ff00d = v2433;
    *(uint8_t*)0x7fff001ff00c = v2434;
    *(uint8_t*)0x7fff001ff00b = v2435;
    *(uint8_t*)0x7fff001ff00a = v2436;
    *(uint8_t*)0x7fff001ff009 = v2437;
    *(uint128_t*)0x7fff001ff008 = v17411;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x3d;
    *(uint128_t*)0x7fff001fefe8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x2;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t792;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2143;
    *(uint8_t*)0x7fff001fef66 = v2144;
    *(uint8_t*)0x7fff001fef65 = v2145;
    *(uint8_t*)0x7fff001fef64 = v2146;
    *(uint8_t*)0x7fff001fef63 = v2147;
    *(uint8_t*)0x7fff001fef62 = v2148;
    *(uint8_t*)0x7fff001fef61 = v2149;
    *(uint8_t*)0x7fff001fef5f = v15661;
    *(uint8_t*)0x7fff001fef5e = v15662;
    *(uint8_t*)0x7fff001fef5d = v15663;
    *(uint8_t*)0x7fff001fef5c = v15664;
    *(uint8_t*)0x7fff001fef5b = v15665;
    *(uint8_t*)0x7fff001fef5a = v15666;
    *(uint8_t*)0x7fff001fef59 = v15667;
    *(uint128_t*)0x7fff001fef58 = v17742;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t793;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v15650;
    *(uint8_t*)0x7fff001fef36 = v15651;
    *(uint8_t*)0x7fff001fef35 = v15652;
    *(uint8_t*)0x7fff001fef34 = v15653;
    *(uint8_t*)0x7fff001fef33 = v15654;
    *(uint8_t*)0x7fff001fef32 = v15655;
    *(uint8_t*)0x7fff001fef31 = v15656;
    *(uint8_t*)0x7fff001fef2f = v15639;
    *(uint8_t*)0x7fff001fef2e = v15640;
    *(uint8_t*)0x7fff001fef2d = v15641;
    *(uint8_t*)0x7fff001fef2c = v15642;
    *(uint8_t*)0x7fff001fef2b = v15643;
    *(uint8_t*)0x7fff001fef2a = v15644;
    *(uint8_t*)0x7fff001fef29 = v15645;
    *(uint128_t*)0x7fff001fef28 = v17833;

    // 0x14206ae8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef28 = v17888;

    // 0x14206aea0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = 0x48;
    *(uint8_t*)0x7fff001ff0ce = 0x93;
    *(uint8_t*)0x7fff001ff0cd = 0xa5;
    *(uint8_t*)0x7fff001ff0cc = 0xfd;
    *(uint8_t*)0x7fff001ff0cb = 0x15;
    *(uint8_t*)0x7fff001ff0ca = 0xc2;
    *(uint8_t*)0x7fff001ff0c9 = 0x9c;
    *(uint64_t*)0x7fff001ff0c8 = v17909;

    // 0x141c3ca86: push rbp
    *(uint8_t*)0x7fff001fef17 = t794;
    *(uint8_t*)0x7fff001fef16 = t795;
    *(uint8_t*)0x7fff001fef15 = t796;
    *(uint8_t*)0x7fff001fef14 = t797;
    *(uint8_t*)0x7fff001fef13 = t798;
    *(uint8_t*)0x7fff001fef12 = t799;
    *(uint8_t*)0x7fff001fef11 = t800;
    *(uint64_t*)0x7fff001fef10 = v17048;

    // 0x141c3caba: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbaa39fd652433a05;

    // 0x141c3cac1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v18000;

    // 0x141c3cad4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbaa39fd652433a06;

    // 0x141c3caf0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa1dd65836e6c19c;

    // 0x141c3cafa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001feef0 = v18051;

    // 0x141c3cb08: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa1dd65836e6c19b;

    // 0x141c3cb0e: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fef0c = 0x1;

    // 0x141c3cb44: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001feef8 = v18137;

    // 0x141c3cb5b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001feed0 = v18167;

    // 0x141c3cb7c: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001feed8 = v18218;

    // 0x141c3cb91: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v18237;

    // 0x141c3cb9c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xed;
    *(uint64_t*)0x7fff001feee8 = v18264;

    // 0x141c3cbc7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001feee0 = v18318;

    // 0x141c3cbde: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fedff = 0x17;
    *(uint8_t*)0x7fff001fedfe = 0xc1;
    *(uint8_t*)0x7fff001fedfd = 0xa;
    *(uint8_t*)0x7fff001fedfc = 0x61;
    *(uint8_t*)0x7fff001fedfb = 0xef;
    *(uint8_t*)0x7fff001fedfa = 0x74;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v18346;

    // 0x141c3cc2f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x3d;
    *(uint64_t*)0x7fff001feea0 = v18216;

    // 0x141c3cc46: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fee1f = 0x83;
    *(uint8_t*)0x7fff001fee1e = 0x67;
    *(uint8_t*)0x7fff001fee1d = 0x9a;
    *(uint8_t*)0x7fff001fee1c = 0x67;
    *(uint8_t*)0x7fff001fee1b = 0x12;
    *(uint8_t*)0x7fff001fee1a = 0x16;
    *(uint8_t*)0x7fff001fee19 = 0x94;
    *(uint64_t*)0x7fff001fee18 = v18468;

    // 0x141c3cc62: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fee17 = t801;
    *(uint8_t*)0x7fff001fee16 = t802;
    *(uint8_t*)0x7fff001fee15 = t803;
    *(uint8_t*)0x7fff001fee14 = t804;
    *(uint8_t*)0x7fff001fee13 = t805;
    *(uint8_t*)0x7fff001fee12 = t806;
    *(uint8_t*)0x7fff001fee11 = t807;
    *(uint64_t*)0x7fff001fee10 = v18498;

    // 0x141c3cc71: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fee07 = 0xb0;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xfa;
    *(uint8_t*)0x7fff001fee04 = 0xb8;
    *(uint8_t*)0x7fff001fee03 = 0xd5;
    *(uint8_t*)0x7fff001fee02 = 0x86;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v18517;

    // 0x141c3cc85: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fee0f = 0x18;
    *(uint8_t*)0x7fff001fee0e = 0xc4;
    *(uint8_t*)0x7fff001fee0d = 0x9f;
    *(uint8_t*)0x7fff001fee0c = 0xba;
    *(uint8_t*)0x7fff001fee0b = 0xd6;
    *(uint8_t*)0x7fff001fee0a = 0xc;
    *(uint8_t*)0x7fff001fee09 = 0x23;
    *(uint64_t*)0x7fff001fee08 = v18538;

    // 0x141c3cc97: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fedf7 = t808;
    *(uint8_t*)0x7fff001fedf6 = t809;
    *(uint8_t*)0x7fff001fedf5 = t810;
    *(uint8_t*)0x7fff001fedf4 = t811;
    *(uint8_t*)0x7fff001fedf3 = t812;
    *(uint8_t*)0x7fff001fedf2 = t813;
    *(uint8_t*)0x7fff001fedf1 = t814;
    *(uint64_t*)0x7fff001fedf0 = v18559;

    // 0x141c3ccad: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fef07 = 0x49;
    *(uint8_t*)0x7fff001fef06 = 0x1;
    *(uint8_t*)0x7fff001fef05 = 0x53;
    *(uint32_t*)0x7fff001fef04 = 0x490153ad;

    // 0x141c3ccb4: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v18089;

    // 0x141c3ccbb: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x7f;
    *(uint8_t*)0x7fff001feeb4 = 0xff;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x1f;
    *(uint8_t*)0x7fff001feeb1 = 0xed;
    *(uint64_t*)0x7fff001feeb0 = v18617;

    // 0x141c3ccc9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x60d23885eae77837;

    // 0x141c3cccc: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fef09 = 0x1;

    // 0x141c3ccdc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x60d23885eae77838;

    // 0x141c3cce6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v18667;

    // 0x141c3cd18: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fee7f = v17392;
    *(uint8_t*)0x7fff001fee7e = v17393;
    *(uint8_t*)0x7fff001fee7d = v17394;
    *(uint8_t*)0x7fff001fee7c = v17395;
    *(uint8_t*)0x7fff001fee7b = v17396;
    *(uint8_t*)0x7fff001fee7a = v17397;
    *(uint8_t*)0x7fff001fee79 = v17398;
    *(uint64_t*)0x7fff001fee78 = v18727;

    // 0x141c3cd56: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v18778;

    // 0x141c3cd7f: mov eax, r8d
    *(bytes<0>*)<sym> = t815;

    // 0x141c3cd82: and eax, 0x1099fd7
    *(bytes<0>*)<sym> = t816;

    // 0x141c3cd87: add eax, eax
    *(bytes<0>*)<sym> = t817;

    // 0x141c3cd8f: lea edx, [r8 + r14]
    *(bytes<0>*)<sym> = t818;

    // 0x141c3cd99: and edx, r11d
    *(bytes<0>*)<sym> = t819;

    // 0x141c3cd9c: neg eax
    *(bytes<0>*)<sym> = t820;

    // 0x141c3cd9e: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t821;

    // 0x141c3cda2: add r10d, 0x9099fd7
    *(bytes<0>*)<sym> = t822;

    // 0x141c3cda9: and r10d, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x141c3cdb3: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xef;
    *(uint64_t*)0x7fff001fee88 = v17865;

    // 0x141c3cdc1: and r12d, 0xea90871
    *(bytes<0>*)<sym> = t824;

    // 0x141c3cdca: cmp edx, r14d
    *(bytes<0>*)<sym> = t825;

    // 0x141c3cdd3: cmp r10d, edx
    *(bytes<0>*)<sym> = t826;

    // 0x141c3cdda: add r13d, ebx
    *(bytes<0>*)<sym> = t827;

    // 0x141c3cde3: lea edx, [r9 + r13]
    *(bytes<0>*)<sym> = t828;

    // 0x141c3cde9: and eax, r11d
    *(bytes<0>*)<sym> = t829;

    // 0x141c3cdec: sub edx, r12d
    *(bytes<0>*)<sym> = t830;

    // 0x141c3cdef: sub edx, r14d
    *(bytes<0>*)<sym> = t831;

    // 0x141c3cdf2: and r11d, edx
    *(bytes<0>*)<sym> = t832;

    // 0x141c3ce0b: cmp eax, r9d
    *(bytes<0>*)<sym> = t833;

    // 0x141c3ce12: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = t834;

    // 0x141c3ce23: cmp r11d, eax
    *(bytes<0>*)<sym> = t835;

    // 0x141c3ce29: add r12d, r14d
    *(bytes<0>*)<sym> = t836;

    // 0x141c3ce2c: neg r12d
    *(bytes<0>*)<sym> = t837;

    // 0x141c3ce2f: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = t838;

    // 0x141c3ce58: movzx eax, bl
    *(bytes<0>*)<sym> = t839;
    *(bytes<0>*)<sym> = t840;

    // 0x141c3ce62: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fee27 = t841;
    *(uint8_t*)0x7fff001fee26 = t842;
    *(uint8_t*)0x7fff001fee25 = t843;
    *(uint8_t*)0x7fff001fee24 = t844;
    *(uint8_t*)0x7fff001fee23 = t845;
    *(uint8_t*)0x7fff001fee22 = t846;
    *(uint8_t*)0x7fff001fee21 = t847;
    *(uint64_t*)0x7fff001fee20 = v19184;

    // 0x141c3ce8a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001feec0 = v19242;

    // 0x141c3ceed: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fee4f = 0xa;
    *(uint8_t*)0x7fff001fee4e = 0xac;
    *(uint8_t*)0x7fff001fee4d = 0x57;
    *(uint8_t*)0x7fff001fee4c = 0x24;
    *(uint8_t*)0x7fff001fee4b = 0x11;
    *(uint8_t*)0x7fff001fee4a = 0xf7;
    *(uint8_t*)0x7fff001fee49 = 0xac;
    *(uint64_t*)0x7fff001fee48 = v19353;

    // 0x141c3cfbb: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fef0b = 0x23;

    // 0x141c3d003: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x536e1b8e7fc48fb9;

    // 0x141c3d07a: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fef0a = 0x98;

    // 0x141c3d08a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v19837;

    // 0x141c3d0b9: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef0d = 0x1;

    // 0x141c3d0e8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001feed7 = 0x92;
    *(uint8_t*)0x7fff001feed6 = 0x6a;
    *(uint8_t*)0x7fff001feed5 = 0x54;
    *(uint8_t*)0x7fff001feed4 = 0x60;
    *(uint8_t*)0x7fff001feed3 = 0x43;
    *(uint8_t*)0x7fff001feed2 = 0xfd;
    *(uint8_t*)0x7fff001feed1 = 0x7a;
    *(uint64_t*)0x7fff001feed0 = v19939;

    // 0x141c3d0f0: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fee5f = t848;
    *(uint8_t*)0x7fff001fee5e = t849;
    *(uint8_t*)0x7fff001fee5d = t850;
    *(uint8_t*)0x7fff001fee5c = t851;
    *(uint8_t*)0x7fff001fee5b = t852;
    *(uint8_t*)0x7fff001fee5a = t853;
    *(uint8_t*)0x7fff001fee59 = t854;
    *(uint64_t*)0x7fff001fee58 = v19952;

    // 0x141c3d102: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fee3f = t855;
    *(uint8_t*)0x7fff001fee3e = t856;
    *(uint8_t*)0x7fff001fee3d = t857;
    *(uint8_t*)0x7fff001fee3c = t858;
    *(uint8_t*)0x7fff001fee3b = t859;
    *(uint8_t*)0x7fff001fee3a = t860;
    *(uint8_t*)0x7fff001fee39 = t861;
    *(uint64_t*)0x7fff001fee38 = v19967;

    // 0x141c3d110: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19980;

    // 0x141c3d11e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v19993;

    // 0x141c3d12c: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v20006;

    // 0x141c3d148: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001fede7 = v17392;
    *(uint8_t*)0x7fff001fede6 = v17393;
    *(uint8_t*)0x7fff001fede5 = v17394;
    *(uint8_t*)0x7fff001fede4 = v17395;
    *(uint8_t*)0x7fff001fede3 = v17396;
    *(uint8_t*)0x7fff001fede2 = v17397;
    *(uint8_t*)0x7fff001fede1 = v17398;
    *(uint64_t*)0x7fff001fede0 = v20021;

    // 0x141c3d163: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef0e = 0x1;

    // 0x141c3d19a: movdqu xmm0, xmmword ptr [rcx + r11]
    *(bytes<0>*)<sym> = t862;

    // 0x141c3d1b7: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef0f = 0x1;

    // 0x141c3d1cf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v20163;

    // 0x141c3d30c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fee9f = 0x48;
    *(uint8_t*)0x7fff001fee9e = 0x93;
    *(uint8_t*)0x7fff001fee9d = 0xa5;
    *(uint8_t*)0x7fff001fee9c = 0xfd;
    *(uint8_t*)0x7fff001fee9b = 0x15;
    *(uint8_t*)0x7fff001fee9a = 0xc2;
    *(uint8_t*)0x7fff001fee99 = 0x9c;
    *(uint64_t*)0x7fff001fee98 = v19833;

    // 0x141c3d320: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v20572;

    // 0x141c3d361: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fee57 = 0x25;
    *(uint8_t*)0x7fff001fee56 = 0x1e;
    *(uint8_t*)0x7fff001fee55 = 0x10;
    *(uint8_t*)0x7fff001fee54 = 0xa3;
    *(uint8_t*)0x7fff001fee53 = 0x53;
    *(uint8_t*)0x7fff001fee52 = 0x8;
    *(uint8_t*)0x7fff001fee51 = 0xc0;
    *(uint64_t*)0x7fff001fee50 = v20656;

    // 0x141c3d36e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v20319;

    // 0x141c3d3e0: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v20815;

    // 0x141c3d409: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v20866;

    // 0x141c3d41e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd0463e6eee231cb9;

    // 0x141c3d429: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fedef = v15016;
    *(uint8_t*)0x7fff001fedee = v15017;
    *(uint8_t*)0x7fff001feded = v15018;
    *(uint8_t*)0x7fff001fedec = v15019;
    *(uint8_t*)0x7fff001fedeb = v15020;
    *(uint8_t*)0x7fff001fedea = v15021;
    *(uint8_t*)0x7fff001fede9 = v15022;
    *(uint8_t*)0x7fff001fede7 = v20026;
    *(uint8_t*)0x7fff001fede6 = v20027;
    *(uint8_t*)0x7fff001fede5 = v20028;
    *(uint8_t*)0x7fff001fede4 = v20029;
    *(uint8_t*)0x7fff001fede3 = v20030;
    *(uint8_t*)0x7fff001fede2 = v20031;
    *(uint8_t*)0x7fff001fede1 = v20032;
    *(uint128_t*)0x7fff001fede0 = v20111;

    // 0x141c3d46d: mov dword ptr [rcx + r10], r12d
    *(uint32_t*)0x7fff001fede0 = 0x490153ad;

    // 0x141c3d47d: mov qword ptr [r10 + rcx], r12
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0x45;
    *(uint8_t*)0x7fff001fede5 = 0x1f;
    *(uint8_t*)0x7fff001fede4 = 0xbf;
    *(uint8_t*)0x7fff001fede3 = 0x2a;
    *(uint8_t*)0x7fff001fede2 = 0xef;
    *(uint8_t*)0x7fff001fede1 = 0x5c;
    *(uint64_t*)0x7fff001fede0 = v20986;

    // 0x141c3d495: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb616f53ef91c722e;

    // 0x141c3d49c: mov byte ptr [rbp - 0xc], r9b
    *(uint8_t*)0x7fff001fef04 = 0x0;

    // 0x141c3d4f2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7a55ba1e61faba43;

    // 0x141c3d571: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001feee7 = 0x34;
    *(uint8_t*)0x7fff001feee6 = 0xb4;
    *(uint8_t*)0x7fff001feee5 = 0x47;
    *(uint8_t*)0x7fff001feee4 = 0x2e;
    *(uint8_t*)0x7fff001feee3 = 0x75;
    *(uint8_t*)0x7fff001feee2 = 0x6b;
    *(uint8_t*)0x7fff001feee1 = 0x56;
    *(uint64_t*)0x7fff001feee0 = v21270;

    // 0x141c3d62d: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fef2f = 0x34;
    *(uint8_t*)0x7fff001fef2e = 0xb4;
    *(uint8_t*)0x7fff001fef2d = 0x47;
    *(uint8_t*)0x7fff001fef2c = 0x2e;
    *(uint8_t*)0x7fff001fef2b = 0x75;
    *(uint8_t*)0x7fff001fef2a = 0x6b;
    *(uint8_t*)0x7fff001fef29 = 0x56;
    *(uint64_t*)0x7fff001fef28 = v21515;

    // 0x141c3d630: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fef37 = t863;
    *(uint8_t*)0x7fff001fef36 = t864;
    *(uint8_t*)0x7fff001fef35 = t865;
    *(uint8_t*)0x7fff001fef34 = t866;
    *(uint8_t*)0x7fff001fef33 = t867;
    *(uint8_t*)0x7fff001fef32 = t868;
    *(uint8_t*)0x7fff001fef31 = t869;
    *(uint64_t*)0x7fff001fef30 = v21505;

    // 0x141c3d655: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v21259;

    // 0x141c3d667: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fef5f = t870;
    *(uint8_t*)0x7fff001fef5e = t871;
    *(uint8_t*)0x7fff001fef5d = t872;
    *(uint8_t*)0x7fff001fef5c = t873;
    *(uint8_t*)0x7fff001fef5b = t874;
    *(uint8_t*)0x7fff001fef5a = t875;
    *(uint8_t*)0x7fff001fef59 = t876;
    *(uint64_t*)0x7fff001fef58 = v21591;

    // 0x141c3d6d9: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001ff01f = t877;
    *(uint8_t*)0x7fff001ff01e = t878;
    *(uint8_t*)0x7fff001ff01d = t879;
    *(uint8_t*)0x7fff001ff01c = t880;
    *(uint8_t*)0x7fff001ff01b = t881;
    *(uint8_t*)0x7fff001ff01a = t882;
    *(uint8_t*)0x7fff001ff019 = t883;
    *(uint64_t*)0x7fff001ff018 = v21723;

    // 0x141c3d6f8: mov qword ptr [r15 + 0x100], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v21758;

    // 0x141c3d70a: mov qword ptr [r15 + 0x120], r11
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v21781;

    // 0x141c3d73a: mov qword ptr [r15 + 0x158], rdi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v21828;

    // 0x141c3d741: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t884;

    // 0x141c3d7b2: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001ff097 = t885;
    *(uint8_t*)0x7fff001ff096 = t886;
    *(uint8_t*)0x7fff001ff095 = t887;
    *(uint8_t*)0x7fff001ff094 = t888;
    *(uint8_t*)0x7fff001ff093 = t889;
    *(uint8_t*)0x7fff001ff092 = t890;
    *(uint8_t*)0x7fff001ff091 = t891;
    *(uint64_t*)0x7fff001ff090 = v21999;

    // 0x141c3d7ba: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001ff08f = t892;
    *(uint8_t*)0x7fff001ff08e = t893;
    *(uint8_t*)0x7fff001ff08d = t894;
    *(uint8_t*)0x7fff001ff08c = t895;
    *(uint8_t*)0x7fff001ff08b = t896;
    *(uint8_t*)0x7fff001ff08a = t897;
    *(uint8_t*)0x7fff001ff089 = t898;
    *(uint64_t*)0x7fff001ff088 = v21991;

    // 0x141c3d80f: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001ff09f = t899;
    *(uint8_t*)0x7fff001ff09e = t900;
    *(uint8_t*)0x7fff001ff09d = t901;
    *(uint8_t*)0x7fff001ff09c = t902;
    *(uint8_t*)0x7fff001ff09b = t903;
    *(uint8_t*)0x7fff001ff09a = t904;
    *(uint8_t*)0x7fff001ff099 = t905;
    *(uint64_t*)0x7fff001ff098 = v22116;

    // 0x141c3d83d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff0c7 = 0x12;
    *(uint8_t*)0x7fff001ff0c6 = 0xa8;
    *(uint8_t*)0x7fff001ff0c5 = 0x47;
    *(uint8_t*)0x7fff001ff0c4 = 0x11;
    *(uint8_t*)0x7fff001ff0c3 = 0x89;
    *(uint8_t*)0x7fff001ff0c2 = 0xdf;
    *(uint8_t*)0x7fff001ff0c1 = 0xbc;
    *(uint64_t*)0x7fff001ff0c0 = v22159;

    // 0x14039eda0: call 0x14038d18e
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x39;
    *(uint8_t*)0x7fff001fef21 = 0xed;
    *(uint64_t*)0x7fff001fef20 = 0x14039eda5;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t906;
```
