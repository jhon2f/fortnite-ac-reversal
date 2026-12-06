# Devirtualized pseudocode — chain driver_14046619d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046619d` |
| seed | `0x797ca256c22a5530` |
| insns_emulated | `2202` |
| expected_insns | `2071` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2016 |
| raw mem_writes | 1690 |
| stmts after lifting | 3706 |
| constant-only writes before fold | 2319 |
| constant-only writes after fold  | 2319 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1676 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v6027 * v6186)
    t2 = zext<?>(v6231)
    t3 = zext<?>(v6234)
    t4 = zext<?>(v6251)
    t5 = zext<?>(v6254)
    t6 = (v6262 >> 0x1e)
    t7 = zext<?>(v6284)
    t8 = zext<?>(v6287)
    t9 = concat(0x0, (((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v6330)
   t11 = zext<?>(v6339)
   t12 = (v6340 << 0x1e)
   t13 = (v6255 | v6344)
   t14 = zext<?>(v6358)
   t15 = (v6366 >> 0x3c)
   t16 = concat(0x0, (0xc + extract<7:0>(v6368)))
   t17 = concat(extract<63:8>(v6368), (((~(v6403) & ~(v6407)) == 1) ? 0x1 : 0x0))
   t18 = concat(extract<63:8>(v6331), ((v6416 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6416 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6416 == 1) ? 0x1 : 0x0)) | (((~(v6403) & ~(v6407)) == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6416 == 1) ? 0x1 : 0x0)) | (((~(v6403) & ~(v6407)) == 1) ? 0x1 : 0x0)) + (0xc + extract<7:0>(v6368))))
   t22 = zext<?>(v6443)
   t23 = (v6444 << 0x3c)
   t24 = (v6351 & v6453)
   t25 = (v6455 | v6446)
   t26 = (v6462 + v6469)
   t27 = zext<?>(v6670)
   t28 = zext<?>(v6673)
   t29 = concat(0x0, (((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v6716)
   t31 = zext<?>(v6719)
   t32 = (v6720 << 0x1e)
   t33 = (v6674 | v6730)
   t34 = zext<?>(v6744)
   t35 = concat(0x0, (0x3 + extract<7:0>(v6759)))
   t36 = concat(extract<63:8>(v6745), (((~(v6771) & ~(v6775)) == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v6717), ((v6784 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, (((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6771) & ~(v6775)) == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, ((((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6771) & ~(v6775)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v6759))))
   t41 = zext<?>(v6811)
   t42 = (v6812 << 0x3c)
   t43 = (v6737 & v6821)
   t44 = (v6823 + v6814)
   t45 = (v6830 + v6986)
   t46 = zext<?>(v7050)
   t47 = zext<?>(v7053)
   t48 = concat(0x0, (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v7096)
   t50 = zext<?>(v7099)
   t51 = (v7100 << 0x1e)
   t52 = (v7054 | v7110)
   t53 = zext<?>(v7124)
   t54 = concat(0x0, (0x7 + extract<7:0>(v6759)))
   t55 = concat(extract<63:8>(v7110), (((~(v7149) & ~(v7153)) == 1) ? 0x1 : 0x0))
   t56 = concat(extract<63:8>(v7097), ((v7162 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, ((((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, (((((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)) | (((~(v7149) & ~(v7153)) == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, ((((((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)) | (((~(v7149) & ~(v7153)) == 1) ? 0x1 : 0x0)) + (0x7 + extract<7:0>(v6759))))
   t60 = zext<?>(v7189)
   t61 = (v7190 << 0x3c)
   t62 = (v7117 & v7199)
   t63 = (v7201 + v7192)
   t64 = (v7208 + v7356)
   t65 = zext<?>(v7390)
   t66 = zext<?>(v7399)
   t67 = concat(0x0, (((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v7433)
   t69 = zext<?>(v7442)
   t70 = zext<?>(v7451)
   t71 = (v7443 << 0x1e)
   t72 = (v7400 | v7459)
   t73 = concat(0x0, (0xe + v6383))
   t74 = concat(extract<63:8>(v7459), (((~(v7490) & ~(v7494)) == 1) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v7434), ((v7544 == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, ((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) & ((v7544 == 1) ? 0x1 : 0x0)))
   t77 = concat(0x0, (((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) & ((v7544 == 1) ? 0x1 : 0x0)) | (((~(v7490) & ~(v7494)) == 1) ? 0x1 : 0x0)))
   t78 = concat(0x0, ((((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) & ((v7544 == 1) ? 0x1 : 0x0)) | (((~(v7490) & ~(v7494)) == 1) ? 0x1 : 0x0)) + (0xe + v6383)))
   t79 = (v7466 & v7570)
   t80 = zext<?>(v7580)
   t81 = (v7581 << 0x3c)
   t82 = (v7572 + v7583)
   t83 = (v7590 + v7356)
   t84 = (v8408 & v8406)
   t85 = (0x30 + v8389)
   t86 = (v8417 & v8406)
   t87 = (v8426 >> 0x25)
   t88 = zext<?>(v8443)
   t89 = zext<?>(v8446)
   t90 = (v8447 << 0x25)
   t91 = (v8455 | v8419)
   t92 = concat(extract<63:8>(v8419), 0x0)
   t93 = (v8526 - v8462)
   t94 = (v8568 * v8391)
   t95 = (v8585 >> 0x25)
   t96 = (v8570 + 0x14)
   t97 = (v8594 & v8406)
   t98 = zext<?>(v8617)
   t99 = (v8618 << 0x25)
  t100 = (v8626 | v8602)
  t101 = (v8640 - v8633)
  t102 = (v8389 + 0x38)
  t103 = (v8665 & v8406)
  t104 = zext<?>(v8688)
  t105 = (v8689 << 0x25)
  t106 = (v8697 | v8673)
  t107 = (v8852 - v8704)
  t108 = (v10517 ^ v10513)
  t109 = (v10519 * v10513)
  t110 = (v10530 >> 0x3c)
  t111 = (v10556 >> 0x20)
  t112 = zext<?>(v10567)
  t113 = (v10560 >> (zext<64>(extract<7:0>(v10532)) & 0x3f))
  t114 = (v10589 ^ v10587)
  t115 = (v10591 * v10587)
  t116 = (v10602 >> 0x3c)
  t117 = (v10611 >> 0x20)
  t118 = zext<?>(v10622)
  t119 = (v10615 >> (zext<64>(extract<7:0>(v10604)) & 0x3f))
  t120 = (v10570 ^ v10526)
  t121 = (v10632 * v10513)
  t122 = (v10625 ^ v10598)
  t123 = (v10643 * v10587)
  t124 = (v10639 ^ v10650)
  t125 = (v10663 ^ v10661)
  t126 = (v10665 * v10661)
  t127 = (v10676 >> 0x3c)
  t128 = (v10685 >> 0x20)
  t129 = zext<?>(v10696)
  t130 = (v10689 >> (zext<64>(extract<7:0>(v10678)) & 0x3f))
  t131 = (v10706 ^ v10654)
  t132 = (v10699 ^ v10672)
  t133 = (v10715 * v10661)
  t134 = (v10722 ^ v10650)
  t135 = (v10733 ^ v10726)
  t136 = concat(extract<63:8>(v10726), 0x1)
  t137 = (v10742 | v10708)
  t138 = concat(extract<63:8>(v10598), ((v10817 == 1) ? 0x1 : 0x0))
  t139 = (v10834 ^ v10832)
  t140 = (v10836 * v10832)
  t141 = (v10847 >> 0x3c)
  t142 = (v10856 >> 0x20)
  t143 = zext<?>(v10867)
  t144 = (v10860 >> (zext<64>(extract<7:0>(v10849)) & 0x3f))
  t145 = (v10870 ^ v10843)
  t146 = (v10877 * v10832)
  t147 = concat(extract<63:8>(v10598), (((v10817 == 1) ? 0x1 : 0x0) & 0x1))
  t148 = (v10884 ^ v10650)
  t149 = (v10902 ^ v10895)
  t150 = concat(0x0, ((v10916 == 1) ? 0x1 : 0x0))
  t151 = (v10935 ^ v10933)
  t152 = (v10937 * v10933)
  t153 = (v10948 >> 0x3c)
  t154 = (v10957 >> 0x20)
  t155 = zext<?>(v10968)
  t156 = (v10961 >> (zext<64>(extract<7:0>(v10950)) & 0x3f))
  t157 = zext<?>(v10979)
  t158 = zext<?>(v10982)
  t159 = (v10971 ^ v10944)
  t160 = (v11003 * v10933)
  t161 = (v11010 ^ v10650)
  t162 = (v11032 - v10780)
  t163 = (v11034 - v10799)
  t164 = (v11063 + v11055)
  t165 = (v11065 * v10990)
  t166 = concat(extract<63:8>(v10990), 0x0)
  t167 = zext<?>(v11297)
  t168 = concat(extract<63:8>(v11298), 0x0)
  t169 = (v11307 + v11291)
  t170 = (v11309 + v11042)
  t171 = (v11325 - v11317)
  t172 = (v11543 - v11291)
  t173 = (v11567 + v11559)
  t174 = (v11317 + v9356)
  t175 = (v11593 + v11585)
  t176 = (v11665 * v11724)
  t177 = (v11754 - v11630)
  t178 = (v11764 + v11756)
  t179 = (v11766 * v11724)
  t180 = (v11776 + v11784)
  t181 = (v11803 | v10812)
  t182 = concat(0x7b567b3d614329, ((v11810 == 0) ? 0x1 : 0x0))
  t183 = concat(0x7b567b3d614329, (((v11810 == 0) ? 0x1 : 0x0) & 0x5a))
  t184 = zext<?>(v11829)
  t185 = (v11841 * v11832)
  t186 = (v11845 + v8892)
  t187 = (v11918 * v11724)
  t188 = (v12179 * v8391)
  t189 = (v12181 * v11832)
  t190 = (v12185 + v8570)
  t191 = (v12199 * v11724)
  t192 = (v12487 + v11014)
  t193 = (v12495 - v12515)
  t194 = (v12535 + v12527)
  t195 = (v12537 * v12545)
  t196 = (v12547 + v12519)
  t197 = (v12457 - v12551)
  t198 = (v12865 * v12545)
  t199 = (v12855 - v12873)
  t200 = (v12885 + v12877)
  t201 = (v12905 + v12899)
  t202 = (v12941 + v12873)
  t203 = (v12973 + v12965)
  t204 = (v12975 + v12330)
  t205 = (v13159 * v13157)
  t206 = (v13165 >> 0x20)
  t207 = (v13174 >> 0x3c)
  t208 = (v13167 >> (zext<64>(extract<7:0>(v13176)) & 0x3f))
  t209 = (v13183 ^ v13161)
  t210 = (v13192 * v13157)
  t211 = (v13199 ^ v13153)
  t212 = (v13155 << 0x30)
  t213 = (v13210 | v13049)
  t214 = (v13224 * v13203)
  t215 = -(v13226)
  t216 = (v13242 * v13203)
  t217 = (v13248 ^ v13153)
  t218 = (v13250 ^ v13244)
  t219 = (v13264 * v13203)
  t220 = (v13270 - v13266)
  t221 = (v13336 * v13334)
  t222 = (v13342 >> 0x20)
  t223 = (v13351 >> 0x3c)
  t224 = (v13344 >> (zext<64>(extract<7:0>(v13353)) & 0x3f))
  t225 = (v13360 ^ v13338)
  t226 = (v13367 * v13334)
  t227 = (v13374 ^ v13332)
  t228 = (v13385 * v13378)
  t229 = (v13391 ^ v13387)
  t230 = (v13400 * v13378)
  t231 = (v13406 ^ v13402)
  t232 = (v13415 * v13378)
  t233 = (v13421 ^ v13417)
  t234 = (v13440 * v13330)
  t235 = extract<127:64>((zext<?>(v13440) * zext<?>(v13330)))
  t236 = extract<63:0>(bvudiv(concat(v13443, v13442), 0x0))
  t237 = extract<63:0>(bvurem(concat(v13443, v13442), 0x0))
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v6214)
  t323 = extract<55:48>(v6214)
  t324 = extract<47:40>(v6214)
  t325 = extract<39:32>(v6214)
  t326 = extract<31:24>(v6214)
  t327 = extract<23:16>(v6214)
  t328 = extract<15:8>(v6214)
  t329 = extract<31:0>(v6186)
  t330 = (v6231 & 0x3fffffff)
  t331 = extract<31:24>(v6234)
  t332 = extract<23:16>(v6234)
  t333 = extract<15:8>(v6234)
  t334 = extract<7:0>(v6234)
  t335 = extract<31:0>((v6163 + v6186))
  t336 = (v6251 & 0x3fffffff)
  t337 = extract<63:56>(v6186)
  t338 = extract<55:48>(v6186)
  t339 = extract<47:40>(v6186)
  t340 = extract<39:32>(v6186)
  t341 = extract<31:24>(v6186)
  t342 = extract<23:16>(v6186)
  t343 = extract<15:8>(v6186)
  t344 = extract<31:0>(v6277)
  t345 = (v6284 & 0x3fffffff)
  t346 = extract<31:24>(v6287)
  t347 = extract<23:16>(v6287)
  t348 = extract<15:8>(v6287)
  t349 = (v6234 - v6254)
  t350 = (0x1eba19d5 + extract<31:0>(v6328))
  t351 = extract<31:0>((v6331 + v6277))
  t352 = (v6339 & 0x3fffffff)
  t353 = extract<63:56>(v6368)
  t354 = extract<55:48>(v6368)
  t355 = extract<47:40>(v6368)
  t356 = extract<39:32>(v6368)
  t357 = extract<31:24>(v6368)
  t358 = extract<23:16>(v6368)
  t359 = extract<15:8>(v6368)
  t360 = (v6287 - v6358)
  t361 = (v6330 & 0x3fffffff)
  t362 = ((((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6416 == 1) ? 0x1 : 0x0)) | (((~(v6403) & ~(v6407)) == 1) ? 0x1 : 0x0)) + (0xc + extract<7:0>(v6368)))
  t363 = zext<?>(v6442)
  t364 = extract<31:0>((v6647 + v6668))
  t365 = (v6670 & 0x3fffffff)
  t366 = (0x1c9b2a9e - v6673)
  t367 = extract<31:0>((v6714 + v6277))
  t368 = (0xc64ccf38 + v6716)
  t369 = (v6719 & 0x3fffffff)
  t370 = (0x64ccf38 - v6744)
  t371 = (v6716 & 0x3fffffff)
  t372 = ((((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6771) & ~(v6775)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v6759)))
  t373 = zext<?>(v6810)
  t374 = extract<31:0>((v6976 + v7048))
  t375 = (v7050 & 0x3fffffff)
  t376 = (0x2f1951f5 - v7053)
  t377 = extract<31:0>((v7094 + v6277))
  t378 = (0xdcc0120d + v7096)
  t379 = (v7099 & 0x3fffffff)
  t380 = (0x1cc0120d - v7124)
  t381 = (v7096 & 0x3fffffff)
  t382 = ((((((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)) | (((~(v7149) & ~(v7153)) == 1) ? 0x1 : 0x0)) + (0x7 + extract<7:0>(v6759)))
  t383 = zext<?>(v7188)
  t384 = (extract<31:0>(v7388) + 0x3887fc09)
  t385 = (v7390 & 0x3fffffff)
  t386 = (v6234 - v7399)
  t387 = (0xa7fff7e0 + extract<31:0>(v7431))
  t388 = (extract<31:0>(v6277) + v7433)
  t389 = (0x3fffffff & v7442)
  t390 = (v6287 - v7451)
  t391 = extract<63:56>(v7524)
  t392 = extract<55:48>(v7524)
  t393 = extract<47:40>(v7524)
  t394 = extract<39:32>(v7524)
  t395 = extract<31:24>(v7524)
  t396 = extract<23:16>(v7524)
  t397 = extract<15:8>(v7524)
  t398 = (v7433 & 0x3fffffff)
  t399 = ((((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) & ((v7544 == 1) ? 0x1 : 0x0)) | (((~(v7490) & ~(v7494)) == 1) ? 0x1 : 0x0)) + (0xe + v6383))
  t400 = zext<?>(v7579)
  t401 = extract<63:56>(v8362)
  t402 = extract<55:48>(v8362)
  t403 = extract<47:40>(v8362)
  t404 = extract<39:32>(v8362)
  t405 = extract<31:24>(v8362)
  t406 = extract<23:16>(v8362)
  t407 = extract<15:8>(v8362)
  t408 = extract<63:56>(v8391)
  t409 = extract<55:48>(v8391)
  t410 = extract<47:40>(v8391)
  t411 = extract<39:32>(v8391)
  t412 = extract<31:24>(v8391)
  t413 = extract<23:16>(v8391)
  t414 = extract<15:8>(v8391)
  t415 = (v8419 - v8410)
  t416 = extract<31:0>(v8428)
  t417 = (v8443 + zext<?>(v8437))
  t418 = extract<63:56>(v8570)
  t419 = extract<55:48>(v8570)
  t420 = extract<47:40>(v8570)
  t421 = extract<39:32>(v8570)
  t422 = extract<31:24>(v8570)
  t423 = extract<23:16>(v8570)
  t424 = extract<15:8>(v8570)
  t425 = (v8602 - 0x14)
  t426 = (extract<31:0>(v8587) + zext<?>(v8611))
  t427 = (v8673 - 0x38)
  t428 = (extract<31:0>(v8428) + zext<?>(v8682))
  t429 = extract<63:56>(v9369)
  t430 = extract<55:48>(v9369)
  t431 = extract<47:40>(v9369)
  t432 = extract<39:32>(v9369)
  t433 = extract<31:24>(v9369)
  t434 = extract<23:16>(v9369)
  t435 = extract<15:8>(v9369)
  t436 = extract<63:56>(v9382)
  t437 = extract<55:48>(v9382)
  t438 = extract<47:40>(v9382)
  t439 = extract<39:32>(v9382)
  t440 = extract<31:24>(v9382)
  t441 = extract<23:16>(v9382)
  t442 = extract<15:8>(v9382)
  t443 = extract<63:56>(v9395)
  t444 = extract<55:48>(v9395)
  t445 = extract<47:40>(v9395)
  t446 = extract<39:32>(v9395)
  t447 = extract<31:24>(v9395)
  t448 = extract<23:16>(v9395)
  t449 = extract<15:8>(v9395)
  t450 = extract<63:56>(v9421)
  t451 = extract<55:48>(v9421)
  t452 = extract<47:40>(v9421)
  t453 = extract<39:32>(v9421)
  t454 = extract<31:24>(v9421)
  t455 = extract<23:16>(v9421)
  t456 = extract<15:8>(v9421)
  t457 = extract<31:0>(v10532)
  t458 = extract<31:0>(v10604)
  t459 = extract<31:0>(v10678)
  t460 = extract<63:56>(v10812)
  t461 = extract<55:48>(v10812)
  t462 = extract<47:40>(v10812)
  t463 = extract<39:32>(v10812)
  t464 = extract<31:24>(v10812)
  t465 = extract<23:16>(v10812)
  t466 = extract<15:8>(v10812)
  t467 = extract<31:0>(v10849)
  t468 = extract<63:56>(v10911)
  t469 = extract<55:48>(v10911)
  t470 = extract<47:40>(v10911)
  t471 = extract<39:32>(v10911)
  t472 = extract<31:24>(v10911)
  t473 = extract<23:16>(v10911)
  t474 = extract<15:8>(v10911)
  t475 = extract<31:0>(v10950)
  t476 = (((v10817 == 1) ? 0x1 : 0x0) & 0x1)
  t477 = zext<?>(v10978)
  t478 = (extract<31:0>(v10931) & v10979)
  t479 = extract<63:56>(v10983)
  t480 = extract<55:48>(v10983)
  t481 = extract<47:40>(v10983)
  t482 = extract<39:32>(v10983)
  t483 = extract<31:24>(v10982)
  t484 = extract<23:16>(v10982)
  t485 = extract<15:8>(v10982)
  t486 = extract<63:56>(v11014)
  t487 = extract<55:48>(v11014)
  t488 = extract<47:40>(v11014)
  t489 = extract<39:32>(v11014)
  t490 = extract<31:24>(v11014)
  t491 = extract<23:16>(v11014)
  t492 = extract<15:8>(v11014)
  t493 = extract<31:0>(v11295)
  t494 = extract<63:56>(v11607)
  t495 = extract<55:48>(v11607)
  t496 = extract<47:40>(v11607)
  t497 = extract<39:32>(v11607)
  t498 = extract<31:24>(v11607)
  t499 = extract<23:16>(v11607)
  t500 = extract<15:8>(v11607)
  t501 = extract<63:56>(v11735)
  t502 = extract<55:48>(v11735)
  t503 = extract<47:40>(v11735)
  t504 = extract<39:32>(v11735)
  t505 = extract<31:24>(v11735)
  t506 = extract<23:16>(v11735)
  t507 = extract<15:8>(v11735)
  t508 = (((v11810 == 0) ? 0x1 : 0x0) & 0x5a)
  t509 = zext<?>(v11828)
  t510 = extract<63:56>(v11930)
  t511 = extract<55:48>(v11930)
  t512 = extract<47:40>(v11930)
  t513 = extract<39:32>(v11930)
  t514 = extract<31:24>(v11930)
  t515 = extract<23:16>(v11930)
  t516 = extract<15:8>(v11930)
  t517 = extract<63:56>(v12330)
  t518 = extract<55:48>(v12330)
  t519 = extract<47:40>(v12330)
  t520 = extract<39:32>(v12330)
  t521 = extract<31:24>(v12330)
  t522 = extract<23:16>(v12330)
  t523 = extract<15:8>(v12330)
  t524 = extract<63:56>(v12343)
  t525 = extract<55:48>(v12343)
  t526 = extract<47:40>(v12343)
  t527 = extract<39:32>(v12343)
  t528 = extract<31:24>(v12343)
  t529 = extract<23:16>(v12343)
  t530 = extract<15:8>(v12343)
  t531 = extract<63:56>(v11788)
  t532 = extract<55:48>(v11788)
  t533 = extract<47:40>(v11788)
  t534 = extract<39:32>(v11788)
  t535 = extract<31:24>(v11788)
  t536 = extract<23:16>(v11788)
  t537 = extract<15:8>(v11788)
  t538 = extract<63:56>(v11849)
  t539 = extract<55:48>(v11849)
  t540 = extract<47:40>(v11849)
  t541 = extract<39:32>(v11849)
  t542 = extract<31:24>(v11849)
  t543 = extract<23:16>(v11849)
  t544 = extract<15:8>(v11849)
  t545 = extract<63:56>(v12378)
  t546 = extract<55:48>(v12378)
  t547 = extract<47:40>(v12378)
  t548 = extract<39:32>(v12378)
  t549 = extract<31:24>(v12378)
  t550 = extract<23:16>(v12378)
  t551 = extract<15:8>(v12378)
  t552 = extract<63:56>(v12189)
  t553 = extract<55:48>(v12189)
  t554 = extract<47:40>(v12189)
  t555 = extract<39:32>(v12189)
  t556 = extract<31:24>(v12189)
  t557 = extract<23:16>(v12189)
  t558 = extract<15:8>(v12189)
  t559 = extract<63:56>(v12211)
  t560 = extract<55:48>(v12211)
  t561 = extract<47:40>(v12211)
  t562 = extract<39:32>(v12211)
  t563 = extract<31:24>(v12211)
  t564 = extract<23:16>(v12211)
  t565 = extract<15:8>(v12211)
  t566 = extract<63:56>(v12573)
  t567 = extract<55:48>(v12573)
  t568 = extract<47:40>(v12573)
  t569 = extract<39:32>(v12573)
  t570 = extract<31:24>(v12573)
  t571 = extract<23:16>(v12573)
  t572 = extract<15:8>(v12573)
  t573 = extract<63:56>(v13031)
  t574 = extract<55:48>(v13031)
  t575 = extract<47:40>(v13031)
  t576 = extract<39:32>(v13031)
  t577 = extract<31:24>(v13031)
  t578 = extract<23:16>(v13031)
  t579 = extract<15:8>(v13031)
  t580 = extract<63:56>(v13039)
  t581 = extract<55:48>(v13039)
  t582 = extract<47:40>(v13039)
  t583 = extract<39:32>(v13039)
  t584 = extract<31:24>(v13039)
  t585 = extract<23:16>(v13039)
  t586 = extract<15:8>(v13039)
  t587 = extract<63:56>(v13071)
  t588 = extract<55:48>(v13071)
  t589 = extract<47:40>(v13071)
  t590 = extract<39:32>(v13071)
  t591 = extract<31:24>(v13071)
  t592 = extract<23:16>(v13071)
  t593 = extract<15:8>(v13071)
  t594 = extract<63:56>(v13069)
  t595 = extract<55:48>(v13069)
  t596 = extract<47:40>(v13069)
  t597 = extract<39:32>(v13069)
  t598 = extract<31:24>(v13069)
  t599 = extract<23:16>(v13069)
  t600 = extract<15:8>(v13069)
  t601 = extract<63:56>(v13153)
  t602 = extract<55:48>(v13153)
  t603 = extract<47:40>(v13153)
  t604 = extract<39:32>(v13153)
  t605 = extract<31:24>(v13153)
  t606 = extract<23:16>(v13153)
  t607 = extract<15:8>(v13153)
  t608 = extract<63:56>(v13190)
  t609 = extract<55:48>(v13190)
  t610 = extract<47:40>(v13190)
  t611 = extract<39:32>(v13190)
  t612 = extract<31:24>(v13190)
  t613 = extract<23:16>(v13190)
  t614 = extract<15:8>(v13190)
  t615 = extract<63:56>(v13203)
  t616 = extract<55:48>(v13203)
  t617 = extract<47:40>(v13203)
  t618 = extract<39:32>(v13203)
  t619 = extract<31:24>(v13203)
  t620 = extract<23:16>(v13203)
  t621 = extract<15:8>(v13203)
  t622 = (v13408 & v13393)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005094e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409be3ee: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1409be3fb: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1409be423: mov rax, r14
    rax = v2833;

    // 0x1409be426: xor rax, rdx
    rax = v2835;

    // 0x1409be42d: mov rsi, rax
    rsi = v2846;

    // 0x1409be43f: mov r10, rax
    r10 = v2846;

    // 0x1409be44a: shr r10, cl
    r10 = v2880;

    // 0x1409be45a: mov r8, r14
    r8 = v2833;

    // 0x1409be45d: xor r8, rax
    r8 = v2903;

    // 0x1409be464: mov rsi, r8
    rsi = v2914;

    // 0x1409be46b: mov r9, r8
    r9 = v2914;

    // 0x1409be487: mov r11, r9
    r11 = v2962;

    // 0x1409be4a6: mov r9, r14
    r9 = v2833;

    // 0x1409be4a9: xor r9, rdx
    r9 = v2984;

    // 0x1409be4b0: mov rsi, r9
    rsi = v2995;

    // 0x1409be4b7: mov rax, r9
    rax = v2995;

    // 0x1409be4e6: mov r11, r14
    r11 = v2833;

    // 0x1409be4e9: xor r11, rdx
    r11 = v3056;

    // 0x1409be4f0: mov rsi, r11
    rsi = v3067;

    // 0x1409be4f7: mov rbx, r11
    rbx = v3067;

    // 0x1409be531: mov r9, r14
    r9 = v2833;

    // 0x1409be534: xor r9, rax
    r9 = v3150;

    // 0x1409be53b: mov rsi, r9
    rsi = v3161;

    // 0x1409be542: mov r11, r9
    r11 = v3161;

    // 0x1409be576: mov rbx, rax
    rbx = v3236;

    // 0x1409be588: mov r9, rdi
    r9 = v2829;

    // 0x1409be58b: xor r9, rax
    r9 = v3256;

    // 0x1409be592: mov rsi, r9
    rsi = v3267;

    // 0x1409be599: mov rdx, r9
    rdx = v3267;

    // 0x1409be5b8: mov r9, rdi
    r9 = v2829;

    // 0x1409be5bb: xor r9, rax
    r9 = v3311;

    // 0x1409be5c2: mov rsi, r9
    rsi = v3322;

    // 0x1409be5c9: mov r10, r9
    r10 = v3322;

    // 0x1409be5f8: mov r9, rdi
    r9 = v2829;

    // 0x1409be5fb: xor r9, rdx
    r9 = v3382;

    // 0x1409be602: mov rsi, r9
    rsi = v3393;

    // 0x1409be609: mov r11, r9
    r11 = v3393;

    // 0x1409be644: mov r9, rdi
    r9 = v2829;

    // 0x1409be647: xor r9, rax
    r9 = v3473;

    // 0x1409be64e: mov rsi, r9
    rsi = v3484;

    // 0x1409be655: mov r11, r9
    r11 = v3484;

    // 0x1409be67f: mov r11, rcx
    r11 = v3552;

    // 0x1409be68c: mov r9, rdi
    r9 = v2829;

    // 0x1409be68f: xor r9, rax
    r9 = v3556;

    // 0x1409be696: mov rsi, r9
    rsi = v3567;

    // 0x1409be69d: mov rbx, r9
    rbx = v3567;

    // 0x1409be6ae: mov rbp, r11
    rbp = v3600;

    // 0x1409be6c5: mov rax, rbx
    rax = v3631;

    // 0x1409be6c8: sub rax, r8
    rax = v3649;

    // 0x1409be6e2: mov r9, r14
    r9 = v2833;

    // 0x1409be6e5: xor r9, rax
    r9 = v3669;

    // 0x1409be6ec: mov rsi, r9
    rsi = v3680;

    // 0x1409be6f3: mov rdx, r9
    rdx = v3680;

    // 0x1409be712: mov r9, r14
    r9 = v2833;

    // 0x1409be715: mov r15, r14
    r15 = v2833;

    // 0x1409be718: xor r9, rax
    r9 = v3724;

    // 0x1409be71f: mov rsi, r9
    rsi = v3737;

    // 0x1409be726: mov rbx, r9
    rbx = v3737;

    // 0x1409be755: mov r9, r14
    r9 = v2833;

    // 0x1409be758: xor r9, rdx
    r9 = v3797;

    // 0x1409be75f: mov rsi, r9
    rsi = v3808;

    // 0x1409be766: mov r11, r9
    r11 = v3808;

    // 0x1409be7a1: mov r9, r14
    r9 = v2833;

    // 0x1409be7a4: xor r9, rax
    r9 = v3888;

    // 0x1409be7ab: mov rsi, r9
    rsi = v3899;

    // 0x1409be7b2: mov r11, r9
    r11 = v3899;

    // 0x1409be7dc: mov r11, rcx
    r11 = v3967;

    // 0x1409be7e9: mov r9, r14
    r9 = v2833;

    // 0x1409be7ec: xor r9, rax
    r9 = v3971;

    // 0x1409be7f3: mov rsi, r9
    rsi = v3982;

    // 0x1409be7fa: mov rbp, r9
    rbp = v3982;

    // 0x1409be822: add r10, r8
    r10 = v3433;

    // 0x1409be825: mov rax, rbp
    rax = v4044;

    // 0x1409be828: sub rax, r10
    rax = v4070;

    // 0x1409be880: mov r14, rax
    r14 = v4221;

    // 0x1409be892: mov r11, r15
    r11 = v3728;

    // 0x1409be895: xor r11, r8
    r11 = v4241;

    // 0x1409be89c: mov rsi, r11
    rsi = v4252;

    // 0x1409be8a3: mov rdx, r11
    rdx = v4252;

    // 0x1409be8ae: shr rdx, cl
    rdx = v4269;

    // 0x1409be8b1: add rbx, r10
    rbx = v4062;

    // 0x1409be8be: mov r9, r15
    r9 = v3728;

    // 0x1409be8c1: xor r9, rax
    r9 = v4293;

    // 0x1409be8c8: mov rsi, r9
    rsi = v4304;

    // 0x1409be8cf: mov rdi, r9
    rdi = v4304;

    // 0x1409be8eb: mov rbp, rbx
    rbp = v4285;

    // 0x1409be8f1: mov r12, rbp
    r12 = v4361;

    // 0x1409be919: mov rdx, r15
    rdx = v3728;

    // 0x1409be91c: xor rdx, rax
    rdx = v4401;

    // 0x1409be923: mov rsi, rdx
    rsi = v4412;

    // 0x1409be92a: mov r9, rdx
    r9 = v4412;

    // 0x1409be95e: mov r9, r15
    r9 = v3728;

    // 0x1409be961: xor r9, rax
    r9 = v4482;

    // 0x1409be968: mov rsi, r9
    rsi = v4493;

    // 0x1409be96f: mov r10, r9
    r10 = v4493;

    // 0x1409be97a: shr r10, cl
    r10 = v4510;

    // 0x1409be9ab: mov rdx, r15
    rdx = v3728;

    // 0x1409be9ae: xor rdx, rax
    rdx = v4577;

    // 0x1409be9b5: mov rsi, rdx
    rsi = v4588;

    // 0x1409be9bc: mov r8, rdx
    r8 = v4588;

    // 0x1409be9dc: mov rax, r8
    rax = v4632;

    // 0x1409be9df: sub rax, rbx
    rax = v4650;

    // 0x1409be9e2: sub rax, r12
    rax = v4652;

    // 0x1409be9fc: mov rdx, r15
    rdx = v3728;

    // 0x1409be9ff: xor rdx, rax
    rdx = v4678;

    // 0x1409bea06: mov rsi, rdx
    rsi = v4689;

    // 0x1409bea0d: mov rdi, rdx
    rdi = v4689;

    // 0x1409bea2c: mov rdx, r15
    rdx = v3728;

    // 0x1409bea2f: xor rdx, rax
    rdx = v4733;

    // 0x1409bea36: mov rsi, rdx
    rsi = v4744;

    // 0x1409bea3d: mov r9, rdx
    r9 = v4744;

    // 0x1409bea84: mov rdx, r15
    rdx = v3728;

    // 0x1409bea87: xor rdx, rax
    rdx = v4836;

    // 0x1409bea8e: mov rsi, rdx
    rsi = v4847;

    // 0x1409bea95: mov r9, rdx
    r9 = v4847;

    // 0x1409beac9: mov r9, r15
    r9 = v3728;

    // 0x1409bead1: xor r9, rax
    r9 = v4917;

    // 0x1409bead8: mov rsi, r9
    rsi = v4939;

    // 0x1409beadf: mov r10, r9
    r10 = v4939;

    // 0x1409beb20: xor r15, rax
    r15 = v5027;

    // 0x1409beb27: mov rsi, r15
    rsi = v5036;

    // 0x1409beb2e: mov r8, r15
    r8 = v5036;

    // 0x1409beb4e: mov rax, r8
    rax = v5080;

    // 0x1409beb51: sub rax, rbx
    rax = v5098;

    // 0x1409beb59: sub rax, r12
    rax = v5100;

    // 0x1409beb61: sub rax, r14
    rax = v5119;

    // 0x1409beb8c: mov rcx, qword ptr [rsp + 8]
    rcx = v2814;

    // 0x1409bebb6: sub rbp, rax
    rbp = v4361;

    // 0x1409bebb9: sub rbp, r13
    rbp = v5226;

    // 0x1409bebc6: add r10, rbp
    r10 = v5242;

    // 0x1409bebd3: mov r8, qword ptr [rsp + 0x18]
    r8 = v2801;

    // 0x1409bebd8: mov rdx, r8
    rdx = v5254;

    // 0x1409bebdb: xor rdx, rax
    rdx = v5252;

    // 0x1409bebe2: mov rsi, rdx
    rsi = v5265;

    // 0x1409bebf4: mov r15, rdx
    r15 = v5265;

    // 0x1409bebf7: mov r14, rcx
    r14 = v5289;

    // 0x1409bec13: mov rdx, r8
    rdx = v5254;

    // 0x1409bec16: xor rdx, rax
    rdx = v5328;

    // 0x1409bec1d: mov rsi, rdx
    rsi = v5339;

    // 0x1409bec24: mov r9, rdx
    r9 = v5339;

    // 0x1409bec27: mov rdi, r14
    rdi = v5299;

    // 0x1409bec55: mov r9, r8
    r9 = v5254;

    // 0x1409bec58: xor r9, rdx
    r9 = v5401;

    // 0x1409bec5f: mov rsi, r9
    rsi = v5412;

    // 0x1409bec66: mov r14, r9
    r14 = v5412;

    // 0x1409bec9a: imul r10, r12
    r10 = v5244;

    // 0x1409becb3: mov r9, r8
    r9 = v5254;

    // 0x1409becb6: mov r10, r8
    r10 = v5254;

    // 0x1409becb9: xor r9, rdx
    r9 = v5525;

    // 0x1409becc0: mov rsi, r9
    rsi = v5538;

    // 0x1409becc7: mov r14, r9
    r14 = v5538;

    // 0x1409becfa: mov rcx, qword ptr [rsp + 0x68]
    rcx = v3236;

    // 0x1409bed01: mov r12, qword ptr [rsp + 0x70]
    r12 = v4015;

    // 0x1409bed11: mov rax, qword ptr [rsp + 0x90]
    rax = v5156;

    // 0x1409bed19: or rax, qword ptr [rsp + 0x98]
    rax = v4788;

    // 0x1409bed21: or r12, rax
    r12 = v5651;

    // 0x1409bed32: mov r9, r10
    r9 = v5529;

    // 0x1409bed55: xor r9, rax
    r9 = v5685;

    // 0x1409bed5c: mov rsi, r9
    rsi = v5694;

    // 0x1409bed63: mov r10, r9
    r10 = v5694;

    // 0x1409bed66: mov rcx, qword ptr [rsp + 8]
    rcx = v5354;

    // 0x1409bed85: mov rax, r10
    rax = v5745;

    // 0x1409bed88: sub rax, rbx
    rax = v5763;

    // 0x1409bed8b: sub rax, qword ptr [rsp + 0x28]
    rax = v5765;

    // 0x1409bed90: sub rax, qword ptr [rsp + 0x30]
    rax = v5773;

    // 0x1409bed95: sub rax, r13
    rax = v5781;

    // 0x1409bed98: mov rsi, qword ptr [rsp + 0x20]
    rsi = v5501;

    // 0x1409bedad: mov r10, qword ptr [rsp + 0x60]
    r10 = v2673;

    // 0x1409bedb2: mov r15, qword ptr [r10]
    r15 = v2710;

    // 0x1409bedb5: add rbx, r15
    rbx = v5819;

    // 0x1409bedbd: add rbx, qword ptr [rsp + 0x40]
    rbx = v5821;

    // 0x1409bedc2: add rbx, r13
    rbx = v5840;

    // 0x1409bedd9: add rax, rcx
    rax = v5866;

    // 0x1409beddc: mov r9, rax
    r9 = v5878;

    // 0x1409bedf3: or rax, r8
    rax = v5727;

    // 0x1409bee16: add rsi, rcx
    rsi = v5941;

    // 0x1409bee19: mov r11, rsi
    r11 = v5943;

    // 0x1409bee2a: add rcx, rdx
    rcx = v5671;

    // 0x1409bee3b: add rsi, r14
    rsi = v5681;

    // 0x1409bee3e: or r8, qword ptr [rsp + 0x88]
    r8 = v5483;

    // 0x1409bee4a: add rsi, rcx
    rsi = v5959;

    // 0x1409bee6a: add rax, rcx
    rax = v6017;

    // 0x1409bee6d: mov rbx, rax
    rbx = v6019;

    // 0x1409bee7a: mov r8, qword ptr [rsp + 0x58]
    r8 = v3728;

    // 0x1409bee7f: mov rdi, r8
    rdi = v6031;

    // 0x1409bee82: xor rdi, rsi
    rdi = v6029;

    // 0x1409bee89: mov rdx, rdi
    rdx = v6042;

    // 0x1409bee90: mov rax, rdi
    rax = v6042;

    // 0x1409beeb4: mov rdi, r8
    rdi = v6031;

    // 0x1409beeb7: mov rbp, r8
    rbp = v6031;

    // 0x1409beeba: xor rdi, rsi
    rdi = v6088;

    // 0x1409beec1: mov rdx, rdi
    rdx = v6101;

    // 0x1409beec8: mov r8, rdi
    r8 = v6101;

    // 0x1409beefa: mov rax, r10
    rax = v5817;

    // 0x1409beefd: mov r10, qword ptr [r10 + 0xc0]
    r10 = v2390;

    // 0x1409bef09: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x1409bef23: imul rbx, rdx
    rbx = t1;

    // 0x1409bef32: mov eax, edx
    rax = t2;

    // 0x1409bef34: and eax, r14d
    rax = t3;

    // 0x1409bef37: mov esi, eax
    rsi = t3;

    // 0x1409bef40: lea edi, [rcx + rdx]
    rdi = t4;

    // 0x1409bef43: and edi, r14d
    rdi = t5;

    // 0x1409bef46: mov rbx, rdx
    rbx = v6186;

    // 0x1409bef49: mov r11, rdx
    r11 = v6186;

    // 0x1409bef51: shr rbx, 0x1e
    rbx = t6;

    // 0x1409bef55: mov eax, ebx
    rax = t7;

    // 0x1409bef57: and eax, r14d
    rax = t8;

    // 0x1409bef5a: mov r9d, eax
    r9 = t8;

    // 0x1409bef64: mov rax, rcx
    rax = v6163;

    // 0x1409bef6f: seta dl
    rdx = t9;

    // 0x1409bef72: add eax, edx
    rax = t10;

    // 0x1409bef74: lea esi, [rax + rbx]
    rsi = t11;

    // 0x1409bef77: mov r8d, esi
    r8 = t11;

    // 0x1409bef7a: shl rsi, 0x1e
    rsi = t12;

    // 0x1409bef7e: or rdi, rsi
    rdi = t13;

    // 0x1409bef81: and r8d, r14d
    r8 = t14;

    // 0x1409bef84: mov rsi, r11
    rsi = v6264;

    // 0x1409bef87: shr rsi, 0x3c
    rsi = t15;

    // 0x1409bef94: add cl, sil
    rcx = t16;

    // 0x1409bef9a: seta sil
    rsi = t17;

    // 0x1409befa3: sete al
    rax = t18;

    // 0x1409befa6: and dl, al
    rdx = t19;

    // 0x1409befa8: or dl, sil
    rdx = t20;

    // 0x1409befab: add dl, cl
    rdx = t21;

    // 0x1409befad: movzx eax, dl
    rax = t22;

    // 0x1409befb0: shl rax, 0x3c
    rax = t23;

    // 0x1409befbe: and rdi, rcx
    rdi = t24;

    // 0x1409befc1: or rdi, rax
    rdi = t25;

    // 0x1409befce: add rdi, rax
    rdi = t26;

    // 0x1409befda: mov rax, qword ptr [rsp + 0x50]
    rax = v3631;

    // 0x1409befe2: sub rax, rdi
    rax = v6493;

    // 0x1409beffc: mov r11, rbp
    r11 = v6092;

    // 0x1409befff: xor r11, r8
    r11 = v6519;

    // 0x1409bf006: mov rdx, r11
    rdx = v6530;

    // 0x1409bf00d: mov rax, r11
    rax = v6530;

    // 0x1409bf02c: mov r11, rbp
    r11 = v6092;

    // 0x1409bf02f: xor r11, r8
    r11 = v6574;

    // 0x1409bf036: mov rdx, r11
    rdx = v6585;

    // 0x1409bf03d: mov rbp, r11
    rbp = v6585;

    // 0x1409bf07a: mov rdx, qword ptr [rsp + 8]
    rdx = v6186;

    // 0x1409bf07f: lea r11d, [rcx + rdx]
    r11 = t27;

    // 0x1409bf083: and r11d, r14d
    r11 = t28;

    // 0x1409bf086: mov r8, rcx
    r8 = v6647;

    // 0x1409bf098: seta dl
    rdx = t29;

    // 0x1409bf09b: lea esi, [rdx + rbx]
    rsi = t30;

    // 0x1409bf09e: add r8d, esi
    r8 = t31;

    // 0x1409bf0a1: mov eax, r8d
    rax = t31;

    // 0x1409bf0a4: shl r8, 0x1e
    r8 = t32;

    // 0x1409bf0a8: or r11, r8
    r11 = t33;

    // 0x1409bf0ab: and eax, r14d
    rax = t34;

    // 0x1409bf0b2: mov r9, qword ptr [rsp + 0x18]
    r9 = v6368;

    // 0x1409bf0b7: add cl, r9b
    rcx = t35;

    // 0x1409bf0bc: seta al
    rax = t36;

    // 0x1409bf0c5: sete sil
    rsi = t37;

    // 0x1409bf0c9: and dl, sil
    rdx = t38;

    // 0x1409bf0cc: or dl, al
    rdx = t39;

    // 0x1409bf0ce: add dl, cl
    rdx = t40;

    // 0x1409bf0d0: movzx eax, dl
    rax = t41;

    // 0x1409bf0d3: shl rax, 0x3c
    rax = t42;

    // 0x1409bf0e1: and r11, rcx
    r11 = t43;

    // 0x1409bf0e4: add r11, rax
    r11 = t44;

    // 0x1409bf0f1: mov r8, qword ptr [rsp + 0x58]
    r8 = v3728;

    // 0x1409bf0f6: mov rax, r8
    rax = v6840;

    // 0x1409bf0f9: xor rax, r10
    rax = v6838;

    // 0x1409bf100: mov rbp, rax
    rbp = v6851;

    // 0x1409bf107: mov rdx, rax
    rdx = v6851;

    // 0x1409bf115: add r12, rdi
    r12 = v6479;

    // 0x1409bf122: mov rdi, r8
    rdi = v6840;

    // 0x1409bf125: xor rdi, rsi
    rdi = v6892;

    // 0x1409bf12c: mov r8, rdi
    r8 = v6903;

    // 0x1409bf133: mov rbp, rdi
    rbp = v6903;

    // 0x1409bf177: sub rax, r12
    rax = v6984;

    // 0x1409bf17f: add r11, rax
    r11 = t45;

    // 0x1409bf188: add r12, r11
    r12 = v7013;

    // 0x1409bf18b: mov rdi, r12
    rdi = v7017;

    // 0x1409bf19c: mov rdx, qword ptr [rsp + 8]
    rdx = v6186;

    // 0x1409bf1a1: lea ebp, [rcx + rdx]
    rbp = t46;

    // 0x1409bf1a4: and ebp, r14d
    rbp = t47;

    // 0x1409bf1a7: mov rsi, rcx
    rsi = v6976;

    // 0x1409bf1b8: seta dl
    rdx = t48;

    // 0x1409bf1bb: lea eax, [rdx + rbx]
    rax = t49;

    // 0x1409bf1be: add esi, eax
    rsi = t50;

    // 0x1409bf1c0: mov r10d, esi
    r10 = t50;

    // 0x1409bf1c3: shl rsi, 0x1e
    rsi = t51;

    // 0x1409bf1c7: or rbp, rsi
    rbp = t52;

    // 0x1409bf1ca: and r10d, r14d
    r10 = t53;

    // 0x1409bf1d1: add cl, r9b
    rcx = t54;

    // 0x1409bf1d7: seta sil
    rsi = t55;

    // 0x1409bf1e0: sete al
    rax = t56;

    // 0x1409bf1e3: and dl, al
    rdx = t57;

    // 0x1409bf1e5: or dl, sil
    rdx = t58;

    // 0x1409bf1e8: add dl, cl
    rdx = t59;

    // 0x1409bf1ea: movzx eax, dl
    rax = t60;

    // 0x1409bf1ed: shl rax, 0x3c
    rax = t61;

    // 0x1409bf1fb: and rbp, rcx
    rbp = t62;

    // 0x1409bf1fe: add rbp, rax
    rbp = t63;

    // 0x1409bf20b: mov r9, qword ptr [rsp + 0x58]
    r9 = v3728;

    // 0x1409bf210: mov r8, r9
    r8 = v7218;

    // 0x1409bf213: xor r8, rsi
    r8 = v7216;

    // 0x1409bf21a: mov rdx, r8
    rdx = v7229;

    // 0x1409bf221: mov rax, r8
    rax = v7229;

    // 0x1409bf240: mov rcx, r9
    rcx = v7218;

    // 0x1409bf243: xor rcx, rsi
    rcx = v7273;

    // 0x1409bf24a: mov rdx, rcx
    rdx = v7284;

    // 0x1409bf251: mov r8, rcx
    r8 = v7284;

    // 0x1409bf254: mov r10, rcx
    r10 = v7284;

    // 0x1409bf286: mov r9, qword ptr [rsp + 0x50]
    r9 = v6986;

    // 0x1409bf28b: add rbp, r9
    rbp = t64;

    // 0x1409bf28e: sub rbp, r11
    rbp = v7358;

    // 0x1409bf291: sub rbp, rdi
    rbp = v7366;

    // 0x1409bf294: mov r13, qword ptr [rsp + 0x98]
    r13 = v4788;

    // 0x1409bf2a0: mov rax, qword ptr [rsp + 8]
    rax = v6186;

    // 0x1409bf2a5: add eax, ecx
    rax = t65;

    // 0x1409bf2a7: and eax, r14d
    rax = t66;

    // 0x1409bf2aa: mov rsi, rcx
    rsi = v7348;

    // 0x1409bf2ba: seta dl
    rdx = t67;

    // 0x1409bf2bd: add esi, edx
    rsi = t68;

    // 0x1409bf2bf: add ebx, esi
    rbx = t69;

    // 0x1409bf2c1: and r14d, ebx
    r14 = t70;

    // 0x1409bf2c4: shl rbx, 0x1e
    rbx = t71;

    // 0x1409bf2c8: or rax, rbx
    rax = t72;

    // 0x1409bf2cf: add cl, byte ptr [rsp + 0x18]
    rcx = t73;

    // 0x1409bf2db: mov r8, qword ptr [rsp + 0x60]
    r8 = v2673;

    // 0x1409bf2e0: mov r10, qword ptr [rsp + 0xa0]
    r10 = v6199;

    // 0x1409bf2ef: mov r10, qword ptr [rsp + 0x28]
    r10 = v5992;

    // 0x1409bf2fb: mov r10, qword ptr [rsp + 0x20]
    r10 = v6214;

    // 0x1409bf307: seta bl
    rbx = t74;

    // 0x1409bf310: sete sil
    rsi = t75;

    // 0x1409bf314: and dl, sil
    rdx = t76;

    // 0x1409bf317: or dl, bl
    rdx = t77;

    // 0x1409bf319: add dl, cl
    rdx = t78;

    // 0x1409bf325: and rax, rcx
    rax = t79;

    // 0x1409bf328: movzx ecx, dl
    rcx = t80;

    // 0x1409bf32b: shl rcx, 0x3c
    rcx = t81;

    // 0x1409bf32f: add rax, rcx
    rax = t82;

    // 0x1409bf332: add rax, r9
    rax = t83;

    // 0x1409bf335: sub rax, r11
    rax = v7598;

    // 0x1409bf338: sub rax, rdi
    rax = v7606;

    // 0x1409bf33b: add rdi, r12
    rdi = v7017;

    // 0x1409bf33e: sub rax, rbp
    rax = v7614;

    // 0x1409bf341: add rdi, rbp
    rdi = v7384;

    // 0x1409bf344: mov r14, qword ptr [rsp + 0x90]
    r14 = v5156;

    // 0x1409bf350: add rdi, rax
    rdi = v7648;

    // 0x1409bf35d: sub rax, rdi
    rax = v7660;

    // 0x1409bf360: mov r9, qword ptr [rsp + 0x88]
    r9 = v5483;

    // 0x1409bf368: imul rax, r9
    rax = v7662;

    // 0x1409bf36c: add rax, rdi
    rax = v7672;

    // 0x1409bf389: mov rbp, qword ptr [rsp + 0xa8]
    rbp = v5727;

    // 0x1409bf395: add rdx, rcx
    rdx = v7696;

    // 0x1409bf3c6: mov r12, qword ptr [rsp + 0x68]
    r12 = v3236;

    // 0x1409bf3cf: sub r15, rax
    r15 = v6483;

    // 0x1409bf3d5: mov r10, qword ptr [rsp + 0x70]
    r10 = v4015;

    // 0x1409bf3de: add rax, rsi
    rax = v7781;

    // 0x1409bf3e1: mov rdx, rax
    rdx = v7785;

    // 0x1409bf3e7: mov rdi, rdx
    rdi = v7795;

    // 0x1409bf3ea: mov r11, qword ptr [rsp + 0x10]
    r11 = v4221;

    // 0x1409bf3f3: mov rcx, qword ptr [rsp + 0xb8]
    rcx = v4632;

    // 0x1409bf3fe: sub rcx, rsi
    rcx = v7813;

    // 0x1409bf401: sub rcx, rdi
    rcx = v7821;

    // 0x1409bf404: mov r8, rcx
    r8 = v7829;

    // 0x1409bf41c: sub r15, rsi
    r15 = v7849;

    // 0x1409bf41f: mov rbx, r13
    rbx = v7382;

    // 0x1409bf426: sub r15, rdi
    r15 = v7857;

    // 0x1409bf429: sub r15, rcx
    r15 = v7871;

    // 0x1409bf439: add rcx, rdi
    rcx = v7807;

    // 0x1409bf440: sub rdx, rcx
    rdx = v7795;

    // 0x1409bf443: sub rdx, rsi
    rdx = v7909;

    // 0x1409bf450: add rdi, rdx
    rdi = v7925;

    // 0x1409bf453: mov r15, r9
    r15 = v7670;

    // 0x1409bf456: imul rdi, r9
    rdi = v7927;

    // 0x1409bf46a: add rcx, rax
    rcx = v7785;

    // 0x1409bf46d: add rcx, rsi
    rcx = v7905;

    // 0x1409bf470: add rcx, rdi
    rcx = v7937;

    // 0x1409bf480: mov r13, rbp
    r13 = v7704;

    // 0x1409bf487: add rax, r8
    rax = v7985;

    // 0x1409bf48a: mov rbp, qword ptr [rsp + 0x60]
    rbp = v2673;

    // 0x1409bf4a0: mov rdx, qword ptr [rsp + 0x30]
    rdx = v5819;

    // 0x1409bf4a8: imul rax, r9
    rax = v8024;

    // 0x1409bf4ac: mov rsi, qword ptr [rsp + 0x48]
    rsi = v5745;

    // 0x1409bf4c4: mov rsi, rdx
    rsi = v8022;

    // 0x1409bf4d8: add rdx, rcx
    rdx = v8068;

    // 0x1409bf51c: add rcx, rdx
    rcx = v8132;

    // 0x1409bf525: sub rdx, rcx
    rdx = v8128;

    // 0x1409bf532: add rsi, rdx
    rsi = v8154;

    // 0x1409bf539: sub rdx, rsi
    rdx = v8146;

    // 0x1409bf53c: mov rdi, rdx
    rdi = v8168;

    // 0x1409bf543: sub rdx, rdi
    rdx = v8168;

    // 0x1409bf550: add r8, rdx
    r8 = v8190;

    // 0x1409bf557: sub rdx, r8
    rdx = v8182;

    // 0x1409bf564: add r9, rdx
    r9 = v8212;

    // 0x1409bf56b: sub rdx, r9
    rdx = v8204;

    // 0x1409bf578: add r10, rdx
    r10 = v8234;

    // 0x1409bf57b: imul r10, r15
    r10 = v8236;

    // 0x1409bf593: add rax, qword ptr [rsp + 0x38]
    rax = v6173;

    // 0x1409bf598: add rax, rcx
    rax = v8270;

    // 0x1409bf59b: add rax, rsi
    rax = v8278;

    // 0x1409bf59e: add rax, rdi
    rax = v8286;

    // 0x1409bf5a1: add rax, r8
    rax = v8294;

    // 0x1409bf5a4: add rax, r9
    rax = v8302;

    // 0x1409bf5aa: add rax, r11
    rax = v8318;

    // 0x1409bf5bf: mov r12, rbp
    r12 = v8007;

    // 0x1409bf5c9: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v8367;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v7524;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v8101;

    // 0x1418a23a5: mov rax, rcx
    rax = v8389;

    // 0x1418a23a8: and rax, r10
    rax = t84;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t85;

    // 0x1418a23af: and rdx, r10
    rdx = t86;

    // 0x1418a23b2: mov r13, rcx
    r13 = v8389;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t87;

    // 0x1418a23bc: mov esi, r13d
    rsi = t88;

    // 0x1418a23bf: adc esi, 0
    rsi = t89;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t90;

    // 0x1418a23c6: or rsi, rdx
    rsi = t91;

    // 0x1418a23d6: seta dl
    rdx = t92;

    // 0x1418a240c: mov rdx, r9
    rdx = v8524;

    // 0x1418a240f: sub rdx, rsi
    rdx = t93;

    // 0x1418a2433: imul rdx, rdi
    rdx = t94;

    // 0x1418a243e: mov r11, rdx
    r11 = v8570;

    // 0x1418a2441: shr r11, 0x25
    r11 = t95;

    // 0x1418a2445: add rdx, 0x14
    rdx = t96;

    // 0x1418a2449: and rdx, r10
    rdx = t97;

    // 0x1418a2450: adc r11d, 0
    r11 = t98;

    // 0x1418a2454: shl r11, 0x25
    r11 = t99;

    // 0x1418a2458: or r11, rdx
    r11 = t100;

    // 0x1418a245b: mov rdx, r9
    rdx = v8524;

    // 0x1418a245e: sub rdx, r11
    rdx = t101;

    // 0x1418a2469: add rcx, 0x38
    rcx = t102;

    // 0x1418a246d: and rcx, r10
    rcx = t103;

    // 0x1418a2474: adc r13d, 0
    r13 = t104;

    // 0x1418a2478: shl r13, 0x25
    r13 = t105;

    // 0x1418a247c: or r13, rcx
    r13 = t106;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v8524;

    // 0x1418a249a: mov rdx, rcx
    rdx = v8724;

    // 0x1418a24b4: add r14, r8
    r14 = v8756;

    // 0x1418a24e9: add r8, rdx
    r8 = v8814;

    // 0x1418a24f3: mov rcx, r9
    rcx = v8524;

    // 0x1418a24f6: sub rcx, r13
    rcx = t107;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v7498;

    // 0x1418a2525: mov rdx, r8
    rdx = v8892;

    // 0x1418a2574: mov rdi, rax
    rdi = v9011;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v8080;

    // 0x1418a258d: mov r12, r14
    r12 = v9021;

    // 0x1418a2597: mov rdx, r12
    rdx = v9045;

    // 0x1418a25a5: mov r15, r12
    r15 = v9045;

    // 0x1418a25c6: mov rdx, r14
    rdx = v9021;

    // 0x1418a25d0: mov r8, rdx
    r8 = v9125;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v9125;

    // 0x1418a25fd: mov r8, r14
    r8 = v9021;

    // 0x1418a2607: mov rdx, r8
    rdx = v9191;

    // 0x1418a260e: mov r9, r8
    r9 = v9191;

    // 0x1418a2663: mov rdx, r14
    rdx = v9021;

    // 0x1418a266d: mov r8, rdx
    r8 = v9321;

    // 0x1418a2674: mov r9, rdx
    r9 = v9321;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8352;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5886;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v7511;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v7710;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v7999;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8536;

    // 0x1418a2714: mov rdx, r14
    rdx = v9521;

    // 0x1418a271b: mov r8, r14
    r8 = v9521;

    // 0x1418a275d: mov rsi, r10
    rsi = v9447;

    // 0x1418a2760: mov r15, r10
    r15 = v9447;

    // 0x1418a276a: mov rdx, r15
    rdx = v9630;

    // 0x1418a2771: mov r10, r15
    r10 = v9630;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8650;

    // 0x1418a2797: mov r8, rsi
    r8 = v9619;

    // 0x1418a279a: mov r12, rsi
    r12 = v9619;

    // 0x1418a27a4: mov rdx, r8
    rdx = v9691;

    // 0x1418a27ab: mov rsi, r8
    rsi = v9691;

    // 0x1418a27d3: mov r8, r12
    r8 = v9682;

    // 0x1418a27dd: mov rdx, r8
    rdx = v9764;

    // 0x1418a27e4: mov r9, r8
    r9 = v9764;

    // 0x1418a27fe: mov r14, rcx
    r14 = v9799;

    // 0x1418a2835: mov r8, r12
    r8 = v9682;

    // 0x1418a283f: mov rdx, r8
    rdx = v9877;

    // 0x1418a2846: mov r9, r8
    r9 = v9877;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v9255;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v8404;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v8862;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v9408;

    // 0x1418a28b9: mov r8, r10
    r8 = v10031;

    // 0x1418a28bc: xor r8, rsi
    r8 = v10029;

    // 0x1418a28c3: mov rdx, r8
    rdx = v10042;

    // 0x1418a28d1: mov rdi, r8
    rdi = v10042;

    // 0x1418a28ef: mov r9, r10
    r9 = v10031;

    // 0x1418a28f2: xor r9, r8
    r9 = v10103;

    // 0x1418a28f9: mov rdx, r9
    rdx = v10114;

    // 0x1418a2900: mov rsi, r9
    rsi = v10114;

    // 0x1418a292e: mov r8, r10
    r8 = v10031;

    // 0x1418a2931: mov r11, r10
    r11 = v10031;

    // 0x1418a2934: xor r8, rdi
    r8 = v10174;

    // 0x1418a293b: mov rdx, r8
    rdx = v10187;

    // 0x1418a2942: mov r10, r8
    r10 = v10187;

    // 0x1418a297c: mov r13, r14
    r13 = v9991;

    // 0x1418a297f: sub rdi, r14
    rdi = v10269;

    // 0x1418a2982: imul rdi, rdx
    rdi = v10273;

    // 0x1418a2997: mov r10, r11
    r10 = v10178;

    // 0x1418a299a: mov r14, r11
    r14 = v10178;

    // 0x1418a299d: xor r10, r9
    r10 = v10294;

    // 0x1418a29a4: mov rdx, r10
    rdx = v10307;

    // 0x1418a29ab: mov r11, r10
    r11 = v10307;

    // 0x1418a29d7: mov r10, rdx
    r10 = v10382;

    // 0x1418a29e7: mov r9, r14
    r9 = v10298;

    // 0x1418a29ea: xor r9, r8
    r9 = v10388;

    // 0x1418a29f1: mov rdx, r9
    rdx = v10399;

    // 0x1418a29f8: mov r11, r9
    r11 = v10399;

    // 0x1418a2a1d: add rdi, r13
    rdi = v10281;

    // 0x1418a2a20: mov rax, r11
    rax = v10461;

    // 0x1418a2a37: mov r10, rcx
    r10 = v10507;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v9382;

    // 0x1418a2a48: mov r9, r14
    r9 = v10515;

    // 0x1418a2a4b: xor r9, r8
    r9 = t108;

    // 0x1418a2a4e: imul r9, r8
    r9 = t109;

    // 0x1418a2a52: mov rdx, r9
    rdx = v10526;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t110;

    // 0x1418a2a60: mov rsi, r9
    rsi = v10526;

    // 0x1418a2a65: shr rsi, cl
    rsi = t111;

    // 0x1418a2a68: mov ecx, edx
    rcx = t112;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t113;

    // 0x1418a2a6d: add r10, rdi
    r10 = v10479;

    // 0x1418a2a70: mov r11, r10
    r11 = v10577;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v10515;

    // 0x1418a2a80: xor rbx, r10
    rbx = t114;

    // 0x1418a2a83: imul rbx, r10
    rbx = t115;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v10598;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t116;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v10598;

    // 0x1418a2a93: shr rdi, cl
    rdi = t117;

    // 0x1418a2a96: mov ecx, edx
    rcx = t118;

    // 0x1418a2a98: shr rdi, cl
    rdi = t119;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t120;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t121;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t122;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t123;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t124;

    // 0x1418a2ab6: mov r9, r14
    r9 = v10515;

    // 0x1418a2ab9: xor r9, r8
    r9 = t125;

    // 0x1418a2abc: imul r9, r8
    r9 = t126;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v10672;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t127;

    // 0x1418a2ac7: mov r10, r9
    r10 = v10672;

    // 0x1418a2acc: shr r10, cl
    r10 = t128;

    // 0x1418a2acf: mov ecx, edx
    rcx = t129;

    // 0x1418a2ad1: shr r10, cl
    r10 = t130;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t131;

    // 0x1418a2ae1: xor r10, r9
    r10 = t132;

    // 0x1418a2ae4: imul r10, r8
    r10 = t133;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t134;

    // 0x1418a2af5: xor rdx, r10
    rdx = t135;

    // 0x1418a2af8: mov r8, rdx
    r8 = v10735;

    // 0x1418a2afb: mov rsi, r15
    rsi = v10004;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t136;

    // 0x1418a2b1c: mov r15, r11
    r15 = v10585;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v10772;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v10795;

    // 0x1418a2b31: or r8, rcx
    r8 = t137;

    // 0x1418a2b3b: sete bl
    rbx = t138;

    // 0x1418a2b48: mov r8, r14
    r8 = v10515;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t139;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t140;

    // 0x1418a2b52: mov rdx, r8
    rdx = v10843;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t141;

    // 0x1418a2b59: mov r9, r8
    r9 = v10843;

    // 0x1418a2b5e: shr r9, cl
    r9 = t142;

    // 0x1418a2b61: mov ecx, edx
    rcx = t143;

    // 0x1418a2b63: shr r9, cl
    r9 = t144;

    // 0x1418a2b66: xor r9, r8
    r9 = t145;

    // 0x1418a2b69: imul r9, rsi
    r9 = t146;

    // 0x1418a2b6d: and bl, r10b
    rbx = t147;

    // 0x1418a2b70: xor r9, rdi
    r9 = t148;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t149;

    // 0x1418a2b89: sete cl
    rcx = t150;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v10929;

    // 0x1418a2b99: mov r8, r14
    r8 = v10515;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t151;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t152;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v10944;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t153;

    // 0x1418a2baa: mov r11, r8
    r11 = v10944;

    // 0x1418a2baf: shr r11, cl
    r11 = t154;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t155;

    // 0x1418a2bb4: shr r11, cl
    r11 = t156;

    // 0x1418a2bb7: movzx eax, bl
    rax = t157;

    // 0x1418a2bba: and r9d, eax
    r9 = t158;

    // 0x1418a2bbd: mov r10, r9
    r10 = v10983;

    // 0x1418a2bc4: xor r11, r8
    r11 = t159;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t160;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t161;

    // 0x1418a2bd5: mov rax, r11
    rax = v11014;

    // 0x1418a2bd8: sub rax, r15
    rax = t162;

    // 0x1418a2bdb: mov r14, r15
    r14 = v10780;

    // 0x1418a2be2: sub rax, r13
    rax = t163;

    // 0x1418a2bef: add r13, rax
    r13 = t164;

    // 0x1418a2bfc: mov r11, r12
    r11 = v9682;

    // 0x1418a2bff: mov r8, r12
    r8 = v9682;

    // 0x1418a2c09: mov rdx, r8
    rdx = v11086;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v8404;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v11086;

    // 0x1418a2c39: mov r8, r12
    r8 = v9682;

    // 0x1418a2c43: mov rdx, r8
    rdx = v11160;

    // 0x1418a2c4a: mov r9, r8
    r9 = v11160;

    // 0x1418a2c78: mov rdi, r12
    rdi = v9682;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v11231;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v11231;

    // 0x1418a2cad: imul r13, r10
    r13 = t165;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t166;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t167;

    // 0x1418a2cb8: and dl, r15b
    rdx = t168;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10795;

    // 0x1418a2cbf: add rsi, r13
    rsi = t169;

    // 0x1418a2cc2: add rsi, r14
    rsi = t170;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t171;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v11381;

    // 0x1418a2d02: mov r15, r12
    r15 = v11381;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8764;

    // 0x1418a2d56: mov r8, r11
    r8 = v11473;

    // 0x1418a2d5d: mov r12, r11
    r12 = v11473;

    // 0x1418a2d7b: mov rax, r12
    rax = v11526;

    // 0x1418a2d86: sub rax, r13
    rax = t172;

    // 0x1418a2d89: sub rax, rdi
    rax = v11551;

    // 0x1418a2d96: add rcx, rax
    rcx = t173;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t174;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v11577;

    // 0x1418a2daa: add rax, rsi
    rax = t175;

    // 0x1418a2db1: add rax, rcx
    rax = v11595;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v8404;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v11460;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v9369;

    // 0x1418a2ddb: sub rax, rsi
    rax = v11663;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v11335;

    // 0x1418a2e00: or r9, r14
    r9 = v11508;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v10983;

    // 0x1418a2e07: imul rax, r9
    rax = t176;

    // 0x1418a2e0b: add rax, rsi
    rax = v11731;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v9382;

    // 0x1418a2e16: sub rax, rdx
    rax = t177;

    // 0x1418a2e23: add rsi, rax
    rsi = t178;

    // 0x1418a2e33: imul rsi, r9
    rsi = t179;

    // 0x1418a2e37: add r13, rsi
    r13 = t180;

    // 0x1418a2e3a: or r14, r8
    r14 = v11684;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v10911;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t181;

    // 0x1418a2e4b: setne bl
    rbx = t182;

    // 0x1418a2e4e: or bl, dil
    rbx = t182;

    // 0x1418a2e51: and bl, r10b
    rbx = t183;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t184;

    // 0x1418a2e58: or r8, r14
    r8 = v11830;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t185;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t186;

    // 0x1418a2e78: mov rsi, r15
    rsi = v11460;

    // 0x1418a2e9d: or r15, rsi
    r15 = v11902;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v9395;

    // 0x1418a2ea4: sub rax, r15
    rax = v11916;

    // 0x1418a2ea7: imul rax, r9
    rax = t187;

    // 0x1418a2eab: add rax, r15
    rax = v11926;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v9682;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v9408;

    // 0x1418a2ed9: add r15, r14
    r15 = v11953;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v9930;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v8833;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v9853;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9492;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v12008;

    // 0x1418a2f22: or rcx, rax
    rcx = v12015;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v10256;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v12029;

    // 0x1418a2f31: or rcx, rax
    rcx = v12022;

    // 0x1418a2f34: mov rax, r15
    rax = v11965;

    // 0x1418a2f37: imul rcx, r15
    rcx = v11965;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9665;

    // 0x1418a2f45: add rbx, r14
    rbx = v12062;

    // 0x1418a2f50: sub rax, rbx
    rax = v12084;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v10983;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v12100;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9434;

    // 0x1418a2f6a: add rsi, r14
    rsi = v12115;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v12119;

    // 0x1418a2f73: add rcx, rbx
    rcx = v12080;

    // 0x1418a2f76: sub rsi, rax
    rsi = v12135;

    // 0x1418a2f79: add rcx, rax
    rcx = v12109;

    // 0x1418a2f81: add rcx, rsi
    rcx = v12167;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t188;

    // 0x1418a2f96: imul rsi, r8
    rsi = t189;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t190;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v9421;

    // 0x1418a2fa8: sub rax, rdi
    rax = v12197;

    // 0x1418a2fab: imul rax, r9
    rax = t191;

    // 0x1418a2faf: add rax, rdi
    rax = v12207;

    // 0x1418a2fc3: mov r9, r10
    r9 = v12113;

    // 0x1418a2fc6: mov r15, r10
    r15 = v12113;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v8948;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v8974;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v9095;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v8352;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v11607;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v11735;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11930;

    // 0x1418a3069: mov rdx, rcx
    rdx = v12457;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9971;

    // 0x1418a307a: add rdx, rsi
    rdx = v12450;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v9356;

    // 0x1418a3081: mov rsi, r8
    rsi = v12483;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t192;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v12031;

    // 0x1418a309f: imul rdi, r9
    rdi = v12505;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t193;

    // 0x1418a30b3: add rdi, rsi
    rdi = t194;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v10983;

    // 0x1418a30ba: imul rdi, rax
    rdi = t195;

    // 0x1418a30be: add rdi, rdx
    rdi = t196;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t197;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v11508;

    // 0x1418a30cc: add rcx, rdi
    rcx = v12551;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v8720;

    // 0x1418a30e1: mov rdi, r8
    rdi = v12483;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v12598;

    // 0x1418a30f8: add rsi, rcx
    rsi = v12594;

    // 0x1418a3108: imul rcx, r9
    rcx = v12624;

    // 0x1418a3123: add rsi, rdx
    rsi = v12654;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9235;

    // 0x1418a3155: imul rsi, r9
    rsi = v12709;

    // 0x1418a317d: add rdx, rdi
    rdx = v12749;

    // 0x1418a319d: add rcx, rdx
    rcx = v12687;

    // 0x1418a31bf: add rdx, rcx
    rdx = v12819;

    // 0x1418a31c2: imul rdx, r9
    rdx = v12821;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v12843;

    // 0x1418a31eb: imul rdi, rax
    rdi = t198;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t199;

    // 0x1418a31fc: add r8, rcx
    r8 = t200;

    // 0x1418a3212: sub rcx, r8
    rcx = v12877;

    // 0x1418a3215: add rcx, r9
    rcx = t201;

    // 0x1418a321c: add r10, rbx
    r10 = v12592;

    // 0x1418a3225: add r10, rdi
    r10 = t202;

    // 0x1418a3228: add r10, r8
    r10 = v12949;

    // 0x1418a322b: add r10, rcx
    r10 = v12957;

    // 0x1418a3238: add rcx, r10
    rcx = t203;

    // 0x1418a323b: add rcx, r14
    rcx = t204;

    // 0x1418a323e: mov r12, r11
    r12 = v12328;

    // 0x1418a3248: pop rbp
    rbp = v8362;

    // 0x1403a06c4: mov rsp, r12
    rsp = v12991;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12343;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11788;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v12378;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12171;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12189;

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
    rdx = v12211;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13025;

    // 0x14014ff7b: mov rax, rcx
    rax = v13019;

    // 0x14014ff88: mov r10, rsi
    r10 = v13153;

    // 0x14014ff8b: imul r10, r8
    r10 = t205;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13161;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t206;

    // 0x14014ff96: mov rcx, r10
    rcx = v13161;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t207;

    // 0x14014ff9d: shr rbx, cl
    rbx = t208;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13075;

    // 0x14014ffa3: xor rbx, r10
    rbx = t209;

    // 0x14014ffa6: imul rbx, r8
    rbx = t210;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t211;

    // 0x14014ffad: shl rax, 0x30
    rax = t212;

    // 0x14014ffb1: or rax, r9
    rax = t213;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t214;

    // 0x14014ffc9: neg rcx
    rcx = t215;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t216;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t217;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t218;

    // 0x14014fff8: imul rdx, rbx
    rdx = t219;

    // 0x140150003: sub r9, rdx
    r9 = t220;

    // 0x140150006: mov rdx, rax
    rdx = v13217;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v13280;

    // 0x140097d94: mov rax, rcx
    rax = v13257;

    // 0x140097da1: mov r10, rcx
    r10 = v13257;

    // 0x140097da4: imul r10, rdx
    r10 = t221;

    // 0x140097da8: mov rsi, r10
    rsi = v13338;

    // 0x140097dab: shr rsi, 0x20
    rsi = t222;

    // 0x140097daf: mov rcx, r10
    rcx = v13338;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t223;

    // 0x140097db6: shr rsi, cl
    rsi = t224;

    // 0x140097db9: xor rsi, r10
    rsi = t225;

    // 0x140097dbc: imul rsi, rdx
    rsi = t226;

    // 0x140097dc0: xor rsi, rax
    rsi = t227;

    // 0x140097dcd: imul rax, rsi
    rax = t228;

    // 0x140097ddb: xor rcx, rax
    rcx = t229;

    // 0x140097de8: imul rax, rsi
    rax = t230;

    // 0x140097df6: xor r11, rax
    r11 = t231;

    // 0x140097e03: imul rax, rsi
    rax = t232;

    // 0x140097e11: xor rsi, rax
    rsi = t233;

    // 0x140097e14: mov r10, rcx
    r10 = v13393;

    // 0x140097e1c: mov rax, r10
    rax = v13430;

    // 0x140097e1f: mul r9
    rax = t234;
    rdx = t235;

    // 0x140097e22: div r8
    rax = t236;
    rdx = t237;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x1404661b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005095f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140050970: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409be3e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409be3e9: mov qword ptr [rsp + 0x60], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1409be3f6: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fed78 = v2801;

    // 0x1409be403: mov qword ptr [rsp + 8], r8
    *(uint64_t*)0x7fff001fed68 = v2814;

    // 0x1409be48a: mov qword ptr [rsp + 0xc8], r9
    *(uint8_t*)0x7fff001fee2d = 0x33;
    *(uint8_t*)0x7fff001fee2c = 0x44;
    *(uint8_t*)0x7fff001fee2b = 0x21;
    *(uint8_t*)0x7fff001fee2a = 0x47;
    *(uint8_t*)0x7fff001fee29 = 0x52;
    *(uint64_t*)0x7fff001fee28 = v2962;

    // 0x1409be567: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed70 = v3214;

    // 0x1409be579: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3236;

    // 0x1409be679: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd4d0ef9cb470e662;

    // 0x1409be6b1: mov qword ptr [rsp + 0x78], r11
    *(uint64_t*)0x7fff001fedd8 = v3600;

    // 0x1409be6c0: mov qword ptr [rsp + 0x50], rbx
    *(uint64_t*)0x7fff001fedb0 = v3631;

    // 0x1409be7d6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd86b10670b846934;

    // 0x1409be80b: mov qword ptr [rsp + 0x70], r11
    *(uint64_t*)0x7fff001fedd0 = v4015;

    // 0x1409be81a: mov qword ptr [rsp + 0xc0], rbp
    *(uint64_t*)0x7fff001fee20 = v4044;

    // 0x1409be84f: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409be883: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed70 = v4221;

    // 0x1409be908: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x90b9622da330d7cc;

    // 0x1409be94e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x31f8c5842c63e558;

    // 0x1409be994: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf910ecd819037f3e;

    // 0x1409be9d4: mov qword ptr [rsp + 0xb8], r8
    *(uint64_t*)0x7fff001fee18 = v4632;

    // 0x1409bea57: mov qword ptr [rsp + 0x98], r11
    *(uint64_t*)0x7fff001fedf8 = v4788;

    // 0x1409bea73: cmp r9, rax
    *(bytes<0>*)<sym> = 0xec81084c5d63e240;

    // 0x1409beab9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3577f62ff2dd7255;

    // 0x1409beacc: mov qword ptr [rsp + 0x58], r15
    *(uint64_t*)0x7fff001fedb8 = v3728;

    // 0x1409beb09: cmp r10, rax
    *(bytes<0>*)<sym> = 0x28f5dae711b0d41d;

    // 0x1409beb46: mov qword ptr [rsp + 0xb0], r8
    *(uint64_t*)0x7fff001fee10 = v5080;

    // 0x1409beb54: mov qword ptr [rsp + 0x28], r12
    *(uint64_t*)0x7fff001fed88 = v4371;

    // 0x1409beb5c: mov qword ptr [rsp + 0x30], r14
    *(uint64_t*)0x7fff001fed90 = v4806;

    // 0x1409beb76: mov qword ptr [rsp + 0x90], r9
    *(uint64_t*)0x7fff001fedf0 = v5156;

    // 0x1409beb91: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8393cbf4b47bbee3;

    // 0x1409beba6: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8393cbf4b47bbee4;

    // 0x1409bebb1: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001feda0 = v5213;

    // 0x1409bec6b: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001fed68 = v5354;

    // 0x1409bec92: mov qword ptr [rsp + 0x88], r12
    *(uint64_t*)0x7fff001fede8 = v5483;

    // 0x1409bec9e: mov qword ptr [rsp + 0x20], r10
    *(uint64_t*)0x7fff001fed80 = v5501;

    // 0x1409becee: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7cd06bd96bef6be3;

    // 0x1409bed80: mov qword ptr [rsp + 0x48], r10
    *(uint64_t*)0x7fff001feda8 = v5745;

    // 0x1409bedb8: mov qword ptr [rsp + 0x30], r15
    *(uint64_t*)0x7fff001fed90 = v5819;

    // 0x1409beddf: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001feda0 = v5878;

    // 0x1409bedf6: mov qword ptr [rsp + 0xa8], r8
    *(uint64_t*)0x7fff001fee08 = v5727;

    // 0x1409bee4d: mov qword ptr [rsp + 0x28], rsi
    *(uint64_t*)0x7fff001fed88 = v5992;

    // 0x1409bef04: mov qword ptr [rsp + 0x38], r10
    *(uint64_t*)0x7fff001fed98 = v6173;

    // 0x1409bef10: mov qword ptr [rax], r9
    *(uint64_t*)0x7fff001fee40 = v5886;

    // 0x1409bef1b: mov qword ptr [rsp + 0xa0], r11
    *(uint64_t*)0x7fff001fee00 = v6199;

    // 0x1409bef27: mov qword ptr [rsp + 0x20], rbx
    *(uint8_t*)0x7fff001fed87 = t322;
    *(uint8_t*)0x7fff001fed86 = t323;
    *(uint8_t*)0x7fff001fed85 = t324;
    *(uint8_t*)0x7fff001fed84 = t325;
    *(uint8_t*)0x7fff001fed83 = t326;
    *(uint8_t*)0x7fff001fed82 = t327;
    *(uint8_t*)0x7fff001fed81 = t328;
    *(uint64_t*)0x7fff001fed80 = v6214;

    // 0x1409bef32: mov eax, edx
    *(bytes<0>*)<sym> = t329;

    // 0x1409bef34: and eax, r14d
    *(bytes<0>*)<sym> = t330;

    // 0x1409bef39: mov dword ptr [rsp + 0x84], eax
    *(uint8_t*)0x7fff001fede7 = t331;
    *(uint8_t*)0x7fff001fede6 = t332;
    *(uint8_t*)0x7fff001fede5 = t333;
    *(uint8_t*)0x7fff001fede4 = t334;
    *(uint32_t*)0x7fff001fede4 = v6234;

    // 0x1409bef40: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t335;

    // 0x1409bef43: and edi, r14d
    *(bytes<0>*)<sym> = t336;

    // 0x1409bef4c: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fed6f = t337;
    *(uint8_t*)0x7fff001fed6e = t338;
    *(uint8_t*)0x7fff001fed6d = t339;
    *(uint8_t*)0x7fff001fed6c = t340;
    *(uint8_t*)0x7fff001fed6b = t341;
    *(uint8_t*)0x7fff001fed6a = t342;
    *(uint8_t*)0x7fff001fed69 = t343;
    *(uint64_t*)0x7fff001fed68 = v6186;

    // 0x1409bef55: mov eax, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x1409bef57: and eax, r14d
    *(bytes<0>*)<sym> = t345;

    // 0x1409bef5d: mov dword ptr [rsp + 0x80], eax
    *(uint8_t*)0x7fff001fede3 = t346;
    *(uint8_t*)0x7fff001fede2 = t347;
    *(uint8_t*)0x7fff001fede1 = t348;
    *(uint32_t*)0x7fff001fede0 = v6287;

    // 0x1409bef6d: cmp esi, edi
    *(bytes<0>*)<sym> = t349;

    // 0x1409bef72: add eax, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1409bef74: lea esi, [rax + rbx]
    *(bytes<0>*)<sym> = t351;

    // 0x1409bef81: and r8d, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x1409bef8b: mov qword ptr [rsp + 0x18], rsi
    *(uint8_t*)0x7fff001fed7f = t353;
    *(uint8_t*)0x7fff001fed7e = t354;
    *(uint8_t*)0x7fff001fed7d = t355;
    *(uint8_t*)0x7fff001fed7c = t356;
    *(uint8_t*)0x7fff001fed7b = t357;
    *(uint8_t*)0x7fff001fed7a = t358;
    *(uint8_t*)0x7fff001fed79 = t359;
    *(uint64_t*)0x7fff001fed78 = v6368;

    // 0x1409bef97: cmp r9d, r8d
    *(bytes<0>*)<sym> = t360;

    // 0x1409bef9e: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t361;

    // 0x1409befad: movzx eax, dl
    *(bytes<0>*)<sym> = t362;
    *(bytes<0>*)<sym> = t363;

    // 0x1409bf07f: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t364;

    // 0x1409bf083: and r11d, r14d
    *(bytes<0>*)<sym> = t365;

    // 0x1409bf095: cmp eax, r11d
    *(bytes<0>*)<sym> = t366;

    // 0x1409bf09b: lea esi, [rdx + rbx]
    *(bytes<0>*)<sym> = t367;

    // 0x1409bf09e: add r8d, esi
    *(bytes<0>*)<sym> = t368;

    // 0x1409bf0ab: and eax, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x1409bf0ba: cmp ebp, eax
    *(bytes<0>*)<sym> = t370;

    // 0x1409bf0bf: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t371;

    // 0x1409bf0d0: movzx eax, dl
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x1409bf17a: mov qword ptr [rsp + 0x50], rax
    *(uint64_t*)0x7fff001fedb0 = v6986;

    // 0x1409bf1a1: lea ebp, [rcx + rdx]
    *(bytes<0>*)<sym> = t374;

    // 0x1409bf1a4: and ebp, r14d
    *(bytes<0>*)<sym> = t375;

    // 0x1409bf1b6: cmp eax, ebp
    *(bytes<0>*)<sym> = t376;

    // 0x1409bf1bb: lea eax, [rdx + rbx]
    *(bytes<0>*)<sym> = t377;

    // 0x1409bf1be: add esi, eax
    *(bytes<0>*)<sym> = t378;

    // 0x1409bf1ca: and r10d, r14d
    *(bytes<0>*)<sym> = t379;

    // 0x1409bf1d4: cmp r8d, r10d
    *(bytes<0>*)<sym> = t380;

    // 0x1409bf1db: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t381;

    // 0x1409bf1ea: movzx eax, dl
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x1409bf2a5: add eax, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x1409bf2a7: and eax, r14d
    *(bytes<0>*)<sym> = t385;

    // 0x1409bf2b3: cmp dword ptr [rsp + 0x84], eax
    *(bytes<0>*)<sym> = t386;

    // 0x1409bf2bd: add esi, edx
    *(bytes<0>*)<sym> = t387;

    // 0x1409bf2bf: add ebx, esi
    *(bytes<0>*)<sym> = t388;

    // 0x1409bf2c1: and r14d, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x1409bf2d3: cmp dword ptr [rsp + 0x80], r14d
    *(bytes<0>*)<sym> = t390;

    // 0x1409bf2e8: mov qword ptr [r8 + 0xa8], r10
    *(uint64_t*)0x7fff001feee8 = v7498;

    // 0x1409bf2f4: mov qword ptr [r8 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v7511;

    // 0x1409bf300: mov qword ptr [r8 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
    *(uint64_t*)0x7fff001fef60 = v7524;

    // 0x1409bf30a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t398;

    // 0x1409bf328: movzx ecx, dl
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x1409bf398: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7710;

    // 0x1409bf48f: mov qword ptr [rbp + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7999;

    // 0x1409bf4db: mov qword ptr [rbp + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8080;

    // 0x1409bf4ef: mov qword ptr [rbp + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8101;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v8362;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t408;
    *(uint8_t*)0x7fff001fece6 = t409;
    *(uint8_t*)0x7fff001fece5 = t410;
    *(uint8_t*)0x7fff001fece4 = t411;
    *(uint8_t*)0x7fff001fece3 = t412;
    *(uint8_t*)0x7fff001fece2 = t413;
    *(uint8_t*)0x7fff001fece1 = t414;
    *(uint64_t*)0x7fff001fece0 = v8391;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t415;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t416;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t417;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8536;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t418;
    *(uint8_t*)0x7fff001fecee = t419;
    *(uint8_t*)0x7fff001feced = t420;
    *(uint8_t*)0x7fff001fecec = t421;
    *(uint8_t*)0x7fff001feceb = t422;
    *(uint8_t*)0x7fff001fecea = t423;
    *(uint8_t*)0x7fff001fece9 = t424;
    *(uint64_t*)0x7fff001fece8 = v8570;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t425;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t426;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8650;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t427;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t428;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v8764;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v8720;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v8833;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8862;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v8877;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v8892;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x1f001ff000;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v8948;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8974;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v8404;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v8352;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v9095;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v9235;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9255;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9297;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x94;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v9356;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t429;
    *(uint8_t*)0x7fff001fede6 = t430;
    *(uint8_t*)0x7fff001fede5 = t431;
    *(uint8_t*)0x7fff001fede4 = t432;
    *(uint8_t*)0x7fff001fede3 = t433;
    *(uint8_t*)0x7fff001fede2 = t434;
    *(uint8_t*)0x7fff001fede1 = t435;
    *(uint64_t*)0x7fff001fede0 = v9369;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v9382;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t443;
    *(uint8_t*)0x7fff001fedde = t444;
    *(uint8_t*)0x7fff001feddd = t445;
    *(uint8_t*)0x7fff001feddc = t446;
    *(uint8_t*)0x7fff001feddb = t447;
    *(uint8_t*)0x7fff001fedda = t448;
    *(uint8_t*)0x7fff001fedd9 = t449;
    *(uint64_t*)0x7fff001fedd8 = v9395;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9408;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t450;
    *(uint8_t*)0x7fff001fed36 = t451;
    *(uint8_t*)0x7fff001fed35 = t452;
    *(uint8_t*)0x7fff001fed34 = t453;
    *(uint8_t*)0x7fff001fed33 = t454;
    *(uint8_t*)0x7fff001fed32 = t455;
    *(uint8_t*)0x7fff001fed31 = t456;
    *(uint64_t*)0x7fff001fed30 = v9421;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v9434;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9492;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9588;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9665;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v9799;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9853;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v9930;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9971;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v9665;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10256;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10432;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v10461;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10782;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10795;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t460;
    *(uint8_t*)0x7fff001fed9e = t461;
    *(uint8_t*)0x7fff001fed9d = t462;
    *(uint8_t*)0x7fff001fed9c = t463;
    *(uint8_t*)0x7fff001fed9b = t464;
    *(uint8_t*)0x7fff001fed9a = t465;
    *(uint8_t*)0x7fff001fed99 = t466;
    *(uint64_t*)0x7fff001fed98 = v10812;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t467;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t468;
    *(uint8_t*)0x7fff001feda6 = t469;
    *(uint8_t*)0x7fff001feda5 = t470;
    *(uint8_t*)0x7fff001feda4 = t471;
    *(uint8_t*)0x7fff001feda3 = t472;
    *(uint8_t*)0x7fff001feda2 = t473;
    *(uint8_t*)0x7fff001feda1 = t474;
    *(uint64_t*)0x7fff001feda0 = v10911;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t475;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t479;
    *(uint8_t*)0x7fff001fee1e = t480;
    *(uint8_t*)0x7fff001fee1d = t481;
    *(uint8_t*)0x7fff001fee1c = t482;
    *(uint8_t*)0x7fff001fee1b = t483;
    *(uint8_t*)0x7fff001fee1a = t484;
    *(uint8_t*)0x7fff001fee19 = t485;
    *(uint64_t*)0x7fff001fee18 = v10983;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t486;
    *(uint8_t*)0x7fff001fed96 = t487;
    *(uint8_t*)0x7fff001fed95 = t488;
    *(uint8_t*)0x7fff001fed94 = t489;
    *(uint8_t*)0x7fff001fed93 = t490;
    *(uint8_t*)0x7fff001fed92 = t491;
    *(uint8_t*)0x7fff001fed91 = t492;
    *(uint64_t*)0x7fff001fed90 = v11014;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v10780;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11335;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v9682;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t494;
    *(uint8_t*)0x7fff001fee0e = t495;
    *(uint8_t*)0x7fff001fee0d = t496;
    *(uint8_t*)0x7fff001fee0c = t497;
    *(uint8_t*)0x7fff001fee0b = t498;
    *(uint8_t*)0x7fff001fee0a = t499;
    *(uint8_t*)0x7fff001fee09 = t500;
    *(uint64_t*)0x7fff001fee08 = v11607;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11508;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t501;
    *(uint8_t*)0x7fff001fede6 = t502;
    *(uint8_t*)0x7fff001fede5 = t503;
    *(uint8_t*)0x7fff001fede4 = t504;
    *(uint8_t*)0x7fff001fede3 = t505;
    *(uint8_t*)0x7fff001fede2 = t506;
    *(uint8_t*)0x7fff001fede1 = t507;
    *(uint64_t*)0x7fff001fede0 = v11735;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t510;
    *(uint8_t*)0x7fff001fedde = t511;
    *(uint8_t*)0x7fff001feddd = t512;
    *(uint8_t*)0x7fff001feddc = t513;
    *(uint8_t*)0x7fff001feddb = t514;
    *(uint8_t*)0x7fff001fedda = t515;
    *(uint8_t*)0x7fff001fedd9 = t516;
    *(uint64_t*)0x7fff001fedd8 = v11930;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12031;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12279;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t517;
    *(uint8_t*)0x7fff001fee46 = t518;
    *(uint8_t*)0x7fff001fee45 = t519;
    *(uint8_t*)0x7fff001fee44 = t520;
    *(uint8_t*)0x7fff001fee43 = t521;
    *(uint8_t*)0x7fff001fee42 = t522;
    *(uint8_t*)0x7fff001fee41 = t523;
    *(uint64_t*)0x7fff001fee40 = v12330;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t524;
    *(uint8_t*)0x7fff001fee4e = t525;
    *(uint8_t*)0x7fff001fee4d = t526;
    *(uint8_t*)0x7fff001fee4c = t527;
    *(uint8_t*)0x7fff001fee4b = t528;
    *(uint8_t*)0x7fff001fee4a = t529;
    *(uint8_t*)0x7fff001fee49 = t530;
    *(uint64_t*)0x7fff001fee48 = v12343;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t531;
    *(uint8_t*)0x7fff001fee76 = t532;
    *(uint8_t*)0x7fff001fee75 = t533;
    *(uint8_t*)0x7fff001fee74 = t534;
    *(uint8_t*)0x7fff001fee73 = t535;
    *(uint8_t*)0x7fff001fee72 = t536;
    *(uint8_t*)0x7fff001fee71 = t537;
    *(uint64_t*)0x7fff001fee70 = v11788;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t538;
    *(uint8_t*)0x7fff001feeee = t539;
    *(uint8_t*)0x7fff001feeed = t540;
    *(uint8_t*)0x7fff001feeec = t541;
    *(uint8_t*)0x7fff001feeeb = t542;
    *(uint8_t*)0x7fff001feeea = t543;
    *(uint8_t*)0x7fff001feee9 = t544;
    *(uint64_t*)0x7fff001feee8 = v11849;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t545;
    *(uint8_t*)0x7fff001fef2e = t546;
    *(uint8_t*)0x7fff001fef2d = t547;
    *(uint8_t*)0x7fff001fef2c = t548;
    *(uint8_t*)0x7fff001fef2b = t549;
    *(uint8_t*)0x7fff001fef2a = t550;
    *(uint8_t*)0x7fff001fef29 = t551;
    *(uint64_t*)0x7fff001fef28 = v12378;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12171;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v12189;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v12211;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v12573;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v12666;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v12761;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v12794;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t573;
    *(uint8_t*)0x7fff001feff6 = t574;
    *(uint8_t*)0x7fff001feff5 = t575;
    *(uint8_t*)0x7fff001feff4 = t576;
    *(uint8_t*)0x7fff001feff3 = t577;
    *(uint8_t*)0x7fff001feff2 = t578;
    *(uint8_t*)0x7fff001feff1 = t579;
    *(uint64_t*)0x7fff001feff0 = v13031;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t580;
    *(uint8_t*)0x7fff001fefee = t581;
    *(uint8_t*)0x7fff001fefed = t582;
    *(uint8_t*)0x7fff001fefec = t583;
    *(uint8_t*)0x7fff001fefeb = t584;
    *(uint8_t*)0x7fff001fefea = t585;
    *(uint8_t*)0x7fff001fefe9 = t586;
    *(uint64_t*)0x7fff001fefe8 = v13039;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t587;
    *(uint8_t*)0x7fff001fefe6 = t588;
    *(uint8_t*)0x7fff001fefe5 = t589;
    *(uint8_t*)0x7fff001fefe4 = t590;
    *(uint8_t*)0x7fff001fefe3 = t591;
    *(uint8_t*)0x7fff001fefe2 = t592;
    *(uint8_t*)0x7fff001fefe1 = t593;
    *(uint64_t*)0x7fff001fefe0 = v13071;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t594;
    *(uint8_t*)0x7fff001fefde = t595;
    *(uint8_t*)0x7fff001fefdd = t596;
    *(uint8_t*)0x7fff001fefdc = t597;
    *(uint8_t*)0x7fff001fefdb = t598;
    *(uint8_t*)0x7fff001fefda = t599;
    *(uint8_t*)0x7fff001fefd9 = t600;
    *(uint64_t*)0x7fff001fefd8 = v13069;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t601;
    *(uint8_t*)0x7fff001fefa6 = t602;
    *(uint8_t*)0x7fff001fefa5 = t603;
    *(uint8_t*)0x7fff001fefa4 = t604;
    *(uint8_t*)0x7fff001fefa3 = t605;
    *(uint8_t*)0x7fff001fefa2 = t606;
    *(uint8_t*)0x7fff001fefa1 = t607;
    *(uint64_t*)0x7fff001fefa0 = v13153;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t608;
    *(uint8_t*)0x7fff001fef9e = t609;
    *(uint8_t*)0x7fff001fef9d = t610;
    *(uint8_t*)0x7fff001fef9c = t611;
    *(uint8_t*)0x7fff001fef9b = t612;
    *(uint8_t*)0x7fff001fef9a = t613;
    *(uint8_t*)0x7fff001fef99 = t614;
    *(uint64_t*)0x7fff001fef98 = v13190;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t615;
    *(uint8_t*)0x7fff001fef96 = t616;
    *(uint8_t*)0x7fff001fef95 = t617;
    *(uint8_t*)0x7fff001fef94 = t618;
    *(uint8_t*)0x7fff001fef93 = t619;
    *(uint8_t*)0x7fff001fef92 = t620;
    *(uint8_t*)0x7fff001fef91 = t621;
    *(uint64_t*)0x7fff001fef90 = v13203;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t622;
```
