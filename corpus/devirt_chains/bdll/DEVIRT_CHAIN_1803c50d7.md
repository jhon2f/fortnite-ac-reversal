# Devirtualized pseudocode — chain bdll_1803c50d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c50d7` |
| seed | `0x5f288ca6d6182cce` |
| insns_emulated | `4000` |
| expected_insns | `2919` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18135630c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3521 |
| raw mem_writes | 3130 |
| stmts after lifting | 6651 |
| constant-only writes before fold | 4345 |
| constant-only writes after fold  | 4345 |
| byte-stores coalesced | 309 |
| stmts killed by DCE | 3379 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x89d56581eaee291e
   r12 = 0x0
   r13 = 0xc13654b53d481fef
   rsp = 0x7fff001feb50
   rip = 0x181356310
```

## CSE common sub-expressions

```
    t1 = -(v3346)
    t2 = (v11879 * v11871)
    t3 = -(v11883)
    t4 = concat(extract<63:8>(v12015), 0x1)
    t5 = -(v12659)
    t6 = (v12675 * v12659)
    t7 = -(v12683)
    t8 = -(v12838)
    t9 = (v12928 * v12864)
   t10 = (v12930 - v12838)
   t11 = (v13063 * v13055)
   t12 = (v13065 - v13071)
   t13 = (v13071 + v13083)
   t14 = -(v13087)
   t15 = (v13067 - v13087)
   t16 = (v13073 - v13151)
   t17 = (v13447 - v13449)
   t18 = -(v15825)
   t19 = (v15825 * v15841)
   t20 = -(v15843)
   t21 = -(v15973)
   t22 = (v15963 * v15973)
   t23 = zext<?>(v17749)
   t24 = zext<?>(v17752)
   t25 = zext<?>(v17763)
   t26 = (v17773 * v17653)
   t27 = zext<?>(v17779)
   t28 = zext<?>(v17782)
   t29 = zext<?>(v17797)
   t30 = zext<?>(v17800)
   t31 = zext<?>(v17809)
   t32 = (v17817 >> 0x18)
   t33 = (v17839 >> 0x18)
   t34 = zext<?>(v17859)
   t35 = zext<?>(v17862)
   t36 = concat(0x0, (((~(v17886) & ~(v17890)) == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, (((~(v17921) & ~(v17925)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v17929)
   t39 = zext<?>(v17938)
   t40 = zext<?>(v17952)
   t41 = zext<?>(v17961)
   t42 = (v17962 << 0x18)
   t43 = (v17810 | v17972)
   t44 = zext<?>(v17986)
   t45 = zext<?>(v17997)
   t46 = zext<?>(v18005)
   t47 = (v17775 >> 0x30)
   t48 = (v18031 >> 0x30)
   t49 = concat(0x0, (((~(v18049) & ~(v18053)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v18057)
   t51 = zext<?>(v18071)
   t52 = zext<?>(v18080)
   t53 = concat(0x0, ((v18103 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v18107)
   t55 = zext<?>(v18115)
   t56 = concat(0x0, (((~(v18132) & ~(v18136)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v18140)
   t58 = zext<?>(v18149)
   t59 = concat(0x0, ((v18170 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v18174)
   t61 = zext<?>(v18182)
   t62 = zext<?>(v18190)
   t63 = zext<?>(v18199)
   t64 = zext<?>(v18208)
   t65 = (v18209 << 0x30)
   t66 = (v17979 & v18224)
   t67 = (v18226 | v18217)
   t68 = (v18242 ^ v18240)
   t69 = (v18244 * v18240)
   t70 = (v18274 >> 0x3a)
   t71 = (v18285 >> 0x20)
   t72 = zext<?>(v18294)
   t73 = (v18287 >> (zext<64>(extract<7:0>(v18278)) & 0x3f))
   t74 = (v18306 ^ v18304)
   t75 = (v18308 * v18304)
   t76 = (v18319 >> 0x3a)
   t77 = (v18297 ^ v18251)
   t78 = (v18337 >> 0x20)
   t79 = zext<?>(v18346)
   t80 = (v18339 >> (zext<64>(extract<7:0>(v18323)) & 0x3f))
   t81 = (v18330 * v18240)
   t82 = (v18349 ^ v18315)
   t83 = (v18360 * v18304)
   t84 = (v18367 ^ v18356)
   t85 = (v18378 ^ v18371)
   t86 = concat(0xe3ee, ((v18385 == 1) ? 0x1 : 0x0))
   t87 = (v18406 ^ v18404)
   t88 = (v18408 * v18404)
   t89 = (v18419 >> 0x3a)
   t90 = (v18430 >> 0x20)
   t91 = zext<?>(v18439)
   t92 = (v18432 >> (zext<64>(extract<7:0>(v18423)) & 0x3f))
   t93 = (v18442 ^ v18415)
   t94 = (v18449 * v18404)
   t95 = (v18456 ^ v18356)
   t96 = (v18467 ^ v18460)
   t97 = concat(extract<63:8>(v18460), ((v18474 == 1) ? 0x1 : 0x0))
   t98 = (v18495 ^ v18493)
   t99 = (v18497 * v18493)
  t100 = (v18508 >> 0x3a)
  t101 = (v18519 >> 0x20)
  t102 = zext<?>(v18528)
  t103 = (v18521 >> (zext<64>(extract<7:0>(v18512)) & 0x3f))
  t104 = (v18531 ^ v18504)
  t105 = (v18538 * v18493)
  t106 = (v18545 ^ v18356)
  t107 = concat(extract<63:8>(v18460), (((v18474 == 1) ? 0x1 : 0x0) & ((v18385 == 1) ? 0x1 : 0x0)))
  t108 = (v18563 ^ v18549)
  t109 = concat(0x0, ((v18577 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v18592)
  t111 = (v18604 ^ v18602)
  t112 = (v18606 * v18602)
  t113 = (v18617 >> 0x3a)
  t114 = (v18628 >> 0x20)
  t115 = zext<?>(v18637)
  t116 = (v18630 >> (zext<64>(extract<7:0>(v18621)) & 0x3f))
  t117 = (v18640 ^ v18613)
  t118 = (v18656 ^ v18654)
  t119 = (v18658 * v18654)
  t120 = (v18669 >> 0x3a)
  t121 = (v18647 * v18602)
  t122 = (v18684 >> 0x20)
  t123 = zext<?>(v18693)
  t124 = (v18686 >> (zext<64>(extract<7:0>(v18673)) & 0x3f))
  t125 = (v18696 ^ v18665)
  t126 = (v18703 * v18654)
  t127 = zext<?>(v18715)
  t128 = zext<?>(v18718)
  t129 = (v18680 ^ v18710)
  t130 = (v18733 ^ v18726)
  t131 = concat(0xe3ee, ((v18740 == 1) ? 0x1 : 0x0))
  t132 = (v18761 ^ v18759)
  t133 = (v18763 * v18759)
  t134 = (v18774 >> 0x3a)
  t135 = (v18789 >> 0x20)
  t136 = zext<?>(v18798)
  t137 = (v18791 >> (zext<64>(extract<7:0>(v18782)) & 0x3f))
  t138 = (v18801 ^ v18770)
  t139 = (v18808 * v18759)
  t140 = (v18815 ^ v18710)
  t141 = (v18826 ^ v18819)
  t142 = concat(extract<63:8>(v18828), ((v18833 == 1) ? 0x1 : 0x0))
  t143 = (v18233 ^ v18852)
  t144 = (v18854 * v18852)
  t145 = (v18865 >> 0x3a)
  t146 = (v18876 >> 0x20)
  t147 = zext<?>(v18885)
  t148 = (v18878 >> (zext<64>(extract<7:0>(v18869)) & 0x3f))
  t149 = (v18888 ^ v18861)
  t150 = (v18895 * v18852)
  t151 = (v18902 ^ v18710)
  t152 = zext<?>(v18913)
  t153 = concat(extract<63:8>(v18914), (((v18833 == 1) ? 0x1 : 0x0) & ((v18740 == 1) ? 0x1 : 0x0)))
  t154 = (v18923 ^ v18906)
  t155 = concat(0x0, ((v18930 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v18955)
  t157 = zext<?>(v18958)
  t158 = zext<?>(v18966)
  t159 = (v19028 * v18967)
  t160 = (v19020 + v19030)
  t161 = zext<?>(v19059)
  t162 = zext<?>(v19062)
  t163 = zext<?>(v19103)
  t164 = zext<?>(v19106)
  t165 = zext<?>(v19109)
  t166 = zext<?>(v19118)
  t167 = zext<?>(v19129)
  t168 = zext<?>(v19137)
  t169 = zext<?>(v19146)
  t170 = zext<?>(v19149)
  t171 = zext<?>(v19160)
  t172 = zext<?>(v19184)
  t173 = zext<?>(v19189)
  t174 = zext<?>(v19197)
  t175 = zext<?>(v19205)
  t176 = zext<?>(v19213)
  t177 = concat(0x0, (((~(v19230) & ~(v19234)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v19260) & ~(v19264)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v19268)
  t180 = zext<?>(v19271)
  t181 = (v19280 << 0x18)
  t182 = (v19214 | v19282)
  t183 = (v19296 >> 0x18)
  t184 = zext<?>(v19316)
  t185 = zext<?>(v19336)
  t186 = concat(0x0, (((~(v19353) & ~(v19357)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v19373)
  t188 = zext<?>(v19376)
  t189 = (v19385 >> 0x17)
  t190 = zext<?>(v19405)
  t191 = zext<?>(v19408)
  t192 = zext<?>(v19418)
  t193 = concat(0x0, (((~(v19436) & ~(v19440)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v19444)
  t195 = zext<?>(v19460)
  t196 = zext<?>(v19463)
  t197 = zext<?>(v19474)
  t198 = concat(0x0, (((~(v19492) & ~(v19496)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v19500)
  t200 = zext<?>(v19509)
  t201 = zext<?>(v19518)
  t202 = concat(0x0, ((v19540 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v19544)
  t204 = zext<?>(v19552)
  t205 = concat(extract<63:16>(v19553), (extract<15:0>(v19552) - zext<?>(v19562)))
  t206 = (v19599 ^ v19597)
  t207 = (v19601 * v19597)
  t208 = (v19612 >> 0x1c)
  t209 = zext<?>(v19623)
  t210 = (v19624 << 0x30)
  t211 = (v19639 >> 0x20)
  t212 = zext<?>(v19648)
  t213 = (v19641 >> (zext<64>(extract<7:0>(v19616)) & 0x3f))
  t214 = (v19289 & v19658)
  t215 = (v19660 | v19632)
  t216 = (v19651 ^ v19608)
  t217 = (v19694 ^ v19692)
  t218 = (v19696 * v19692)
  t219 = (v19707 >> 0x1c)
  t220 = (v19685 * v19597)
  t221 = (v19722 >> 0x20)
  t222 = zext<?>(v19731)
  t223 = (v19724 >> (zext<64>(extract<7:0>(v19711)) & 0x3f))
  t224 = (v19734 ^ v19703)
  t225 = (v19741 * v19692)
  t226 = (v19748 ^ v19718)
  t227 = (v19761 ^ v19759)
  t228 = (v19774 * v19759)
  t229 = (v19785 >> 0x1c)
  t230 = (v19800 ^ v19752)
  t231 = (v19809 >> 0x20)
  t232 = zext<?>(v19818)
  t233 = (v19811 >> (zext<64>(extract<7:0>(v19793)) & 0x3f))
  t234 = (v19821 ^ v19781)
  t235 = (v19828 * v19759)
  t236 = (v19835 ^ v19718)
  t237 = (v19857 ^ v19850)
  t238 = (v19859 | v19802)
  t239 = concat(0x0, ((v19878 == 1) ? 0x1 : 0x0))
  t240 = (v19884 ^ v19882)
  t241 = (v19886 * v19882)
  t242 = (v19897 >> 0x1c)
  t243 = (v19908 >> 0x20)
  t244 = zext<?>(v19917)
  t245 = (v19910 >> (zext<64>(extract<7:0>(v19901)) & 0x3f))
  t246 = (v19920 ^ v19893)
  t247 = (v19927 * v19882)
  t248 = (v19934 ^ v19718)
  t249 = concat(0x0, ((v19953 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v19959)
  t251 = (v20003 ^ v20001)
  t252 = (v20007 * v20001)
  t253 = (v20035 >> 0x3c)
  t254 = (v20046 >> 0x20)
  t255 = zext<?>(v20055)
  t256 = (v20048 >> (zext<64>(extract<7:0>(v20039)) & 0x3f))
  t257 = (v20067 ^ v20065)
  t258 = (v20069 * v20065)
  t259 = (v20080 >> 0x3c)
  t260 = (v20091 >> 0x20)
  t261 = zext<?>(v20100)
  t262 = (v20093 >> (zext<64>(extract<7:0>(v20084)) & 0x3f))
  t263 = (v20058 ^ v20014)
  t264 = (v20110 * v20001)
  t265 = (v20103 ^ v20076)
  t266 = (v20130 ^ v20128)
  t267 = (v20143 * v20128)
  t268 = (v20154 >> 0x3c)
  t269 = (v20121 * v20065)
  t270 = (v20117 ^ v20165)
  t271 = (v20176 >> 0x20)
  t272 = zext<?>(v20185)
  t273 = (v20178 >> (zext<64>(extract<7:0>(v20158)) & 0x3f))
  t274 = (v20195 ^ v20169)
  t275 = (v20188 ^ v20150)
  t276 = (v20204 * v20128)
  t277 = (v20211 ^ v20165)
  t278 = (v20235 ^ v20215)
  t279 = (v20237 | v20197)
  t280 = concat(0x0, ((v20269 == 1) ? 0x1 : 0x0))
  t281 = (v20275 ^ v20273)
  t282 = (v20277 * v20273)
  t283 = (v20288 >> 0x3c)
  t284 = (v20299 >> 0x20)
  t285 = zext<?>(v20308)
  t286 = (v20301 >> (zext<64>(extract<7:0>(v20292)) & 0x3f))
  t287 = (v20311 ^ v20284)
  t288 = (v20318 * v20273)
  t289 = concat(0x0, (((v20269 == 1) ? 0x1 : 0x0) & 0x1))
  t290 = (v20325 ^ v20222)
  t291 = concat(0x0, ((v20369 == 1) ? 0x1 : 0x0))
  t292 = (v20388 & v20384)
  t293 = -(v20423)
  t294 = (v20425 & v20384)
  t295 = (v20440 - v20410)
  t296 = (v20386 >> 0x22)
  t297 = (v20410 >> 0x22)
  t298 = (v20442 & v20384)
  t299 = zext<?>(v20490)
  t300 = zext<?>(v20507)
  t301 = zext<?>(v20516)
  t302 = (v20517 << 0x22)
  t303 = (v20525 | v20475)
  t304 = (v20541 ^ v20539)
  t305 = (v20543 * v20539)
  t306 = (v20554 >> 0x3c)
  t307 = (v20565 >> 0x20)
  t308 = zext<?>(v20574)
  t309 = (v20567 >> (zext<64>(extract<7:0>(v20558)) & 0x3f))
  t310 = (v20586 ^ v20584)
  t311 = (v20588 * v20584)
  t312 = (v20599 >> 0x3c)
  t313 = (v20577 ^ v20550)
  t314 = (v20610 * v20539)
  t315 = (v20621 >> 0x20)
  t316 = zext<?>(v20630)
  t317 = (v20623 >> (zext<64>(extract<7:0>(v20603)) & 0x3f))
  t318 = (v20633 ^ v20595)
  t319 = (v20640 * v20584)
  t320 = (v20647 ^ v20617)
  t321 = concat(0x0, ((v20675 == 1) ? 0x1 : 0x0))
  t322 = (v20705 ^ v20692)
  t323 = (v20707 * v20692)
  t324 = (v20718 >> 0x3c)
  t325 = (v20735 >> 0x20)
  t326 = zext<?>(v20744)
  t327 = (v20737 >> (zext<64>(extract<7:0>(v20728)) & 0x3f))
  t328 = (v20747 ^ v20714)
  t329 = (v20754 * v20692)
  t330 = (v20761 ^ v20658)
  t331 = concat(extract<63:8>(v20658), ((v20793 == 1) ? 0x1 : 0x0))
  t332 = (v20803 ^ v20801)
  t333 = (v20805 * v20801)
  t334 = (v20816 >> 0x3c)
  t335 = (v20827 >> 0x20)
  t336 = zext<?>(v20836)
  t337 = (v20829 >> (zext<64>(extract<7:0>(v20820)) & 0x3f))
  t338 = (v20839 ^ v20812)
  t339 = (v20846 * v20801)
  t340 = zext<?>(v20857)
  t341 = concat(extract<63:8>(v20858), (((v20675 == 1) ? 0x1 : 0x0) & ((v20793 == 1) ? 0x1 : 0x0)))
  t342 = concat(extract<63:8>(v20858), ((((v20675 == 1) ? 0x1 : 0x0) & ((v20793 == 1) ? 0x1 : 0x0)) & 0x1))
  t343 = (v20853 ^ v20772)
  t344 = concat(0x0, ((v20896 == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v20900)
  t346 = concat(extract<63:8>(v20658), 0x7a)
  t347 = zext<?>(v20948)
  t348 = zext<?>(v21000)
  t349 = zext<?>(v21046)
  t350 = zext<?>(v21049)
  t351 = zext<?>(v21158)
  t352 = zext<?>(v21161)
  t353 = zext<?>(v21355)
  t354 = zext<?>(v21360)
  t355 = (v21399 | v21361)
  t356 = (v21434 | v19960)
  t357 = (v21448 | v21401)
  t358 = (v21469 * v21462)
  t359 = (v21488 + v21471)
  t360 = (v21498 * v21462)
  t361 = (v21504 + v21500)
  t362 = (v21514 * v21475)
  t363 = (v21520 + v21516)
  t364 = (v21490 * v15583)
  t365 = (v21530 * v16171)
  t366 = (v21553 * v18967)
  t367 = (v21571 + v21653)
  t368 = zext<?>(v21684)
  t369 = zext<?>(v21687)
  t370 = zext<?>(v21697)
  t371 = zext<?>(v21700)
  t372 = zext<?>(v21705)
  t373 = zext<?>(v21713)
  t374 = zext<?>(v21722)
  t375 = zext<?>(v21725)
  t376 = zext<?>(v21736)
  t377 = zext<?>(v21746)
  t378 = zext<?>(v21749)
  t379 = zext<?>(v21768)
  t380 = zext<?>(v21771)
  t381 = concat(0x0, ((v21788 == 1) ? 0x1 : 0x0))
  t382 = concat(0x0, (((~(v21805) & ~(v21809)) == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v21815)
  t384 = zext<?>(v21818)
  t385 = zext<?>(v21829)
  t386 = zext<?>(v21838)
  t387 = (v21839 << 0x18)
  t388 = (v21737 | v21849)
  t389 = zext<?>(v21863)
  t390 = (v21871 >> 0x30)
  t391 = (v21891 >> 0x2f)
  t392 = zext<?>(v21911)
  t393 = zext<?>(v21914)
  t394 = zext<?>(v21922)
  t395 = concat(0x0, ((v21939 == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v21947)
  t397 = zext<?>(v21952)
  t398 = zext<?>(v21972)
  t399 = zext<?>(v21981)
  t400 = concat(0x0, ((v22004 == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v22008)
  t402 = zext<?>(v22016)
  t403 = concat(0x0, (((~(v22033) & ~(v22037)) == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v22041)
  t405 = zext<?>(v22049)
  t406 = zext<?>(v22058)
  t407 = concat(0x0, ((v22081 == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v22085)
  t409 = zext<?>(v22093)
  t410 = zext<?>(v22101)
  t411 = zext<?>(v22109)
  t412 = zext<?>(v22118)
  t413 = zext<?>(v22127)
  t414 = (v22128 << 0x30)
  t415 = (v21856 & v22143)
  t416 = (v22145 | v22136)
  t417 = (v22218 * v22256)
  t418 = (v22248 + v22258)
  t419 = (v22293 * v22256)
  t420 = (v22311 + v22319)
  t421 = (v22354 * v22256)
  t422 = (v22372 + v22380)
  t423 = (v22413 * v22256)
  t424 = (v22435 ^ v22433)
  t425 = (v22437 * v22433)
  t426 = (v22448 >> 0x1c)
  t427 = (v22469 >> 0x20)
  t428 = zext<?>(v22478)
  t429 = (v22471 >> (zext<64>(extract<7:0>(v22452)) & 0x3f))
  t430 = (v22461 + v22421)
  t431 = (v22481 ^ v22444)
  t432 = (v22496 * v22433)
  t433 = (v22503 ^ v19718)
  t434 = (v22587 + v22507)
  t435 = (v22589 * v19960)
  t436 = (v22635 ^ v22633)
  t437 = (v22637 * v22633)
  t438 = (v22648 >> 0x3c)
  t439 = (v22661 >> 0x20)
  t440 = zext<?>(v22670)
  t441 = (v22663 >> (zext<64>(extract<7:0>(v22654)) & 0x3f))
  t442 = (v22673 ^ v22644)
  t443 = (v22680 * v22633)
  t444 = (v22687 ^ v20165)
  t445 = (v22698 - v22597)
  t446 = (v22708 + v22597)
  t447 = (v22691 - v22712)
  t448 = (v22730 ^ v22728)
  t449 = (v22732 * v22728)
  t450 = (v22743 >> 0x3c)
  t451 = (v22754 + v22720)
  t452 = (v22764 >> 0x20)
  t453 = zext<?>(v22773)
  t454 = (v22766 >> (zext<64>(extract<7:0>(v22747)) & 0x3f))
  t455 = (v22776 ^ v22739)
  t456 = (v22783 * v22728)
  t457 = (v22790 ^ v20658)
  t458 = (v22756 * v21361)
  t459 = (v22812 + v22712)
  t460 = (v22824 - v22816)
  t461 = (v22834 + v22826)
  t462 = (v22836 * v21050)
  t463 = (v22844 + v22816)
  t464 = concat(extract<63:8>(v22774), 0x7a)
  t465 = (v22882 - v22848)
  t466 = (v22896 - v22848)
  t467 = (v22943 - v22848)
  t468 = (v22978 + v22970)
  t469 = (v22848 + v22990)
  t470 = (v23027 + v23019)
  t471 = (v23066 * v23062)
  t472 = (v23101 * v23062)
  t473 = extract<63:56>(v2059)
  t474 = extract<55:48>(v2059)
  t475 = extract<47:40>(v2059)
  t476 = extract<39:32>(v2059)
  t477 = extract<31:24>(v2059)
  t478 = extract<23:16>(v2059)
  t479 = extract<15:8>(v2059)
  t480 = extract<63:56>(v2050)
  t481 = extract<55:48>(v2050)
  t482 = extract<47:40>(v2050)
  t483 = extract<39:32>(v2050)
  t484 = extract<31:24>(v2050)
  t485 = extract<23:16>(v2050)
  t486 = extract<15:8>(v2050)
  t487 = extract<63:56>(v2056)
  t488 = extract<55:48>(v2056)
  t489 = extract<47:40>(v2056)
  t490 = extract<39:32>(v2056)
  t491 = extract<31:24>(v2056)
  t492 = extract<23:16>(v2056)
  t493 = extract<15:8>(v2056)
  t494 = extract<63:56>(v2048)
  t495 = extract<55:48>(v2048)
  t496 = extract<47:40>(v2048)
  t497 = extract<39:32>(v2048)
  t498 = extract<31:24>(v2048)
  t499 = extract<23:16>(v2048)
  t500 = extract<15:8>(v2048)
  t501 = extract<63:56>(v2049)
  t502 = extract<55:48>(v2049)
  t503 = extract<47:40>(v2049)
  t504 = extract<39:32>(v2049)
  t505 = extract<31:24>(v2049)
  t506 = extract<23:16>(v2049)
  t507 = extract<15:8>(v2049)
  t508 = extract<63:56>(v2055)
  t509 = extract<55:48>(v2055)
  t510 = extract<47:40>(v2055)
  t511 = extract<39:32>(v2055)
  t512 = extract<31:24>(v2055)
  t513 = extract<23:16>(v2055)
  t514 = extract<15:8>(v2055)
  t515 = extract<63:56>(v2054)
  t516 = extract<55:48>(v2054)
  t517 = extract<47:40>(v2054)
  t518 = extract<39:32>(v2054)
  t519 = extract<31:24>(v2054)
  t520 = extract<23:16>(v2054)
  t521 = extract<15:8>(v2054)
  t522 = extract<63:56>(v2051)
  t523 = extract<55:48>(v2051)
  t524 = extract<47:40>(v2051)
  t525 = extract<39:32>(v2051)
  t526 = extract<31:24>(v2051)
  t527 = extract<23:16>(v2051)
  t528 = extract<15:8>(v2051)
  t529 = extract<63:56>(v2247)
  t530 = extract<55:48>(v2247)
  t531 = extract<47:40>(v2247)
  t532 = extract<39:32>(v2247)
  t533 = extract<31:24>(v2247)
  t534 = extract<23:16>(v2247)
  t535 = extract<15:8>(v2247)
  t536 = extract<63:56>(v2058)
  t537 = extract<55:48>(v2058)
  t538 = extract<47:40>(v2058)
  t539 = extract<39:32>(v2058)
  t540 = extract<31:24>(v2058)
  t541 = extract<23:16>(v2058)
  t542 = extract<15:8>(v2058)
  t543 = extract<63:56>(v2053)
  t544 = extract<55:48>(v2053)
  t545 = extract<47:40>(v2053)
  t546 = extract<39:32>(v2053)
  t547 = extract<31:24>(v2053)
  t548 = extract<23:16>(v2053)
  t549 = extract<15:8>(v2053)
  t550 = extract<63:56>(v2057)
  t551 = extract<55:48>(v2057)
  t552 = extract<47:40>(v2057)
  t553 = extract<39:32>(v2057)
  t554 = extract<31:24>(v2057)
  t555 = extract<23:16>(v2057)
  t556 = extract<15:8>(v2057)
  t557 = extract<63:56>(v3346)
  t558 = extract<55:48>(v3346)
  t559 = extract<47:40>(v3346)
  t560 = extract<39:32>(v3346)
  t561 = extract<31:24>(v3346)
  t562 = extract<23:16>(v3346)
  t563 = extract<15:8>(v3346)
  t564 = extract<63:56>(v3359)
  t565 = extract<55:48>(v3359)
  t566 = extract<47:40>(v3359)
  t567 = extract<39:32>(v3359)
  t568 = extract<31:24>(v3359)
  t569 = extract<23:16>(v3359)
  t570 = extract<15:8>(v3359)
  t571 = extract<63:56>(v3385)
  t572 = extract<55:48>(v3385)
  t573 = extract<47:40>(v3385)
  t574 = extract<39:32>(v3385)
  t575 = extract<31:24>(v3385)
  t576 = extract<23:16>(v3385)
  t577 = extract<15:8>(v3385)
  t578 = extract<63:56>(v3398)
  t579 = extract<55:48>(v3398)
  t580 = extract<47:40>(v3398)
  t581 = extract<39:32>(v3398)
  t582 = extract<31:24>(v3398)
  t583 = extract<23:16>(v3398)
  t584 = extract<15:8>(v3398)
  t585 = extract<63:56>(v3424)
  t586 = extract<55:48>(v3424)
  t587 = extract<47:40>(v3424)
  t588 = extract<39:32>(v3424)
  t589 = extract<31:24>(v3424)
  t590 = extract<23:16>(v3424)
  t591 = extract<15:8>(v3424)
  t592 = extract<63:56>(v3437)
  t593 = extract<55:48>(v3437)
  t594 = extract<47:40>(v3437)
  t595 = extract<39:32>(v3437)
  t596 = extract<31:24>(v3437)
  t597 = extract<23:16>(v3437)
  t598 = extract<15:8>(v3437)
  t599 = extract<63:56>(v3450)
  t600 = extract<55:48>(v3450)
  t601 = extract<47:40>(v3450)
  t602 = extract<39:32>(v3450)
  t603 = extract<31:24>(v3450)
  t604 = extract<23:16>(v3450)
  t605 = extract<15:8>(v3450)
  t606 = extract<63:56>(v3463)
  t607 = extract<55:48>(v3463)
  t608 = extract<47:40>(v3463)
  t609 = extract<39:32>(v3463)
  t610 = extract<31:24>(v3463)
  t611 = extract<23:16>(v3463)
  t612 = extract<15:8>(v3463)
  t613 = extract<63:56>(v12015)
  t614 = extract<55:48>(v12015)
  t615 = extract<47:40>(v12015)
  t616 = extract<39:32>(v12015)
  t617 = extract<31:24>(v12015)
  t618 = extract<23:16>(v12015)
  t619 = extract<15:8>(v12015)
  t620 = extract<63:56>(v12799)
  t621 = extract<55:48>(v12799)
  t622 = extract<47:40>(v12799)
  t623 = extract<39:32>(v12799)
  t624 = extract<31:24>(v12799)
  t625 = extract<23:16>(v12799)
  t626 = extract<15:8>(v12799)
  t627 = extract<63:56>(v13036)
  t628 = extract<55:48>(v13036)
  t629 = extract<47:40>(v13036)
  t630 = extract<39:32>(v13036)
  t631 = extract<31:24>(v13036)
  t632 = extract<23:16>(v13036)
  t633 = extract<15:8>(v13036)
  t634 = extract<63:56>(v13259)
  t635 = extract<55:48>(v13259)
  t636 = extract<47:40>(v13259)
  t637 = extract<39:32>(v13259)
  t638 = extract<31:24>(v13259)
  t639 = extract<23:16>(v13259)
  t640 = extract<15:8>(v13259)
  t641 = extract<63:56>(v13498)
  t642 = extract<55:48>(v13498)
  t643 = extract<47:40>(v13498)
  t644 = extract<39:32>(v13498)
  t645 = extract<31:24>(v13498)
  t646 = extract<23:16>(v13498)
  t647 = extract<15:8>(v13498)
  t648 = extract<63:56>(v15557)
  t649 = extract<55:48>(v15557)
  t650 = extract<47:40>(v15557)
  t651 = extract<39:32>(v15557)
  t652 = extract<31:24>(v15557)
  t653 = extract<23:16>(v15557)
  t654 = extract<15:8>(v15557)
  t655 = extract<63:56>(v15570)
  t656 = extract<55:48>(v15570)
  t657 = extract<47:40>(v15570)
  t658 = extract<39:32>(v15570)
  t659 = extract<31:24>(v15570)
  t660 = extract<23:16>(v15570)
  t661 = extract<15:8>(v15570)
  t662 = extract<63:56>(v15583)
  t663 = extract<55:48>(v15583)
  t664 = extract<47:40>(v15583)
  t665 = extract<39:32>(v15583)
  t666 = extract<31:24>(v15583)
  t667 = extract<23:16>(v15583)
  t668 = extract<15:8>(v15583)
  t669 = extract<63:56>(v15596)
  t670 = extract<55:48>(v15596)
  t671 = extract<47:40>(v15596)
  t672 = extract<39:32>(v15596)
  t673 = extract<31:24>(v15596)
  t674 = extract<23:16>(v15596)
  t675 = extract<15:8>(v15596)
  t676 = extract<63:56>(v15622)
  t677 = extract<55:48>(v15622)
  t678 = extract<47:40>(v15622)
  t679 = extract<39:32>(v15622)
  t680 = extract<31:24>(v15622)
  t681 = extract<23:16>(v15622)
  t682 = extract<15:8>(v15622)
  t683 = extract<63:56>(v15944)
  t684 = extract<55:48>(v15944)
  t685 = extract<47:40>(v15944)
  t686 = extract<39:32>(v15944)
  t687 = extract<31:24>(v15944)
  t688 = extract<23:16>(v15944)
  t689 = extract<15:8>(v15944)
  t690 = extract<63:56>(v16171)
  t691 = extract<55:48>(v16171)
  t692 = extract<47:40>(v16171)
  t693 = extract<39:32>(v16171)
  t694 = extract<31:24>(v16171)
  t695 = extract<23:16>(v16171)
  t696 = extract<15:8>(v16171)
  t697 = extract<63:56>(v17538)
  t698 = extract<55:48>(v17538)
  t699 = extract<47:40>(v17538)
  t700 = extract<39:32>(v17538)
  t701 = extract<31:24>(v17538)
  t702 = extract<23:16>(v17538)
  t703 = extract<15:8>(v17538)
  t704 = extract<63:56>(v17653)
  t705 = extract<55:48>(v17653)
  t706 = extract<47:40>(v17653)
  t707 = extract<39:32>(v17653)
  t708 = extract<31:24>(v17653)
  t709 = extract<23:16>(v17653)
  t710 = extract<15:8>(v17653)
  t711 = extract<31:0>(v17747)
  t712 = -(v17749)
  t713 = (v17752 & 0xffffff)
  t714 = extract<31:0>(v17775)
  t715 = (v17779 & 0xffffff)
  t716 = extract<31:24>(v17782)
  t717 = extract<23:16>(v17782)
  t718 = extract<15:8>(v17782)
  t719 = extract<7:0>(v17782)
  t720 = (v17797 - extract<31:0>(v17747))
  t721 = (v17800 & 0xffffff)
  t722 = extract<63:56>(v17747)
  t723 = extract<55:48>(v17747)
  t724 = extract<47:40>(v17747)
  t725 = extract<39:32>(v17747)
  t726 = extract<31:24>(v17747)
  t727 = extract<23:16>(v17747)
  t728 = extract<15:8>(v17747)
  t729 = extract<63:56>(v17775)
  t730 = extract<55:48>(v17775)
  t731 = extract<47:40>(v17775)
  t732 = extract<39:32>(v17775)
  t733 = extract<31:24>(v17775)
  t734 = extract<23:16>(v17775)
  t735 = extract<15:8>(v17775)
  t736 = extract<31:0>(v17852)
  t737 = (v17859 & 0xffffff)
  t738 = extract<31:24>(v17862)
  t739 = extract<23:16>(v17862)
  t740 = extract<15:8>(v17862)
  t741 = (v17763 - v17809)
  t742 = (v17763 - 0x8b3f3e)
  t743 = (extract<31:0>(v17832) + extract<31:0>(v17927))
  t744 = extract<63:56>(v17852)
  t745 = extract<55:48>(v17852)
  t746 = extract<47:40>(v17852)
  t747 = extract<39:32>(v17852)
  t748 = extract<31:24>(v17852)
  t749 = extract<23:16>(v17852)
  t750 = extract<15:8>(v17852)
  t751 = (v17938 - v17929)
  t752 = (v17952 + extract<31:0>(v17892))
  t753 = -(v17929)
  t754 = (v17986 & 0xffffff)
  t755 = (v17961 & 0xffffff)
  t756 = extract<63:56>(v18013)
  t757 = extract<55:48>(v18013)
  t758 = extract<47:40>(v18013)
  t759 = extract<39:32>(v18013)
  t760 = extract<31:24>(v18013)
  t761 = extract<23:16>(v18013)
  t762 = extract<15:8>(v18013)
  t763 = (v17997 - v18005)
  t764 = extract<31:0>((v17892 + v17852))
  t765 = (v18057 - 0xc2a7511a)
  t766 = (v18071 & 0xffffff)
  t767 = (v18080 - 0xe3ee24)
  t768 = (extract<31:0>(v18105) & extract<31:0>(v17892))
  t769 = (v18107 | extract<31:0>(v18055))
  t770 = (v17997 - 0x8b3f3e)
  t771 = (v17986 - 0xc2a7511a)
  t772 = (v18140 & 0xffffff)
  t773 = (v18149 - 0xe3ee24)
  t774 = (extract<31:0>(v18172) & extract<31:0>(v17927))
  t775 = (v18174 | extract<31:0>(v18138))
  t776 = (v18182 + extract<31:0>(v18033))
  t777 = (v18115 + extract<31:0>(v18013))
  t778 = (v18199 - v18190)
  t779 = extract<31:0>(v18278)
  t780 = extract<31:0>(v18323)
  t781 = extract<63:56>(v18380)
  t782 = extract<55:48>(v18380)
  t783 = extract<47:40>(v18380)
  t784 = extract<39:32>(v18380)
  t785 = extract<31:24>(v18380)
  t786 = extract<23:16>(v18380)
  t787 = extract<15:8>(v18380)
  t788 = ((v18385 == 1) ? 0x1 : 0x0)
  t789 = extract<31:0>(v18423)
  t790 = extract<63:56>(v18469)
  t791 = extract<55:48>(v18469)
  t792 = extract<47:40>(v18469)
  t793 = extract<39:32>(v18469)
  t794 = extract<31:24>(v18469)
  t795 = extract<23:16>(v18469)
  t796 = extract<15:8>(v18469)
  t797 = extract<31:0>(v18512)
  t798 = extract<63:56>(v18572)
  t799 = extract<55:48>(v18572)
  t800 = extract<47:40>(v18572)
  t801 = extract<39:32>(v18572)
  t802 = extract<31:24>(v18572)
  t803 = extract<23:16>(v18572)
  t804 = extract<15:8>(v18572)
  t805 = extract<31:0>(v18590)
  t806 = extract<31:0>(v18621)
  t807 = extract<31:0>(v18673)
  t808 = (((v18474 == 1) ? 0x1 : 0x0) & ((v18385 == 1) ? 0x1 : 0x0))
  t809 = zext<?>(v18714)
  t810 = (v18715 & v18592)
  t811 = extract<63:56>(v18735)
  t812 = extract<55:48>(v18735)
  t813 = extract<47:40>(v18735)
  t814 = extract<39:32>(v18735)
  t815 = extract<31:24>(v18735)
  t816 = extract<23:16>(v18735)
  t817 = extract<15:8>(v18735)
  t818 = extract<31:0>(v18782)
  t819 = extract<63:56>(v18828)
  t820 = extract<55:48>(v18828)
  t821 = extract<47:40>(v18828)
  t822 = extract<39:32>(v18828)
  t823 = extract<31:24>(v18828)
  t824 = extract<23:16>(v18828)
  t825 = extract<15:8>(v18828)
  t826 = extract<31:0>(v18869)
  t827 = extract<31:0>(v18846)
  t828 = extract<63:56>(v18925)
  t829 = extract<55:48>(v18925)
  t830 = extract<47:40>(v18925)
  t831 = extract<39:32>(v18925)
  t832 = extract<31:24>(v18925)
  t833 = extract<23:16>(v18925)
  t834 = extract<15:8>(v18925)
  t835 = ((v18930 == 1) ? 0x1 : 0x0)
  t836 = extract<31:0>(v18945)
  t837 = (((v18833 == 1) ? 0x1 : 0x0) & ((v18740 == 1) ? 0x1 : 0x0))
  t838 = zext<?>(v18954)
  t839 = (v18955 & extract<31:0>(v18945))
  t840 = (v18958 | v18718)
  t841 = extract<63:56>(v18967)
  t842 = extract<55:48>(v18967)
  t843 = extract<47:40>(v18967)
  t844 = extract<39:32>(v18967)
  t845 = extract<31:24>(v18966)
  t846 = extract<23:16>(v18966)
  t847 = extract<15:8>(v18966)
  t848 = extract<31:0>(v19055)
  t849 = (v19059 & 0x1f83bc)
  t850 = extract<31:0>((v19063 * 0x2))
  t851 = (v19106 - v19103)
  t852 = (v19109 + 0x1f83bc)
  t853 = (v19118 | 0x7ffff)
  t854 = -(v19103)
  t855 = extract<31:0>((v19055 + v19138))
  t856 = (v19146 + 0x2783bb)
  t857 = (v19149 - v19129)
  t858 = (v19184 & 0xffffff)
  t859 = (v19118 & 0xffffff)
  t860 = (v19149 & 0xffffff)
  t861 = (v19160 & 0xffffff)
  t862 = (v19197 - v19205)
  t863 = extract<63:56>(v19198)
  t864 = extract<55:48>(v19198)
  t865 = extract<47:40>(v19198)
  t866 = extract<39:32>(v19198)
  t867 = extract<31:24>(v19197)
  t868 = extract<23:16>(v19197)
  t869 = extract<15:8>(v19197)
  t870 = (v19213 - v19205)
  t871 = extract<31:0>(v19249)
  t872 = (v19268 - extract<31:0>(v19266))
  t873 = extract<63:56>(v19298)
  t874 = extract<55:48>(v19298)
  t875 = extract<47:40>(v19298)
  t876 = extract<39:32>(v19298)
  t877 = extract<31:24>(v19298)
  t878 = extract<23:16>(v19298)
  t879 = extract<15:8>(v19298)
  t880 = (0x1f83bc + extract<31:0>(v19055))
  t881 = extract<63:56>(v19055)
  t882 = extract<55:48>(v19055)
  t883 = extract<47:40>(v19055)
  t884 = extract<39:32>(v19055)
  t885 = extract<31:24>(v19055)
  t886 = extract<23:16>(v19055)
  t887 = extract<15:8>(v19055)
  t888 = (v19316 & 0xffffff)
  t889 = (v19189 - v19336)
  t890 = extract<7:0>(v19298)
  t891 = zext<?>(v19372)
  t892 = (v19373 + extract<31:0>(v19359))
  t893 = extract<63:56>(v19387)
  t894 = extract<55:48>(v19387)
  t895 = extract<47:40>(v19387)
  t896 = extract<39:32>(v19387)
  t897 = extract<31:24>(v19387)
  t898 = extract<23:16>(v19387)
  t899 = extract<15:8>(v19387)
  t900 = extract<31:0>(v19387)
  t901 = (v19405 & 0x1ba)
  t902 = (v19376 - v19408)
  t903 = (v19197 - v19336)
  t904 = (v19418 - extract<31:0>(v19442))
  t905 = extract<31:0>(v19442)
  t906 = extract<31:0>((v19445 + v19249))
  t907 = (v19460 + 0xdd)
  t908 = (v19444 + 0xdd)
  t909 = (v19271 - v19463)
  t910 = (v19408 - v19376)
  t911 = (v19500 + extract<31:0>(v19442))
  t912 = (v19509 - extract<31:0>(v19266))
  t913 = (v19518 - 0xdd)
  t914 = (extract<31:0>(v19542) & extract<31:0>(v19266))
  t915 = (v19544 | extract<31:0>(v19498))
  t916 = (v19463 - v19474)
  t917 = -(extract<31:0>(v19568))
  t918 = extract<31:0>(v19616)
  t919 = extract<63:56>(v19667)
  t920 = extract<55:48>(v19667)
  t921 = extract<47:40>(v19667)
  t922 = extract<39:32>(v19667)
  t923 = extract<31:24>(v19667)
  t924 = extract<23:16>(v19667)
  t925 = extract<15:8>(v19667)
  t926 = extract<31:0>(v19711)
  t927 = extract<63:56>(v19595)
  t928 = extract<55:48>(v19595)
  t929 = extract<47:40>(v19595)
  t930 = extract<39:32>(v19595)
  t931 = extract<31:24>(v19595)
  t932 = extract<23:16>(v19595)
  t933 = extract<15:8>(v19595)
  t934 = extract<31:0>(v19793)
  t935 = extract<63:56>(v19718)
  t936 = extract<55:48>(v19718)
  t937 = extract<47:40>(v19718)
  t938 = extract<39:32>(v19718)
  t939 = extract<31:24>(v19718)
  t940 = extract<23:16>(v19718)
  t941 = extract<15:8>(v19718)
  t942 = extract<31:0>(v19901)
  t943 = (v19938 - v19945)
  t944 = (extract<31:0>(v19957) & extract<31:0>(v19880))
  t945 = extract<63:56>(v19960)
  t946 = extract<55:48>(v19960)
  t947 = extract<47:40>(v19960)
  t948 = extract<39:32>(v19960)
  t949 = extract<31:24>(v19959)
  t950 = extract<23:16>(v19959)
  t951 = extract<15:8>(v19959)
  t952 = extract<31:0>(v20039)
  t953 = extract<31:0>(v20084)
  t954 = extract<63:56>(v20005)
  t955 = extract<55:48>(v20005)
  t956 = extract<47:40>(v20005)
  t957 = extract<39:32>(v20005)
  t958 = extract<31:24>(v20005)
  t959 = extract<23:16>(v20005)
  t960 = extract<15:8>(v20005)
  t961 = extract<31:0>(v20158)
  t962 = extract<63:56>(v20165)
  t963 = extract<55:48>(v20165)
  t964 = extract<47:40>(v20165)
  t965 = extract<39:32>(v20165)
  t966 = extract<31:24>(v20165)
  t967 = extract<23:16>(v20165)
  t968 = extract<15:8>(v20165)
  t969 = extract<31:0>(v20292)
  t970 = (v20347 - v20354)
  t971 = extract<63:56>(v20390)
  t972 = extract<55:48>(v20390)
  t973 = extract<47:40>(v20390)
  t974 = extract<39:32>(v20390)
  t975 = extract<31:24>(v20390)
  t976 = extract<23:16>(v20390)
  t977 = extract<15:8>(v20390)
  t978 = extract<63:56>(v20410)
  t979 = extract<55:48>(v20410)
  t980 = extract<47:40>(v20410)
  t981 = extract<39:32>(v20410)
  t982 = extract<31:24>(v20410)
  t983 = extract<23:16>(v20410)
  t984 = extract<15:8>(v20410)
  t985 = extract<63:56>(v20450)
  t986 = extract<55:48>(v20450)
  t987 = extract<47:40>(v20450)
  t988 = extract<39:32>(v20450)
  t989 = extract<31:24>(v20450)
  t990 = extract<23:16>(v20450)
  t991 = extract<15:8>(v20450)
  t992 = (v20475 - v20397)
  t993 = (extract<31:0>(v20450) + zext<?>(v20484))
  t994 = (v20433 - 0x1)
  t995 = ((v20490 + 0xffffffff) + zext<?>(v20501))
  t996 = (v20507 - extract<31:0>(v20468))
  t997 = extract<31:0>(v20558)
  t998 = extract<31:0>(v20603)
  t999 = (v20651 - v20660)
  t1000 = extract<63:56>(v20532)
  t1001 = extract<55:48>(v20532)
  t1002 = extract<47:40>(v20532)
  t1003 = extract<39:32>(v20532)
  t1004 = extract<31:24>(v20532)
  t1005 = extract<23:16>(v20532)
  t1006 = extract<15:8>(v20532)
  t1007 = extract<31:0>(v20728)
  t1008 = extract<63:56>(v20658)
  t1009 = extract<55:48>(v20658)
  t1010 = extract<47:40>(v20658)
  t1011 = extract<39:32>(v20658)
  t1012 = extract<31:24>(v20658)
  t1013 = extract<23:16>(v20658)
  t1014 = extract<15:8>(v20658)
  t1015 = (v20765 - v20785)
  t1016 = extract<31:0>(v20820)
  t1017 = extract<31:0>(v20679)
  t1018 = (v20874 - v20881)
  t1019 = extract<31:0>(v20898)
  t1020 = ((v20896 == 1) ? 0x1 : 0x0)
  t1021 = extract<31:0>(v20946)
  t1022 = ((((v20675 == 1) ? 0x1 : 0x0) & ((v20793 == 1) ? 0x1 : 0x0)) & 0x1)
  t1023 = zext<?>(v21045)
  t1024 = (v21046 & v20900)
  t1025 = extract<63:56>(v21050)
  t1026 = extract<55:48>(v21050)
  t1027 = extract<47:40>(v21050)
  t1028 = extract<39:32>(v21050)
  t1029 = extract<31:24>(v21049)
  t1030 = extract<23:16>(v21049)
  t1031 = extract<15:8>(v21049)
  t1032 = (((v20269 == 1) ? 0x1 : 0x0) & 0x1)
  t1033 = zext<?>(v21354)
  t1034 = (extract<31:0>(v21358) & v21355)
  t1035 = extract<63:56>(v21361)
  t1036 = extract<55:48>(v21361)
  t1037 = extract<47:40>(v21361)
  t1038 = extract<39:32>(v21361)
  t1039 = extract<31:24>(v21360)
  t1040 = extract<23:16>(v21360)
  t1041 = extract<15:8>(v21360)
  t1042 = extract<63:56>(v21401)
  t1043 = extract<55:48>(v21401)
  t1044 = extract<47:40>(v21401)
  t1045 = extract<39:32>(v21401)
  t1046 = extract<31:24>(v21401)
  t1047 = extract<23:16>(v21401)
  t1048 = extract<15:8>(v21401)
  t1049 = extract<63:56>(v21462)
  t1050 = extract<55:48>(v21462)
  t1051 = extract<47:40>(v21462)
  t1052 = extract<39:32>(v21462)
  t1053 = extract<31:24>(v21462)
  t1054 = extract<23:16>(v21462)
  t1055 = extract<15:8>(v21462)
  t1056 = extract<63:56>(v21581)
  t1057 = extract<55:48>(v21581)
  t1058 = extract<47:40>(v21581)
  t1059 = extract<39:32>(v21581)
  t1060 = extract<31:24>(v21581)
  t1061 = extract<23:16>(v21581)
  t1062 = extract<15:8>(v21581)
  t1063 = extract<63:56>(v21611)
  t1064 = extract<55:48>(v21611)
  t1065 = extract<47:40>(v21611)
  t1066 = extract<39:32>(v21611)
  t1067 = extract<31:24>(v21611)
  t1068 = extract<23:16>(v21611)
  t1069 = extract<15:8>(v21611)
  t1070 = extract<31:0>(v21682)
  t1071 = (v21684 & 0x5cecdb)
  t1072 = extract<31:0>((v21688 * 0x2))
  t1073 = extract<31:0>((v21682 + v21680))
  t1074 = (v21700 & 0xffffff)
  t1075 = -(v21697)
  t1076 = extract<31:0>((v21682 + v21714))
  t1077 = (v21722 + 0x5cecdb)
  t1078 = (v21725 & 0xffffff)
  t1079 = extract<31:0>(v21744)
  t1080 = (v21746 & 0xffffff)
  t1081 = extract<31:24>(v21749)
  t1082 = extract<23:16>(v21749)
  t1083 = extract<15:8>(v21749)
  t1084 = extract<7:0>(v21749)
  t1085 = extract<31:0>(v21766)
  t1086 = (v21768 & 0x2971e0)
  t1087 = (v21705 - 0x5cecdb)
  t1088 = (v21736 - v21705)
  t1089 = extract<31:0>((v21744 + v21813))
  t1090 = (v21815 + extract<31:0>(v21794))
  t1091 = (v21818 - v21771)
  t1092 = (v21829 - extract<31:0>(v21811))
  t1093 = (v21838 & 0xffffff)
  t1094 = extract<63:56>(v21873)
  t1095 = extract<55:48>(v21873)
  t1096 = extract<47:40>(v21873)
  t1097 = extract<39:32>(v21873)
  t1098 = extract<31:24>(v21873)
  t1099 = extract<23:16>(v21873)
  t1100 = extract<15:8>(v21873)
  t1101 = extract<63:56>(v21893)
  t1102 = extract<55:48>(v21893)
  t1103 = extract<47:40>(v21893)
  t1104 = extract<39:32>(v21893)
  t1105 = extract<31:24>(v21893)
  t1106 = extract<23:16>(v21893)
  t1107 = extract<15:8>(v21893)
  t1108 = extract<31:0>(v21893)
  t1109 = (v21911 & 0x1f72e)
  t1110 = (v21818 & 0xffffff)
  t1111 = (v21922 - 0x14b8f0)
  t1112 = (v21947 - 0xc2a7511a)
  t1113 = extract<63:56>(v21953)
  t1114 = extract<55:48>(v21953)
  t1115 = extract<47:40>(v21953)
  t1116 = extract<39:32>(v21953)
  t1117 = extract<31:24>(v21952)
  t1118 = extract<23:16>(v21952)
  t1119 = extract<15:8>(v21952)
  t1120 = (v21952 + extract<31:0>(v21794))
  t1121 = (v21972 & 0xffffff)
  t1122 = (v21981 - 0xe3ee24)
  t1123 = (extract<31:0>(v22006) & extract<31:0>(v21794))
  t1124 = (v22008 | extract<31:0>(v21945))
  t1125 = (v21863 - v21922)
  t1126 = (v21771 | extract<31:0>(v21811))
  t1127 = (v22041 + 0xc2a7511a)
  t1128 = (v22049 & 0xffffff)
  t1129 = (v22058 - 0x1c11dc)
  t1130 = (extract<31:0>(v22083) & extract<31:0>(v21811))
  t1131 = (v22085 | extract<31:0>(v22039))
  t1132 = (v22093 | v21914)
  t1133 = (v22016 + extract<31:0>(v21873))
  t1134 = (v22109 - v22101)
  t1135 = (v22118 + 0x7b97)
  t1136 = extract<63:56>(v22152)
  t1137 = extract<55:48>(v22152)
  t1138 = extract<47:40>(v22152)
  t1139 = extract<39:32>(v22152)
  t1140 = extract<31:24>(v22152)
  t1141 = extract<23:16>(v22152)
  t1142 = extract<15:8>(v22152)
  t1143 = extract<31:0>(v22452)
  t1144 = extract<63:56>(v22507)
  t1145 = extract<55:48>(v22507)
  t1146 = extract<47:40>(v22507)
  t1147 = extract<39:32>(v22507)
  t1148 = extract<31:24>(v22507)
  t1149 = extract<23:16>(v22507)
  t1150 = extract<15:8>(v22507)
  t1151 = extract<31:0>(v22654)
  t1152 = extract<31:0>(v22747)
  t1153 = extract<63:56>(v22794)
  t1154 = extract<55:48>(v22794)
  t1155 = extract<47:40>(v22794)
  t1156 = extract<39:32>(v22794)
  t1157 = extract<31:24>(v22794)
  t1158 = extract<23:16>(v22794)
  t1159 = extract<15:8>(v22794)
  t1160 = extract<63:56>(v23043)
  t1161 = extract<55:48>(v23043)
  t1162 = extract<47:40>(v23043)
  t1163 = extract<39:32>(v23043)
  t1164 = extract<31:24>(v23043)
  t1165 = extract<23:16>(v23043)
  t1166 = extract<15:8>(v23043)
  t1167 = extract<63:56>(v23101)
  t1168 = extract<55:48>(v23101)
  t1169 = extract<47:40>(v23101)
  t1170 = extract<39:32>(v23101)
  t1171 = extract<31:24>(v23101)
  t1172 = extract<23:16>(v23101)
  t1173 = extract<15:8>(v23101)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d139fe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f44ba9: mov rbp, rsp
    rbp = v2770;

    // 0x180f44bb3: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180f44bbf: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180f44bce: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180f44c1f: add rdx, rcx
    rdx = v2891;

    // 0x180f44c53: mov r11, rax
    r11 = v2956;

    // 0x180f44c56: mov r13, rax
    r13 = v2956;

    // 0x180f44c59: xor r11, rdi
    r11 = v2958;

    // 0x180f44c6b: mov rax, r11
    rax = v2971;

    // 0x180f44c81: mov rbx, r11
    rbx = v2971;

    // 0x180f44c97: mov r15, r13
    r15 = v2962;

    // 0x180f44c9a: xor r15, r14
    r15 = v3031;

    // 0x180f44ca1: mov rax, r15
    rax = v3042;

    // 0x180f44cb1: mov rsi, r15
    rsi = v3042;

    // 0x180f44cbd: xor rsi, r15
    rsi = v3042;

    // 0x180f44cc7: mov rdi, rsi
    rdi = v3093;

    // 0x180f44cf5: mov r11, r13
    r11 = v2962;

    // 0x180f44cf8: xor r11, r14
    r11 = v3134;

    // 0x180f44cff: mov rax, r11
    rax = v3156;

    // 0x180f44d0c: mov rbx, r11
    rbx = v3156;

    // 0x180f44d22: mov r15, rdi
    r15 = v3104;

    // 0x180f44d4e: mov r11, r13
    r11 = v2962;

    // 0x180f44d51: xor r11, rdi
    r11 = v3252;

    // 0x180f44d58: mov rax, r11
    rax = v3263;

    // 0x180f44d61: mov rbx, r11
    rbx = v3263;

    // 0x180f44d89: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f44d94: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f44da0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f44dac: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f44db8: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f44dc4: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f44de2: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180f44df1: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180f44e00: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180f44e0f: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180f44e50: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x180f44e61: mov r11, rax
    r11 = v3519;

    // 0x180f44e82: add rax, r9
    rax = v3550;

    // 0x180f44e8f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2818;

    // 0x180f44e99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2929;

    // 0x180f44e9d: mov rdx, rsi
    rdx = v3599;

    // 0x180f44ec4: add r9, r8
    r9 = v3631;

    // 0x180f44ed4: mov rcx, rsi
    rcx = v3599;

    // 0x180f44eeb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2846;

    // 0x180f44f47: mov r10, rax
    r10 = v3791;

    // 0x180f44f53: mov r15, rdi
    r15 = v3703;

    // 0x180f44f73: mov r11, rax
    r11 = v3872;

    // 0x180f45013: mov r14, r9
    r14 = v4126;

    // 0x180f45016: xor r14, r11
    r14 = v4133;

    // 0x180f4501d: mov rax, r14
    rax = v4144;

    // 0x180f45028: mov r10, r14
    r10 = v4144;

    // 0x180f45041: mov r15, r9
    r15 = v4126;

    // 0x180f45044: xor r15, r14
    r15 = v4186;

    // 0x180f4504b: mov rax, r15
    rax = v4197;

    // 0x180f4505e: mov r12, r15
    r12 = v4197;

    // 0x180f4506a: xor r12, r15
    r12 = v4197;

    // 0x180f4507e: mov r13, r9
    r13 = v4126;

    // 0x180f45081: xor r13, r14
    r13 = v4263;

    // 0x180f45088: mov rax, r13
    rax = v4274;

    // 0x180f4509d: mov r15, r13
    r15 = v4274;

    // 0x180f450b6: xor r9, r12
    r9 = v4323;

    // 0x180f450bd: mov rax, r9
    rax = v4332;

    // 0x180f450cc: mov r14, r9
    r14 = v4332;

    // 0x180f450e5: xor r14, r9
    r14 = v4332;

    // 0x180f450f5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3703;

    // 0x180f45147: mov r10, qword ptr [rbp - 0x10]
    r10 = v3519;

    // 0x180f45167: or rsi, rcx
    rsi = v4557;

    // 0x180f45171: or rsi, qword ptr [rbp - 0xa0]
    rsi = v3558;

    // 0x180f45178: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3672;

    // 0x180f45180: add rax, rcx
    rax = v4542;

    // 0x180f4518d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2818;

    // 0x180f45197: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2929;

    // 0x180f4519b: mov r8, rdx
    r8 = v4620;

    // 0x180f451c2: add r8, r9
    r8 = v4652;

    // 0x180f451d2: mov rcx, rdx
    rcx = v4620;

    // 0x180f451e5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2846;

    // 0x180f45206: mov r8, rax
    r8 = v4709;

    // 0x180f45231: mov r15, rax
    r15 = v4777;

    // 0x180f45252: mov rdx, rax
    rdx = v4819;

    // 0x180f4530e: mov r12, rdx
    r12 = v5092;

    // 0x180f45311: xor r12, r8
    r12 = v5099;

    // 0x180f45318: mov rax, r12
    rax = v5110;

    // 0x180f45325: mov r15, r12
    r15 = v5110;

    // 0x180f45331: xor r15, r12
    r15 = v5110;

    // 0x180f4533e: mov r13, rdx
    r13 = v5092;

    // 0x180f45341: xor r13, r12
    r13 = v5152;

    // 0x180f45348: mov rax, r13
    rax = v5163;

    // 0x180f45355: mov r8, r13
    r8 = v5163;

    // 0x180f45361: xor r8, r13
    r8 = v5163;

    // 0x180f45375: mov rbx, rdx
    rbx = v5092;

    // 0x180f45378: xor rbx, r13
    rbx = v5218;

    // 0x180f4537f: mov rax, rbx
    rax = v5229;

    // 0x180f45395: mov r8, rbx
    r8 = v5229;

    // 0x180f453a1: xor r8, rbx
    r8 = v5229;

    // 0x180f453c0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4715;

    // 0x180f453cf: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4709;

    // 0x180f4540d: xor rdx, rbx
    rdx = v5405;

    // 0x180f45414: mov rax, rdx
    rax = v5414;

    // 0x180f4541d: mov r14, rdx
    r14 = v5414;

    // 0x180f4544b: mov r9, qword ptr [rbp - 0x10]
    r9 = v3519;

    // 0x180f45476: or rsi, rcx
    rsi = v5531;

    // 0x180f45479: or rsi, rdx
    rsi = v5513;

    // 0x180f45480: add rax, r10
    rax = v5503;

    // 0x180f4548d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2818;

    // 0x180f45497: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2929;

    // 0x180f4549b: mov rdx, rdi
    rdx = v5581;

    // 0x180f454c2: add rsi, r8
    rsi = v5617;

    // 0x180f454d2: mov rcx, rdi
    rcx = v5581;

    // 0x180f454e5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2846;

    // 0x180f45502: mov rsi, rax
    rsi = v5670;

    // 0x180f45520: mov rbx, rsi
    rbx = v5678;

    // 0x180f45535: mov r14, rcx
    r14 = v5739;

    // 0x180f45546: mov rsi, rax
    rsi = v5748;

    // 0x180f45573: mov r15, rax
    r15 = v5835;

    // 0x180f45581: mov r9, r8
    r9 = v5676;

    // 0x180f4560a: mov rsi, r11
    rsi = v6077;

    // 0x180f4560d: xor rsi, r14
    rsi = v6084;

    // 0x180f45614: mov rax, rsi
    rax = v6095;

    // 0x180f4561f: mov r8, rsi
    r8 = v6095;

    // 0x180f45635: mov r12, r11
    r12 = v6077;

    // 0x180f45638: xor r12, r15
    r12 = v6130;

    // 0x180f4563f: mov rax, r12
    rax = v6141;

    // 0x180f45647: xor r8, rsi
    r8 = v6095;

    // 0x180f4564e: mov r14, r12
    r14 = v6141;

    // 0x180f4565a: xor r14, r12
    r14 = v6141;

    // 0x180f4566e: mov r12, r11
    r12 = v6077;

    // 0x180f45671: xor r12, rsi
    r12 = v6203;

    // 0x180f45678: mov rax, r12
    rax = v6214;

    // 0x180f4568d: mov r8, r12
    r8 = v6214;

    // 0x180f456c4: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5678;

    // 0x180f456ed: or r8, qword ptr [rbp - 0xa0]
    r8 = v3558;

    // 0x180f4570f: xor r11, rsi
    r11 = v6406;

    // 0x180f45716: mov rax, r11
    rax = v6415;

    // 0x180f4571e: mov rbx, r11
    rbx = v6415;

    // 0x180f4574c: mov r11, qword ptr [rbp - 0x98]
    r11 = v4570;

    // 0x180f45753: or r11, qword ptr [rbp - 0x1b8]
    r11 = v5531;

    // 0x180f4575a: or r11, qword ptr [rbp - 0x130]
    r11 = v5513;

    // 0x180f45761: or r11, r8
    r11 = v6374;

    // 0x180f45764: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3519;

    // 0x180f45784: or r11, rsi
    r11 = v6537;

    // 0x180f4578b: add rax, r13
    rax = v6527;

    // 0x180f45798: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2818;

    // 0x180f457a2: mov r9, qword ptr [rbp - 0x20]
    r9 = v2929;

    // 0x180f457a6: mov rdx, r9
    rdx = v6585;

    // 0x180f457cd: add rdx, rsi
    rdx = v6617;

    // 0x180f457e4: mov rsi, r9
    rsi = v6585;

    // 0x180f457fb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2846;

    // 0x180f4582e: mov r8, rsi
    r8 = v6704;

    // 0x180f4584b: mov r13, rsi
    r13 = v6774;

    // 0x180f45858: mov rcx, rax
    rcx = v6710;

    // 0x180f458f8: mov rsi, rdx
    rsi = v7062;

    // 0x180f458fb: xor rsi, rdi
    rsi = v7069;

    // 0x180f45902: mov rax, rsi
    rax = v7080;

    // 0x180f4590f: mov r15, rsi
    r15 = v7080;

    // 0x180f45925: mov rbx, rdx
    rbx = v7062;

    // 0x180f45928: xor rbx, r8
    rbx = v7115;

    // 0x180f4592f: mov rax, rbx
    rax = v7126;

    // 0x180f4593f: mov rsi, rbx
    rsi = v7126;

    // 0x180f4595f: mov rbx, rdx
    rbx = v7062;

    // 0x180f45962: xor rbx, rdi
    rbx = v7188;

    // 0x180f45969: mov rax, rbx
    rax = v7199;

    // 0x180f4597f: mov rsi, rbx
    rsi = v7199;

    // 0x180f4598b: xor rsi, rbx
    rsi = v7199;

    // 0x180f459ab: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6704;

    // 0x180f459b7: mov r9, qword ptr [rbp - 0x180]
    r9 = v6710;

    // 0x180f459f2: xor rdx, rsi
    rdx = v7368;

    // 0x180f459f9: mov rax, rdx
    rax = v7377;

    // 0x180f45a02: mov r8, rdx
    r8 = v7377;

    // 0x180f45a0e: xor r8, rdx
    r8 = v7377;

    // 0x180f45a3b: or rax, r11
    rax = v6555;

    // 0x180f45a5b: or rax, rdx
    rax = v7497;

    // 0x180f45a65: mov rcx, rax
    rcx = v7515;

    // 0x180f45a6d: add rcx, rsi
    rcx = v7476;

    // 0x180f45aa2: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3753;

    // 0x180f45adc: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5678;

    // 0x180f45af7: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v5739;

    // 0x180f45c00: mov rdi, rdx
    rdi = v8107;

    // 0x180f45c03: mov r10, rdx
    r10 = v8107;

    // 0x180f45c06: xor rdi, rsi
    rdi = v8114;

    // 0x180f45c0d: mov rax, rdi
    rax = v8127;

    // 0x180f45c1a: mov rdx, rdi
    rdx = v8127;

    // 0x180f45c30: mov r9, r10
    r9 = v8118;

    // 0x180f45c33: xor r9, r8
    r9 = v8162;

    // 0x180f45c3a: mov rax, r9
    rax = v8173;

    // 0x180f45c4a: mov rdi, r9
    rdi = v8173;

    // 0x180f45c56: xor rdi, r9
    rdi = v8173;

    // 0x180f45c85: mov rsi, r10
    rsi = v8118;

    // 0x180f45c88: xor rsi, rdx
    rsi = v8256;

    // 0x180f45c8f: mov rax, rsi
    rax = v8278;

    // 0x180f45c98: mov r8, rsi
    r8 = v8278;

    // 0x180f45cca: mov r8, r10
    r8 = v8118;

    // 0x180f45ccd: xor r8, rsi
    r8 = v8348;

    // 0x180f45cd4: mov rax, r8
    rax = v8359;

    // 0x180f45cdd: mov r9, r8
    r9 = v8359;

    // 0x180f45cf1: xor r9, r8
    r9 = v8359;

    // 0x180f45d21: mov r10, qword ptr [rbp - 0xe0]
    r10 = v7515;

    // 0x180f45d28: or r10, rcx
    r10 = v8447;

    // 0x180f45d35: mov r11, qword ptr [rbp - 0x158]
    r11 = v3491;

    // 0x180f45d3c: mov r9, r11
    r9 = v8476;

    // 0x180f45d3f: xor r9, r8
    r9 = v8474;

    // 0x180f45d46: mov rax, qword ptr [rbp - 0xa8]
    rax = v2818;

    // 0x180f45d51: mov rsi, r9
    rsi = v8487;

    // 0x180f45d5e: mov rdx, r9
    rdx = v8487;

    // 0x180f45d74: mov r14, r11
    r14 = v8476;

    // 0x180f45d77: xor r14, rbx
    r14 = v8541;

    // 0x180f45d7e: mov rsi, r14
    rsi = v8552;

    // 0x180f45d86: add r10, qword ptr [rbp - 0x10]
    r10 = v7476;

    // 0x180f45d8a: mov r12, r14
    r12 = v8552;

    // 0x180f45da0: mov r15, r11
    r15 = v8476;

    // 0x180f45da3: xor r15, r13
    r15 = v8593;

    // 0x180f45daa: mov rsi, r15
    rsi = v8604;

    // 0x180f45db9: mov r8, r15
    r8 = v8604;

    // 0x180f45dd9: mov r15, r11
    r15 = v8476;

    // 0x180f45ddc: mov rbx, r11
    rbx = v8476;

    // 0x180f45ddf: xor rbx, r9
    rbx = v8666;

    // 0x180f45de6: mov rsi, rbx
    rsi = v8679;

    // 0x180f45df5: mov r11, rbx
    r11 = v8679;

    // 0x180f45e2f: mov r11, r15
    r11 = v8668;

    // 0x180f45e32: xor r11, r9
    r11 = v8759;

    // 0x180f45e39: mov rsi, r11
    rsi = v8770;

    // 0x180f45e41: or r8, r14
    r8 = v8725;

    // 0x180f45e44: mov rbx, r11
    rbx = v8770;

    // 0x180f45e71: mov r13, qword ptr [rbp - 0x88]
    r13 = v2846;

    // 0x180f45e92: or rcx, r8
    rcx = v8785;

    // 0x180f45ea2: mov r12, qword ptr [rbp - 0x250]
    r12 = v2805;

    // 0x180f45ea9: mov r11, r12
    r11 = v8900;

    // 0x180f45eac: xor r11, r9
    r11 = v8898;

    // 0x180f45eb3: mov rsi, r11
    rsi = v8911;

    // 0x180f45ebb: mov r8, r11
    r8 = v8911;

    // 0x180f45ed1: mov r15, r12
    r15 = v8900;

    // 0x180f45ed4: xor r15, r14
    r15 = v8944;

    // 0x180f45edb: mov rsi, r15
    rsi = v8955;

    // 0x180f45eea: mov r11, r15
    r11 = v8955;

    // 0x180f45f0a: mov r15, r12
    r15 = v8900;

    // 0x180f45f0d: xor r15, r14
    r15 = v9017;

    // 0x180f45f14: mov rsi, r15
    rsi = v9028;

    // 0x180f45f29: mov r11, r15
    r11 = v9028;

    // 0x180f45f49: mov r15, r12
    r15 = v8900;

    // 0x180f45f4c: xor r15, r14
    r15 = v9088;

    // 0x180f45f53: mov rsi, r15
    rsi = v9099;

    // 0x180f45f68: mov r11, r15
    r11 = v9099;

    // 0x180f45fa2: imul rdx, rax
    rdx = v8874;

    // 0x180f45fa6: mov rax, qword ptr [rbp - 0xa8]
    rax = v2818;

    // 0x180f45fb0: mov r10, rax
    r10 = v9210;

    // 0x180f45fce: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8118;

    // 0x180f45fd5: xor r9, r8
    r9 = v9240;

    // 0x180f45fdc: mov rax, r9
    rax = v9251;

    // 0x180f45feb: add rsi, rdx
    rsi = v9204;

    // 0x180f45fee: mov rdx, r9
    rdx = v9251;

    // 0x180f4600b: mov rax, rdx
    rax = v9309;

    // 0x180f4601e: mov r8, rcx
    r8 = v9339;

    // 0x180f4602b: mov r15, qword ptr [rbp - 0x180]
    r15 = v6710;

    // 0x180f46032: mov rdi, r15
    rdi = v9351;

    // 0x180f46035: xor rdi, rdx
    rdi = v9349;

    // 0x180f4603c: mov rax, rdi
    rax = v9362;

    // 0x180f46047: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8447;

    // 0x180f46070: sub rbx, r8
    rbx = v9416;

    // 0x180f46073: mov r8, rdi
    r8 = v9362;

    // 0x180f46089: mov r14, r15
    r14 = v9351;

    // 0x180f4608c: xor r14, r9
    r14 = v9450;

    // 0x180f46093: mov rax, r14
    rax = v9461;

    // 0x180f4609f: xor r8, rdi
    r8 = v9362;

    // 0x180f460a6: mov rdi, r14
    rdi = v9461;

    // 0x180f460b2: xor rdi, r14
    rdi = v9461;

    // 0x180f460b9: mov rax, qword ptr [rbp - 0x138]
    rax = v6537;

    // 0x180f460c6: mov rdx, r13
    rdx = v8855;

    // 0x180f460d2: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7497;

    // 0x180f460e8: or rcx, rax
    rcx = v9529;

    // 0x180f460f2: mov r11, rbx
    r11 = v9424;

    // 0x180f46121: mov r9, r15
    r9 = v9351;

    // 0x180f46124: xor r9, r8
    r9 = v9633;

    // 0x180f4612b: mov rax, r9
    rax = v9644;

    // 0x180f46137: mov r14, r9
    r14 = v9644;

    // 0x180f46143: xor r14, r9
    r14 = v9644;

    // 0x180f46178: mov r10, r15
    r10 = v9351;

    // 0x180f4617b: mov r14, r15
    r14 = v9351;

    // 0x180f4617e: xor r14, r9
    r14 = v9734;

    // 0x180f46185: mov rax, r14
    rax = v9747;

    // 0x180f4618e: mov r15, r14
    r15 = v9747;

    // 0x180f461c6: mov r14, r10
    r14 = v9736;

    // 0x180f461c9: xor r14, r9
    r14 = v9826;

    // 0x180f461d0: mov rax, r14
    rax = v9837;

    // 0x180f461d9: mov r10, r14
    r10 = v9837;

    // 0x180f461ee: mov r15, rax
    r15 = v9879;

    // 0x180f461f5: xor r10, r14
    r10 = v9837;

    // 0x180f46206: mov rdi, r10
    rdi = v9910;

    // 0x180f46216: mov r9, qword ptr [rbp - 0x280]
    r9 = v2962;

    // 0x180f4621d: xor r9, r8
    r9 = v9938;

    // 0x180f46224: mov rax, r9
    rax = v9949;

    // 0x180f4622d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9399;

    // 0x180f46234: sub rdi, rdx
    rdi = v9930;

    // 0x180f46237: sub rdi, r11
    rdi = v9966;

    // 0x180f4623a: mov r10, r9
    r10 = v9949;

    // 0x180f46253: xor r10, r9
    r10 = v9949;

    // 0x180f46269: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5513;

    // 0x180f46276: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2846;

    // 0x180f46286: mov r8, qword ptr [rbp - 0x98]
    r8 = v4570;

    // 0x180f46297: mov r9, rcx
    r9 = v10052;

    // 0x180f4629a: mov rcx, rdi
    rcx = v10054;

    // 0x180f4629d: or rcx, r8
    rcx = v10074;

    // 0x180f462a7: sub rbx, r11
    rbx = v9424;

    // 0x180f462aa: sub rbx, rax
    rbx = v10114;

    // 0x180f462b1: mov rcx, r10
    rcx = v10021;

    // 0x180f462b7: sub rcx, rdx
    rcx = v10136;

    // 0x180f462ba: sub rcx, r11
    rcx = v10144;

    // 0x180f462bd: sub rcx, rax
    rcx = v10152;

    // 0x180f462c0: sub rcx, rbx
    rcx = v10160;

    // 0x180f462d7: add rsi, rdx
    rsi = v10186;

    // 0x180f462da: add rsi, r11
    rsi = v10194;

    // 0x180f462dd: add rsi, rax
    rsi = v10202;

    // 0x180f462e0: add rsi, rbx
    rsi = v10210;

    // 0x180f462f0: mov r8, rax
    r8 = v10228;

    // 0x180f462f3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3558;

    // 0x180f46312: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8118;

    // 0x180f46319: mov rsi, r9
    rsi = v10264;

    // 0x180f4631c: xor rsi, rdx
    rsi = v10262;

    // 0x180f46323: mov rax, rsi
    rax = v10275;

    // 0x180f4632c: add r8, rdi
    r8 = v10236;

    // 0x180f4633c: mov rdi, rsi
    rdi = v10275;

    // 0x180f4634d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7628;

    // 0x180f46358: mov r11, rcx
    r11 = v10347;

    // 0x180f4635b: xor rdi, rsi
    rdi = v10275;

    // 0x180f4635e: mov r8, rdi
    r8 = v10356;

    // 0x180f4636b: mov rdi, r9
    rdi = v10264;

    // 0x180f4636e: xor rdi, rsi
    rdi = v10365;

    // 0x180f46375: mov rax, rdi
    rax = v10376;

    // 0x180f46389: mov rdx, rdi
    rdx = v10376;

    // 0x180f46395: xor rdx, rdi
    rdx = v10376;

    // 0x180f463a3: mov r12, qword ptr [rbp - 0x50]
    r12 = v4715;

    // 0x180f46410: sub r11, qword ptr [rbp - 0x168]
    r11 = t1;

    // 0x180f464a5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10560;

    // 0x180f464f2: mov rdx, rax
    rdx = v10918;

    // 0x180f46531: mov rax, qword ptr [rbp - 0x38]
    rax = v10801;

    // 0x180f465aa: mov r9, qword ptr [rbp - 0x50]
    r9 = v4715;

    // 0x180f465ba: mov rax, r9
    rax = v11203;

    // 0x180f46659: mov r15, qword ptr [rbp - 0x2a0]
    r15 = v10998;

    // 0x180f46663: mov rax, qword ptr [rbp - 0x298]
    rax = v10918;

    // 0x180f46715: mov rax, qword ptr [rbp - 0x190]
    rax = v3753;

    // 0x180f4671c: mov r8, qword ptr [rbp - 0x70]
    r8 = v11160;

    // 0x180f46741: mov rsi, r8
    rsi = v11737;

    // 0x180f4677c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3346;

    // 0x180f46783: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10610;

    // 0x180f4678a: lea rax, [rdi + rdx]
    rax = v11879;

    // 0x180f4678e: imul rdx, rcx
    rdx = t2;

    // 0x180f46792: sub rsi, rax
    rsi = t3;

    // 0x180f46795: mov r13, qword ptr [rbp - 0xe8]
    r13 = v9381;

    // 0x180f467a0: add rdi, rsi
    rdi = v11899;

    // 0x180f467a3: mov rcx, rdi
    rcx = v11903;

    // 0x180f467a6: add rsi, rax
    rsi = v11883;

    // 0x180f467a9: sub rdx, rdi
    rdx = v11885;

    // 0x180f467ac: mov r14, qword ptr [rbp - 0x150]
    r14 = v9574;

    // 0x180f467b3: mov rax, r14
    rax = v11929;

    // 0x180f467ba: add rcx, rax
    rcx = v11933;

    // 0x180f467bd: sub rdx, rax
    rdx = v11921;

    // 0x180f467c0: add rsi, rax
    rsi = v11913;

    // 0x180f467c3: mov rax, rcx
    rax = v11937;

    // 0x180f467ce: sub rdx, rax
    rdx = v11945;

    // 0x180f467d1: add rsi, rax
    rsi = v11953;

    // 0x180f467d4: mov rax, qword ptr [rbp - 0x240]
    rax = v10096;

    // 0x180f467db: or rax, qword ptr [rbp - 0xa0]
    rax = v10240;

    // 0x180f467ea: add rsi, rdx
    rsi = v11983;

    // 0x180f46809: mov rax, qword ptr [rbp - 0x180]
    rax = v6710;

    // 0x180f46812: mov r12, qword ptr [rbp - 0x160]
    r12 = v5676;

    // 0x180f46836: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6774;

    // 0x180f46846: sete sil
    rsi = t4;

    // 0x180f4689d: mov r9, rdx
    r9 = v12229;

    // 0x180f468a0: xor r9, r8
    r9 = v12243;

    // 0x180f468a7: mov rax, r9
    rax = v12254;

    // 0x180f468c9: mov rsi, r9
    rsi = v12254;

    // 0x180f468db: xor rsi, r9
    rsi = v12254;

    // 0x180f468e8: mov r10, rdx
    r10 = v12229;

    // 0x180f468eb: xor r10, r9
    r10 = v12328;

    // 0x180f468f2: mov rax, r10
    rax = v12339;

    // 0x180f468ff: mov r8, r10
    r8 = v12339;

    // 0x180f4693b: mov r9, rdx
    r9 = v12229;

    // 0x180f4693e: xor r9, rdi
    r9 = v12424;

    // 0x180f46945: mov rax, r9
    rax = v12435;

    // 0x180f4694e: mov r10, r9
    r10 = v12435;

    // 0x180f46983: xor rdx, rdi
    rdx = v12502;

    // 0x180f4698a: mov rax, rdx
    rax = v12511;

    // 0x180f46993: mov r9, rdx
    r9 = v12511;

    // 0x180f469bd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6704;

    // 0x180f469c4: mov rdx, qword ptr [rbp - 0x2a8]
    rdx = v7547;

    // 0x180f469ce: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8857;

    // 0x180f46a00: mov r9, r12
    r9 = v12055;

    // 0x180f46a06: mov rdi, qword ptr [rbp - 0x2e8]
    rdi = v3359;

    // 0x180f46a0d: sub rdx, rdi
    rdx = t5;

    // 0x180f46a10: mov r12, qword ptr [rbp - 0x20]
    r12 = v9210;

    // 0x180f46a26: imul r11, rdi
    r11 = t6;

    // 0x180f46a2a: add rdi, rdx
    rdi = v12659;

    // 0x180f46a31: sub rsi, rdi
    rsi = t7;

    // 0x180f46a34: mov rax, r13
    rax = v11897;

    // 0x180f46a37: or rax, r14
    rax = v11929;

    // 0x180f46a3e: mov r8, rax
    r8 = v12705;

    // 0x180f46a45: sub r9, rdi
    r9 = t7;

    // 0x180f46a48: add rdi, rsi
    rdi = v12683;

    // 0x180f46a4b: sub r9, rsi
    r9 = v12729;

    // 0x180f46a4e: add rsi, rdx
    rsi = v12671;

    // 0x180f46a51: mov rax, r11
    rax = v12679;

    // 0x180f46a54: sub rax, rsi
    rax = v12761;

    // 0x180f46a57: mov r11, qword ptr [rbp - 0x10]
    r11 = v9879;

    // 0x180f46a5f: add rdi, r9
    rdi = v12737;

    // 0x180f46a62: sub rax, r9
    rax = v12763;

    // 0x180f46a65: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11993;

    // 0x180f46a6d: add rax, rdi
    rax = v12777;

    // 0x180f46a77: mov r15, qword ptr [rbp - 0x2f0]
    r15 = v3385;

    // 0x180f46a7e: mov rdx, r15
    rdx = v12818;

    // 0x180f46a81: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3491;

    // 0x180f46a88: sub rdx, rsi
    rdx = v12820;

    // 0x180f46a8b: mov r10, qword ptr [rbp - 0x108]
    r10 = v9186;

    // 0x180f46a92: imul rdx, r10
    rdx = v12824;

    // 0x180f46a96: add rdx, rsi
    rdx = v12834;

    // 0x180f46a99: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3703;

    // 0x180f46aa0: mov rsi, rdi
    rsi = v12846;

    // 0x180f46aa3: sub rsi, rdx
    rsi = t8;

    // 0x180f46aa6: mov rax, rsi
    rax = v12850;

    // 0x180f46abb: sub rdi, rdx
    rdi = t8;

    // 0x180f46abe: sub rdi, rax
    rdi = v12870;

    // 0x180f46ac1: mov r9, r8
    r9 = v12716;

    // 0x180f46ac8: sub rsi, rax
    rsi = v12850;

    // 0x180f46acb: sub rsi, r9
    rsi = v12892;

    // 0x180f46ad2: sub rdi, r9
    rdi = v12878;

    // 0x180f46ad5: sub rdi, rsi
    rdi = v12912;

    // 0x180f46ad8: mov r14, r15
    r14 = v12818;

    // 0x180f46adb: imul r14, rbx
    r14 = t9;

    // 0x180f46adf: sub r14, rdx
    r14 = t10;

    // 0x180f46ae2: sub r14, rax
    r14 = v12934;

    // 0x180f46ae5: add rax, rdx
    rax = v12838;

    // 0x180f46ae8: sub r14, rsi
    r14 = v12942;

    // 0x180f46aeb: sub r14, r9
    r14 = v12958;

    // 0x180f46aee: add rax, r9
    rax = v12950;

    // 0x180f46af1: add rax, rsi
    rax = v12974;

    // 0x180f46af4: mov r11, qword ptr [rbp - 0x130]
    r11 = v10054;

    // 0x180f46aff: sub r14, rdi
    r14 = v12966;

    // 0x180f46b02: add rax, rdi
    rax = v12982;

    // 0x180f46b05: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10074;

    // 0x180f46b0c: or rdx, qword ptr [rbp - 0xa0]
    rdx = v10240;

    // 0x180f46b1e: add rax, r14
    rax = v13004;

    // 0x180f46b32: mov r14, qword ptr [rbp - 0x118]
    r14 = v6704;

    // 0x180f46b3d: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3398;

    // 0x180f46b44: mov rdx, r9
    rdx = v13063;

    // 0x180f46b47: imul r9, rsi
    r9 = t11;

    // 0x180f46b4b: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v3463;

    // 0x180f46b52: sub rdx, rsi
    rdx = t12;

    // 0x180f46b55: mov rdi, r10
    rdi = v12832;

    // 0x180f46b58: imul rdi, rdx
    rdi = v13073;

    // 0x180f46b5c: add rsi, rdi
    rsi = t13;

    // 0x180f46b5f: mov rax, qword ptr [rbp - 0xf8]
    rax = v8118;

    // 0x180f46b66: sub rax, rsi
    rax = t14;

    // 0x180f46b69: mov r10, r12
    r10 = v12669;

    // 0x180f46b70: sub r14, rsi
    r14 = t14;

    // 0x180f46b73: sub r9, rsi
    r9 = t15;

    // 0x180f46b76: add rsi, rax
    rsi = v13087;

    // 0x180f46b79: sub r14, rax
    r14 = v13111;

    // 0x180f46b7c: sub r9, rax
    r9 = v13119;

    // 0x180f46b7f: add rax, rdi
    rax = v13083;

    // 0x180f46b82: sub rdx, rax
    rdx = t16;

    // 0x180f46b85: mov rdi, r14
    rdi = v13135;

    // 0x180f46b8c: mov r8, r13
    r8 = v11897;

    // 0x180f46b8f: add rsi, rdi
    rsi = v13127;

    // 0x180f46b92: mov r14, rdi
    r14 = v13169;

    // 0x180f46b95: mov rdi, r9
    rdi = v13143;

    // 0x180f46b98: sub rdi, r14
    rdi = v13185;

    // 0x180f46b9b: sub rdx, r14
    rdx = v13159;

    // 0x180f46b9e: mov rax, qword ptr [rbp - 0x150]
    rax = v9574;

    // 0x180f46ba9: add rsi, rax
    rsi = v13175;

    // 0x180f46bac: sub rdx, rax
    rdx = v13195;

    // 0x180f46baf: sub rdi, rax
    rdi = v13187;

    // 0x180f46bb2: mov r12, qword ptr [rbp - 0x10]
    r12 = v9879;

    // 0x180f46bba: add rsi, rdx
    rsi = v13209;

    // 0x180f46bbd: sub rdi, rdx
    rdi = v13225;

    // 0x180f46bc4: add rdi, rsi
    rdi = v13239;

    // 0x180f46bce: mov r13, qword ptr [rbp - 0x170]
    r13 = v4709;

    // 0x180f46bd5: mov rsi, r13
    rsi = v13278;

    // 0x180f46bd8: mov r15, qword ptr [rbp - 0x300]
    r15 = v3411;

    // 0x180f46bdf: sub rsi, r15
    rsi = v13280;

    // 0x180f46be2: mov r9, rsi
    r9 = v13284;

    // 0x180f46be9: mov rbx, r10
    rbx = v13105;

    // 0x180f46bfe: sub rdi, r15
    rdi = v13304;

    // 0x180f46c01: sub rdi, r9
    rdi = v13308;

    // 0x180f46c04: mov rax, qword ptr [rbp - 0x40]
    rax = v12705;

    // 0x180f46c10: add r9, rax
    r9 = v13326;

    // 0x180f46c13: sub rsi, r9
    rsi = v13284;

    // 0x180f46c1a: sub rdi, rax
    rdi = v13316;

    // 0x180f46c1d: sub rdi, rsi
    rdi = v13352;

    // 0x180f46c24: sub rdx, r9
    rdx = v13368;

    // 0x180f46c27: add rax, r10
    rax = v13330;

    // 0x180f46c2a: sub rdx, rsi
    rdx = v13372;

    // 0x180f46c2d: add rax, rsi
    rax = v13348;

    // 0x180f46c34: sub rdx, rdi
    rdx = v13388;

    // 0x180f46c37: add rax, rdi
    rax = v13404;

    // 0x180f46c42: add rax, rdx
    rax = v13424;

    // 0x180f46c4c: mov rdx, qword ptr [rbp - 0x278]
    rdx = v3437;

    // 0x180f46c53: mov rsi, qword ptr [rbp - 0x308]
    rsi = v3424;

    // 0x180f46c5a: sub rdx, rsi
    rdx = t17;

    // 0x180f46c5d: or rcx, rbx
    rcx = v13298;

    // 0x180f46c60: or rcx, qword ptr [rbp - 0x138]
    rcx = v9529;

    // 0x180f46c67: or rcx, r12
    rcx = v13233;

    // 0x180f46c6a: or rcx, qword ptr [rbp - 0x188]
    rcx = v9556;

    // 0x180f46c71: or rcx, r8
    rcx = v13173;

    // 0x180f46c78: add rcx, rsi
    rcx = v13449;

    // 0x180f46c97: mov rax, qword ptr [rbp - 0x178]
    rax = v5678;

    // 0x180f46cc2: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v5739;

    // 0x180f46e0d: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3753;

    // 0x180f46e14: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4777;

    // 0x180f46e3a: mov r15, rsi
    r15 = v14137;

    // 0x180f46eb4: mov rax, qword ptr [rbp - 0x50]
    rax = v4715;

    // 0x180f46ed0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4819;

    // 0x180f46f36: mov r10, rdx
    r10 = v14557;

    // 0x180f46f39: xor r10, r12
    r10 = v14571;

    // 0x180f46f40: mov r8, r10
    r8 = v14582;

    // 0x180f46f61: mov rdi, r10
    rdi = v14582;

    // 0x180f46f81: mov r14, rdx
    r14 = v14557;

    // 0x180f46f84: xor r14, r10
    r14 = v14656;

    // 0x180f46f8b: mov r8, r14
    r8 = v14667;

    // 0x180f46f98: mov rsi, r14
    rsi = v14667;

    // 0x180f46fe2: mov r10, rdx
    r10 = v14557;

    // 0x180f46fe5: xor r10, rsi
    r10 = v14761;

    // 0x180f46fec: mov r8, r10
    r8 = v14772;

    // 0x180f46ff5: mov rbx, r10
    rbx = v14772;

    // 0x180f47002: xor rbx, r10
    rbx = v14772;

    // 0x180f47026: xor rdx, rsi
    rdx = v14835;

    // 0x180f4702d: mov r8, rdx
    r8 = v14844;

    // 0x180f47036: mov r10, rdx
    r10 = v14844;

    // 0x180f47043: xor r10, rdx
    r10 = v14844;

    // 0x180f471fc: mov rax, qword ptr [rbp - 0x1a8]
    rax = v14986;

    // 0x180f4720b: mov rdx, rax
    rdx = v15500;

    // 0x180f4722f: mov r11, qword ptr [rbp - 0x198]
    r11 = v2673;

    // 0x180f47236: mov rsi, qword ptr [rbp - 0x248]
    rsi = v10290;

    // 0x180f47240: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12015;

    // 0x180f4724b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v12799;

    // 0x180f47256: mov rsi, qword ptr [rbp - 0x168]
    rsi = v13036;

    // 0x180f47261: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v13259;

    // 0x180f4726f: mov rsi, qword ptr [rbp - 0x118]
    rsi = v13428;

    // 0x180f4727d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v13498;

    // 0x180f472fe: mov rax, rcx
    rax = v15805;

    // 0x180f47301: mov rdi, qword ptr [rbp - 0x278]
    rdi = v3437;

    // 0x180f47308: sub rax, rdi
    rax = t18;

    // 0x180f4730b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9210;

    // 0x180f4731d: lea rdx, [rdi + rax]
    rdx = v15825;

    // 0x180f47321: imul rdi, rcx
    rdi = t19;

    // 0x180f47328: mov r8, qword ptr [rbp - 0x178]
    r8 = v5678;

    // 0x180f47333: sub rcx, rdx
    rcx = t20;

    // 0x180f47336: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12705;

    // 0x180f4733e: add rax, rcx
    rax = v15872;

    // 0x180f47341: sub rdi, rax
    rdi = v15845;

    // 0x180f47344: sub r8, rdx
    r8 = t20;

    // 0x180f47347: sub r8, rcx
    r8 = v15892;

    // 0x180f4734a: add rcx, rdx
    rcx = v15843;

    // 0x180f4734d: mov r10, qword ptr [rbp - 0x10]
    r10 = v9879;

    // 0x180f47355: mov rax, rdi
    rax = v15884;

    // 0x180f47358: sub rax, r8
    rax = v15922;

    // 0x180f4735b: add rcx, r8
    rcx = v15908;

    // 0x180f47363: add rcx, rax
    rcx = v15932;

    // 0x180f4737b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4715;

    // 0x180f47383: mov r8, qword ptr [rbp - 0x318]
    r8 = v3450;

    // 0x180f4738a: sub rdx, r8
    rdx = t21;

    // 0x180f4738d: mov rdi, rdx
    rdi = v15975;

    // 0x180f47394: sub rcx, r8
    rcx = t21;

    // 0x180f47397: sub rcx, rdi
    rcx = v15989;

    // 0x180f473a4: imul r9, qword ptr [rbp - 0x108]
    r9 = v16005;

    // 0x180f473c1: sub r9, r14
    r9 = v16007;

    // 0x180f473dd: lea r14, [rdi + r8]
    r14 = v15973;

    // 0x180f473e1: add rdi, rbx
    rdi = v16069;

    // 0x180f473e4: sub rdx, rdi
    rdx = v15975;

    // 0x180f473eb: sub rcx, rbx
    rcx = v15997;

    // 0x180f473ee: sub rcx, rdx
    rcx = v16095;

    // 0x180f473f9: imul rax, r8
    rax = t22;

    // 0x180f473fd: sub rax, rdi
    rax = v16115;

    // 0x180f47400: sub rax, rdx
    rax = v16119;

    // 0x180f47403: sub rax, rcx
    rax = v16127;

    // 0x180f4740e: add rbx, r14
    rbx = v16073;

    // 0x180f47411: add rbx, rdx
    rbx = v16147;

    // 0x180f47414: add rbx, rcx
    rbx = v16155;

    // 0x180f47417: add rbx, rax
    rbx = v16163;

    // 0x180f47421: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v10431;

    // 0x180f4744a: mov rcx, qword ptr [rbp - 0x250]
    rcx = v2805;

    // 0x180f47451: sub rax, rcx
    rax = v16210;

    // 0x180f47472: mov r11, qword ptr [rbp - 0xe8]
    r11 = v9381;

    // 0x180f4747d: add rdx, rcx
    rdx = v16214;

    // 0x180f47480: sub rax, rdx
    rax = v16236;

    // 0x180f47490: mov rax, qword ptr [rbp - 0x240]
    rax = v10096;

    // 0x180f47497: or rax, qword ptr [rbp - 0x138]
    rax = v9529;

    // 0x180f4749e: or rax, r10
    rax = v15916;

    // 0x180f474a1: mov rsi, rax
    rsi = v16284;

    // 0x180f474ae: mov r8, qword ptr [rbp - 0x280]
    r8 = v2962;

    // 0x180f474b5: mov r15, r8
    r15 = v16295;

    // 0x180f474b8: xor r15, r14
    r15 = v16293;

    // 0x180f474bf: mov rax, r15
    rax = v16306;

    // 0x180f474cb: mov r10, qword ptr [rbp - 0x188]
    r10 = v9556;

    // 0x180f474d2: or rsi, r10
    rsi = v16323;

    // 0x180f474d9: mov r12, r15
    r12 = v16306;

    // 0x180f474ef: mov rcx, r8
    rcx = v16295;

    // 0x180f474f2: xor rcx, r13
    rcx = v16354;

    // 0x180f474f9: mov rax, rcx
    rax = v16365;

    // 0x180f474fc: mov r8, rcx
    r8 = v16365;

    // 0x180f47504: xor r12, r15
    r12 = v16306;

    // 0x180f4750b: mov r14, r8
    r14 = v16371;

    // 0x180f4753c: sub rax, rdx
    rax = v16440;

    // 0x180f4753f: sub rax, rbx
    rax = v16444;

    // 0x180f47557: add rbx, rdx
    rbx = v16249;

    // 0x180f4755a: add rbx, rcx
    rbx = v16470;

    // 0x180f4755d: mov rsi, qword ptr [rbp - 0x198]
    rsi = v2673;

    // 0x180f4756b: or r11, r10
    r11 = v16323;

    // 0x180f4757c: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6710;

    // 0x180f47587: mov r8, qword ptr [rbp - 0x328]
    r8 = v3476;

    // 0x180f4758e: sub rdx, r8
    rdx = v16514;

    // 0x180f47591: mov rdi, rdx
    rdi = v16522;

    // 0x180f47594: mov r10, qword ptr [rbp - 0x20]
    r10 = v9210;

    // 0x180f4759c: sub rcx, r8
    rcx = v16516;

    // 0x180f4759f: sub rcx, rdi
    rcx = v16538;

    // 0x180f475ae: mov r8, r11
    r8 = v16554;

    // 0x180f475b1: add rdi, r11
    rdi = v16554;

    // 0x180f475b4: sub rax, rdi
    rax = v16558;

    // 0x180f475b7: sub rdx, rdi
    rdx = v16522;

    // 0x180f475ba: add r8, rcx
    r8 = v16562;

    // 0x180f475bd: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9529;

    // 0x180f475c8: sub rdx, rcx
    rdx = v16582;

    // 0x180f475cb: sub rax, rcx
    rax = v16574;

    // 0x180f475ce: add r8, rcx
    r8 = v16600;

    // 0x180f475d6: sub rax, rdx
    rax = v16612;

    // 0x180f475d9: add r8, rdx
    r8 = v16628;

    // 0x180f475e1: add r8, rax
    r8 = v16648;

    // 0x180f475f1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2846;

    // 0x180f47612: mov r11, qword ptr [rbp - 0x288]
    r11 = v3333;

    // 0x180f47658: mov rax, qword ptr [rbp - 0x80]
    rax = v15805;

    // 0x180f476d2: mov r10, qword ptr [rbp - 0x320]
    r10 = v4557;

    // 0x180f47773: mov rsi, qword ptr [rbp - 0x198]
    rsi = v2673;

    // 0x180f477ad: mov r11, qword ptr [rbp - 0x20]
    r11 = v9210;

    // 0x180f4780d: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x180f47840: imul rax, qword ptr [rbp - 0x108]
    rax = v17420;

    // 0x180f47848: mov rdx, qword ptr [rbp - 0x78]
    rdx = v16054;

    // 0x180f4784c: sub r9, rdx
    r9 = v16036;

    // 0x180f47861: sub r9, rcx
    r9 = v17428;

    // 0x180f4787d: add rax, qword ptr [rbp - 0x50]
    rax = v17472;

    // 0x180f47881: add rax, rdx
    rax = v17480;

    // 0x180f47884: add rax, rcx
    rax = v17488;

    // 0x180f47887: add rax, r9
    rax = v17496;

    // 0x180f478a5: pop rbp
    rbp = v2057;

    // 0x1813551ee: mov rbp, rsp
    rbp = v17543;

    // 0x1813551f1: sub rsp, 0x2e0
    rsp = 0x7fff001feb50;

    // 0x1813551f8: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181355204: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x181355247: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181355290: mov rsi, rdi
    rsi = v17578;

    // 0x181355293: mov r9d, esi
    r9 = t23;

    // 0x181355296: neg r9d
    r9 = t24;

    // 0x18135529f: and r9d, r13d
    r9 = t25;

    // 0x1813552b0: imul rdi, rdx
    rdi = t26;

    // 0x1813552b4: mov eax, edi
    rax = t27;

    // 0x1813552b6: and eax, r13d
    rax = t28;

    // 0x1813552bf: mov r8d, edi
    r8 = t29;

    // 0x1813552c2: sub r8d, esi
    r8 = t30;

    // 0x1813552c5: and r8d, r13d
    r8 = t31;

    // 0x1813552c8: mov rax, rsi
    rax = v17747;

    // 0x1813552cb: mov r14, rsi
    r14 = v17747;

    // 0x1813552d5: shr rax, 0x18
    rax = t32;

    // 0x1813552d9: mov rsi, rdi
    rsi = v17775;

    // 0x1813552e3: shr rsi, 0x18
    rsi = t33;

    // 0x1813552e7: mov ecx, esi
    rcx = t34;

    // 0x1813552e9: and ecx, r13d
    rcx = t35;

    // 0x1813552f7: seta dl
    rdx = t36;

    // 0x181355314: seta cl
    rcx = t37;

    // 0x181355317: add eax, ecx
    rax = t38;

    // 0x181355319: mov r9d, esi
    r9 = t39;

    // 0x181355323: sub r9d, eax
    r9 = t40;

    // 0x181355326: add r9d, edx
    r9 = t41;

    // 0x181355329: mov r10d, r9d
    r10 = t41;

    // 0x18135532c: shl r9, 0x18
    r9 = t42;

    // 0x181355330: or r8, r9
    r8 = t43;

    // 0x181355333: neg eax
    rax = t44;

    // 0x181355335: mov r11d, eax
    r11 = t44;

    // 0x181355338: and r11d, r13d
    r11 = t45;

    // 0x18135533b: and r10d, r13d
    r10 = t46;

    // 0x18135533e: shr rdi, 0x30
    rdi = t47;

    // 0x181355349: mov r9, r14
    r9 = v17819;

    // 0x18135534c: shr r9, 0x30
    r9 = t48;

    // 0x181355356: seta r14b
    r14 = t49;

    // 0x18135535a: lea r15d, [rdx + rsi]
    r15 = t50;

    // 0x181355362: sub r15d, r12d
    r15 = t51;

    // 0x181355365: and r15d, r13d
    r15 = t52;

    // 0x181355373: sete r10b
    r10 = t53;

    // 0x181355377: and r10d, edx
    r10 = t54;

    // 0x18135537a: or r10d, r14d
    r10 = t55;

    // 0x181355382: seta dl
    rdx = t56;

    // 0x181355385: sub eax, r12d
    rax = t57;

    // 0x181355388: and eax, r13d
    rax = t58;

    // 0x18135538f: sete bl
    rbx = t59;

    // 0x181355392: and ebx, ecx
    rbx = t60;

    // 0x181355394: or ebx, edx
    rbx = t61;

    // 0x181355396: add ebx, r9d
    rbx = t62;

    // 0x181355399: add r10d, edi
    r10 = t63;

    // 0x18135539c: sub r10d, ebx
    r10 = t64;

    // 0x18135539f: shl r10, 0x30
    r10 = t65;

    // 0x1813553ad: and r8, rax
    r8 = t66;

    // 0x1813553b0: or r8, r10
    r8 = t67;

    // 0x1813553bd: mov r11, r8
    r11 = v18233;

    // 0x1813553c0: xor r11, r10
    r11 = t68;

    // 0x1813553c3: imul r11, r10
    r11 = t69;

    // 0x1813553c7: mov r13, qword ptr [rbp - 0x80]
    r13 = v17591;

    // 0x1813553d6: mov rdx, r11
    rdx = v18251;

    // 0x1813553db: shr rdx, cl
    rdx = t70;

    // 0x1813553de: mov r9, r11
    r9 = v18251;

    // 0x1813553e1: shr r9, 0x20
    r9 = t71;

    // 0x1813553e5: mov ecx, edx
    rcx = t72;

    // 0x1813553e7: shr r9, cl
    r9 = t73;

    // 0x1813553f4: mov r14, r8
    r14 = v18233;

    // 0x1813553f7: xor r14, rbx
    r14 = t74;

    // 0x1813553fa: imul r14, rbx
    r14 = t75;

    // 0x1813553fe: mov rdx, r14
    rdx = v18315;

    // 0x181355403: shr rdx, cl
    rdx = t76;

    // 0x181355406: xor r9, r11
    r9 = t77;

    // 0x181355409: mov r11, r14
    r11 = v18315;

    // 0x18135540c: shr r11, 0x20
    r11 = t78;

    // 0x181355410: mov ecx, edx
    rcx = t79;

    // 0x181355412: shr r11, cl
    r11 = t80;

    // 0x181355415: imul r9, r10
    r9 = t81;

    // 0x181355419: xor r11, r14
    r11 = t82;

    // 0x18135541c: imul r11, rbx
    r11 = t83;

    // 0x181355420: xor r11, r9
    r11 = t84;

    // 0x18135542d: xor rax, r11
    rax = t85;

    // 0x181355437: sete sil
    rsi = t86;

    // 0x18135544c: mov r11, r8
    r11 = v18233;

    // 0x18135544f: xor r11, r10
    r11 = t87;

    // 0x181355452: imul r11, r10
    r11 = t88;

    // 0x181355456: mov rdx, r11
    rdx = v18415;

    // 0x18135545b: shr rdx, cl
    rdx = t89;

    // 0x18135545e: mov rbx, r11
    rbx = v18415;

    // 0x181355461: shr rbx, 0x20
    rbx = t90;

    // 0x181355465: mov ecx, edx
    rcx = t91;

    // 0x181355467: shr rbx, cl
    rbx = t92;

    // 0x18135546a: xor rbx, r11
    rbx = t93;

    // 0x18135546d: imul rbx, r10
    rbx = t94;

    // 0x181355471: xor rbx, r9
    rbx = t95;

    // 0x18135547e: xor rax, rbx
    rax = t96;

    // 0x181355488: sete bl
    rbx = t97;

    // 0x18135549b: mov r11, r8
    r11 = v18233;

    // 0x18135549e: xor r11, r10
    r11 = t98;

    // 0x1813554a1: imul r11, r10
    r11 = t99;

    // 0x1813554a5: mov rdx, r11
    rdx = v18504;

    // 0x1813554aa: shr rdx, cl
    rdx = t100;

    // 0x1813554ad: mov r14, r11
    r14 = v18504;

    // 0x1813554b0: shr r14, 0x20
    r14 = t101;

    // 0x1813554b4: mov ecx, edx
    rcx = t102;

    // 0x1813554b6: shr r14, cl
    r14 = t103;

    // 0x1813554b9: xor r14, r11
    r14 = t104;

    // 0x1813554bc: imul r14, r10
    r14 = t105;

    // 0x1813554c0: xor r14, r9
    r14 = t106;

    // 0x1813554c3: and bl, sil
    rbx = t107;

    // 0x1813554d2: xor rax, r14
    rax = t108;

    // 0x1813554dc: sete cl
    rcx = t109;

    // 0x1813554df: mov eax, ecx
    rax = t110;

    // 0x1813554f1: mov r11, r8
    r11 = v18233;

    // 0x1813554f4: xor r11, r9
    r11 = t111;

    // 0x1813554f7: imul r11, r9
    r11 = t112;

    // 0x1813554fb: mov rdx, r11
    rdx = v18613;

    // 0x181355500: shr rdx, cl
    rdx = t113;

    // 0x181355503: mov r10, r11
    r10 = v18613;

    // 0x181355506: shr r10, 0x20
    r10 = t114;

    // 0x18135550a: mov ecx, edx
    rcx = t115;

    // 0x18135550c: shr r10, cl
    r10 = t116;

    // 0x18135550f: xor r10, r11
    r10 = t117;

    // 0x18135551c: mov r14, r8
    r14 = v18233;

    // 0x18135551f: xor r14, r11
    r14 = t118;

    // 0x181355522: imul r14, r11
    r14 = t119;

    // 0x181355526: mov rdx, r14
    rdx = v18665;

    // 0x18135552b: shr rdx, cl
    rdx = t120;

    // 0x18135552e: imul r10, r9
    r10 = t121;

    // 0x181355532: mov r9, r14
    r9 = v18665;

    // 0x181355535: shr r9, 0x20
    r9 = t122;

    // 0x181355539: mov ecx, edx
    rcx = t123;

    // 0x18135553b: shr r9, cl
    r9 = t124;

    // 0x18135553e: xor r9, r14
    r9 = t125;

    // 0x181355541: imul r9, r11
    r9 = t126;

    // 0x181355545: movzx ebx, bl
    rbx = t127;

    // 0x181355548: and ebx, eax
    rbx = t128;

    // 0x18135554a: xor r10, r9
    r10 = t129;

    // 0x181355557: xor rax, r10
    rax = t130;

    // 0x181355561: sete sil
    rsi = t131;

    // 0x181355576: mov r11, r8
    r11 = v18233;

    // 0x181355579: xor r11, r10
    r11 = t132;

    // 0x18135557c: imul r11, r10
    r11 = t133;

    // 0x181355580: mov rdx, r11
    rdx = v18770;

    // 0x18135558c: shr rdx, cl
    rdx = t134;

    // 0x18135558f: mov r14, r11
    r14 = v18770;

    // 0x181355592: shr r14, 0x20
    r14 = t135;

    // 0x181355596: mov ecx, edx
    rcx = t136;

    // 0x181355598: shr r14, cl
    r14 = t137;

    // 0x18135559b: xor r14, r11
    r14 = t138;

    // 0x18135559e: imul r14, r10
    r14 = t139;

    // 0x1813555a2: xor r14, r9
    r14 = t140;

    // 0x1813555af: xor rax, r14
    rax = t141;

    // 0x1813555b9: sete al
    rax = t142;

    // 0x1813555cc: xor r8, r10
    r8 = t143;

    // 0x1813555cf: imul r8, r10
    r8 = t144;

    // 0x1813555d3: mov rdx, r8
    rdx = v18861;

    // 0x1813555d8: shr rdx, cl
    rdx = t145;

    // 0x1813555db: mov r11, r8
    r11 = v18861;

    // 0x1813555de: shr r11, 0x20
    r11 = t146;

    // 0x1813555e2: mov ecx, edx
    rcx = t147;

    // 0x1813555e4: shr r11, cl
    r11 = t148;

    // 0x1813555e7: xor r11, r8
    r11 = t149;

    // 0x1813555ea: imul r11, r10
    r11 = t150;

    // 0x1813555ee: xor r11, r9
    r11 = t151;

    // 0x1813555f1: mov ecx, eax
    rcx = t152;

    // 0x1813555f3: and cl, sil
    rcx = t153;

    // 0x181355600: xor rax, r11
    rax = t154;

    // 0x18135560f: sete al
    rax = t155;

    // 0x181355615: movzx ecx, cl
    rcx = t156;

    // 0x181355618: and ecx, eax
    rcx = t157;

    // 0x18135561a: or ecx, ebx
    rcx = t158;

    // 0x181355627: mov rdx, qword ptr [rbp - 0x70]
    rdx = v17565;

    // 0x181355635: mov rsi, qword ptr [rbp - 0x28]
    rsi = v17668;

    // 0x181355649: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17728;

    // 0x18135564d: imul rdx, rcx
    rdx = t159;

    // 0x181355651: add rax, rdx
    rax = t160;

    // 0x181355654: mov r9, rax
    r9 = v19034;

    // 0x18135565d: mov r12, qword ptr [rbp - 0x30]
    r12 = v17370;

    // 0x181355661: mov r10, qword ptr [r12 + 0xb8]
    r10 = v15944;

    // 0x18135566e: mov esi, r10d
    rsi = t161;

    // 0x181355671: and esi, ecx
    rsi = t162;

    // 0x181355686: lea esi, [rdx + rsi*2]
    rsi = t163;

    // 0x181355689: mov edi, r10d
    rdi = t164;

    // 0x18135568c: sub edi, esi
    rdi = t165;

    // 0x18135568e: add edi, ecx
    rdi = t166;

    // 0x181355690: mov edx, edi
    rdx = t166;

    // 0x181355692: or edi, 0x7ffff
    rdi = t167;

    // 0x181355698: neg esi
    rsi = t168;

    // 0x18135569a: lea r15d, [r10 + rsi]
    r15 = t169;

    // 0x18135569e: add r15d, 0x2783bb
    r15 = t170;

    // 0x1813556a5: mov r8d, r15d
    r8 = t170;

    // 0x1813556a8: sub r15d, edi
    r15 = t171;

    // 0x1813556b7: mov ebx, r10d
    rbx = t172;

    // 0x1813556bf: and ebx, eax
    rbx = t173;

    // 0x1813556c1: and edx, eax
    rdx = t174;

    // 0x1813556c3: and r8d, eax
    r8 = t175;

    // 0x1813556c6: and r15d, eax
    r15 = t176;

    // 0x1813556ce: mov r11, rdx
    r11 = v19198;

    // 0x1813556d8: seta dil
    rdi = t177;

    // 0x1813556e1: seta sil
    rsi = t178;

    // 0x1813556e5: mov r8d, edi
    r8 = t179;

    // 0x1813556e8: sub r8d, esi
    r8 = t180;

    // 0x1813556eb: mov r9, r8
    r9 = v19272;

    // 0x1813556ee: shl r9, 0x18
    r9 = t181;

    // 0x1813556f2: or r15, r9
    r15 = t182;

    // 0x1813556f5: mov rdx, r10
    rdx = v19055;

    // 0x1813556f8: shr rdx, 0x18
    rdx = t183;

    // 0x181355700: add ecx, r10d
    rcx = t184;

    // 0x18135570a: and ecx, eax
    rcx = t185;

    // 0x181355710: seta al
    rax = t186;

    // 0x18135571a: movzx ebx, dl
    rbx = t187;

    // 0x18135571d: add ebx, eax
    rbx = t188;

    // 0x18135571f: mov rax, r10
    rax = v19055;

    // 0x181355722: shr rax, 0x17
    rax = t189;

    // 0x18135572a: mov r10d, eax
    r10 = t190;

    // 0x18135572d: and r10d, 0x1ba
    r10 = t191;

    // 0x181355734: mov r9d, ebx
    r9 = t188;

    // 0x181355737: sub r9d, r10d
    r9 = t192;

    // 0x18135573f: seta al
    rax = t193;

    // 0x181355742: sub r9d, eax
    r9 = t194;

    // 0x18135574b: lea ecx, [r9 + rdi]
    rcx = t195;

    // 0x18135574f: add ecx, 0xdd
    rcx = t196;

    // 0x18135575b: add r9d, r11d
    r9 = t197;

    // 0x181355764: seta r14b
    r14 = t198;

    // 0x181355768: sub r10d, ebx
    r10 = t199;

    // 0x18135576b: add r10d, eax
    r10 = t200;

    // 0x18135576e: sub r10d, esi
    r10 = t201;

    // 0x181355776: sete dil
    rdi = t202;

    // 0x18135577a: and edi, esi
    rdi = t203;

    // 0x18135577c: or edi, r14d
    rdi = t204;

    // 0x181355782: sbb di, 0
    rdi = t205;

    // 0x18135578f: mov rax, qword ptr [r12 + 0x38]
    rax = v15570;

    // 0x18135579e: mov r9, rax
    r9 = v19595;

    // 0x1813557a1: xor r9, r8
    r9 = t206;

    // 0x1813557a4: imul r9, r8
    r9 = t207;

    // 0x1813557a8: mov rsi, r9
    rsi = v19608;

    // 0x1813557ad: shr rsi, cl
    rsi = t208;

    // 0x1813557b0: neg edi
    rdi = t209;

    // 0x1813557b2: shl rdi, 0x30
    rdi = t210;

    // 0x1813557b6: mov rdx, r9
    rdx = v19608;

    // 0x1813557b9: shr rdx, 0x20
    rdx = t211;

    // 0x1813557bd: mov ecx, esi
    rcx = t212;

    // 0x1813557bf: shr rdx, cl
    rdx = t213;

    // 0x1813557cc: and r15, rcx
    r15 = t214;

    // 0x1813557cf: or r15, rdi
    r15 = t215;

    // 0x1813557d9: xor rdx, r9
    rdx = t216;

    // 0x1813557e6: mov r9, rax
    r9 = v19595;

    // 0x1813557e9: xor r9, rdi
    r9 = t217;

    // 0x1813557ec: imul r9, rdi
    r9 = t218;

    // 0x1813557f0: mov rsi, r9
    rsi = v19703;

    // 0x1813557f5: shr rsi, cl
    rsi = t219;

    // 0x1813557f8: imul rdx, r8
    rdx = t220;

    // 0x1813557fc: mov r8, r9
    r8 = v19703;

    // 0x1813557ff: shr r8, 0x20
    r8 = t221;

    // 0x181355803: mov ecx, esi
    rcx = t222;

    // 0x181355805: shr r8, cl
    r8 = t223;

    // 0x181355808: xor r8, r9
    r8 = t224;

    // 0x18135580b: imul r8, rdi
    r8 = t225;

    // 0x18135580f: xor r8, rdx
    r8 = t226;

    // 0x18135581c: mov r9, rax
    r9 = v19595;

    // 0x181355826: xor r9, rdi
    r9 = t227;

    // 0x181355829: imul r9, rdi
    r9 = t228;

    // 0x18135582d: mov rsi, r9
    rsi = v19781;

    // 0x181355838: shr rsi, cl
    rsi = t229;

    // 0x181355845: xor r11, r8
    r11 = t230;

    // 0x181355848: mov r8, r9
    r8 = v19781;

    // 0x18135584b: shr r8, 0x20
    r8 = t231;

    // 0x18135584f: mov ecx, esi
    rcx = t232;

    // 0x181355851: shr r8, cl
    r8 = t233;

    // 0x181355854: xor r8, r9
    r8 = t234;

    // 0x181355857: imul r8, rdi
    r8 = t235;

    // 0x181355862: xor r8, rdx
    r8 = t236;

    // 0x18135586f: xor rcx, r8
    rcx = t237;

    // 0x181355874: or rcx, r11
    rcx = t238;

    // 0x181355877: sete dil
    rdi = t239;

    // 0x181355885: mov r9, rax
    r9 = v19595;

    // 0x181355888: xor r9, r8
    r9 = t240;

    // 0x18135588b: imul r9, r8
    r9 = t241;

    // 0x18135588f: mov rsi, r9
    rsi = v19893;

    // 0x181355894: shr rsi, cl
    rsi = t242;

    // 0x181355897: mov r11, r9
    r11 = v19893;

    // 0x18135589a: shr r11, 0x20
    r11 = t243;

    // 0x18135589e: mov ecx, esi
    rcx = t244;

    // 0x1813558a0: shr r11, cl
    r11 = t245;

    // 0x1813558a3: xor r11, r9
    r11 = t246;

    // 0x1813558a6: imul r11, r8
    r11 = t247;

    // 0x1813558aa: xor r11, rdx
    r11 = t248;

    // 0x1813558bf: sete al
    rax = t249;

    // 0x1813558c2: and eax, edi
    rax = t250;

    // 0x1813558df: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1813558f1: mov r11, rcx
    r11 = v19999;

    // 0x1813558f4: mov rdx, rcx
    rdx = v19999;

    // 0x1813558f7: xor r11, r9
    r11 = t251;

    // 0x1813558fa: imul r11, r9
    r11 = t252;

    // 0x181355909: mov rsi, r11
    rsi = v20014;

    // 0x18135590f: shr rsi, cl
    rsi = t253;

    // 0x181355912: mov r8, r11
    r8 = v20014;

    // 0x181355915: shr r8, 0x20
    r8 = t254;

    // 0x181355919: mov ecx, esi
    rcx = t255;

    // 0x18135591b: shr r8, cl
    r8 = t256;

    // 0x181355928: mov r14, rdx
    r14 = v20005;

    // 0x18135592b: xor r14, rbx
    r14 = t257;

    // 0x18135592e: imul r14, rbx
    r14 = t258;

    // 0x181355932: mov rsi, r14
    rsi = v20076;

    // 0x181355938: shr rsi, cl
    rsi = t259;

    // 0x18135593b: mov rax, r14
    rax = v20076;

    // 0x18135593e: shr rax, 0x20
    rax = t260;

    // 0x181355942: mov ecx, esi
    rcx = t261;

    // 0x181355944: shr rax, cl
    rax = t262;

    // 0x181355947: xor r8, r11
    r8 = t263;

    // 0x18135594a: imul r8, r9
    r8 = t264;

    // 0x18135594e: xor rax, r14
    rax = t265;

    // 0x18135595b: mov r11, rdx
    r11 = v20005;

    // 0x181355965: xor r11, r9
    r11 = t266;

    // 0x181355968: imul r11, r9
    r11 = t267;

    // 0x18135596c: mov rsi, r11
    rsi = v20150;

    // 0x181355972: shr rsi, cl
    rsi = t268;

    // 0x181355975: imul rax, rbx
    rax = t269;

    // 0x181355979: xor r8, rax
    r8 = t270;

    // 0x18135597c: mov rbx, r11
    rbx = v20150;

    // 0x18135597f: shr rbx, 0x20
    rbx = t271;

    // 0x181355983: mov ecx, esi
    rcx = t272;

    // 0x181355985: shr rbx, cl
    rbx = t273;

    // 0x181355992: xor rcx, r8
    rcx = t274;

    // 0x181355995: xor rbx, r11
    rbx = t275;

    // 0x181355998: imul rbx, r9
    rbx = t276;

    // 0x18135599c: xor rbx, rax
    rbx = t277;

    // 0x18135599f: mov r14, rax
    r14 = v20165;

    // 0x1813559b3: xor rsi, rbx
    rsi = t278;

    // 0x1813559bf: or rsi, rcx
    rsi = t279;

    // 0x1813559c2: sete al
    rax = t280;

    // 0x1813559cf: mov r9, rdx
    r9 = v20005;

    // 0x1813559d2: xor r9, r8
    r9 = t281;

    // 0x1813559d5: imul r9, r8
    r9 = t282;

    // 0x1813559d9: mov rsi, r9
    rsi = v20284;

    // 0x1813559df: shr rsi, cl
    rsi = t283;

    // 0x1813559e2: mov r11, r9
    r11 = v20284;

    // 0x1813559e5: shr r11, 0x20
    r11 = t284;

    // 0x1813559e9: mov ecx, esi
    rcx = t285;

    // 0x1813559eb: shr r11, cl
    r11 = t286;

    // 0x1813559ee: xor r11, r9
    r11 = t287;

    // 0x1813559f1: imul r11, r8
    r11 = t288;

    // 0x1813559f5: and al, dil
    rax = t289;

    // 0x181355a01: xor r11, r14
    r11 = t290;

    // 0x181355a13: sete al
    rax = t291;

    // 0x181355a24: mov rax, qword ptr [rbp - 0x1c0]
    rax = v17747;

    // 0x181355a2b: mov rcx, rax
    rcx = v20386;

    // 0x181355a2e: and rcx, rdx
    rcx = t292;

    // 0x181355a31: mov r11, rcx
    r11 = v20390;

    // 0x181355a3b: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x181355a4a: mov rcx, r8
    rcx = v20410;

    // 0x181355a4d: neg rcx
    rcx = t293;

    // 0x181355a50: and rcx, rdx
    rcx = t294;

    // 0x181355a53: mov rsi, rax
    rsi = v20386;

    // 0x181355a56: sub rsi, r8
    rsi = t295;

    // 0x181355a59: shr rax, 0x22
    rax = t296;

    // 0x181355a64: shr r8, 0x22
    r8 = t297;

    // 0x181355a68: and rsi, rdx
    rsi = t298;

    // 0x181355a6e: adc eax, 0
    rax = t299;

    // 0x181355a75: adc eax, -1
    rax = t300;

    // 0x181355a78: sub eax, r8d
    rax = t301;

    // 0x181355a7b: shl rax, 0x22
    rax = t302;

    // 0x181355a7f: or rax, rsi
    rax = t303;

    // 0x181355a8c: mov r11, rax
    r11 = v20532;

    // 0x181355a8f: xor r11, r8
    r11 = t304;

    // 0x181355a92: imul r11, r8
    r11 = t305;

    // 0x181355a96: mov rsi, r11
    rsi = v20550;

    // 0x181355a9c: shr rsi, cl
    rsi = t306;

    // 0x181355a9f: mov rdx, r11
    rdx = v20550;

    // 0x181355aa2: shr rdx, 0x20
    rdx = t307;

    // 0x181355aa6: mov ecx, esi
    rcx = t308;

    // 0x181355aa8: shr rdx, cl
    rdx = t309;

    // 0x181355ab5: mov r15, rax
    r15 = v20532;

    // 0x181355ab8: xor r15, r14
    r15 = t310;

    // 0x181355abb: imul r15, r14
    r15 = t311;

    // 0x181355abf: mov rsi, r15
    rsi = v20595;

    // 0x181355ac5: shr rsi, cl
    rsi = t312;

    // 0x181355ac8: xor rdx, r11
    rdx = t313;

    // 0x181355acb: imul rdx, r8
    rdx = t314;

    // 0x181355acf: mov r8, r15
    r8 = v20595;

    // 0x181355ad2: shr r8, 0x20
    r8 = t315;

    // 0x181355ad6: mov ecx, esi
    rcx = t316;

    // 0x181355ad8: shr r8, cl
    r8 = t317;

    // 0x181355adb: xor r8, r15
    r8 = t318;

    // 0x181355ade: imul r8, r14
    r8 = t319;

    // 0x181355ae2: xor r8, rdx
    r8 = t320;

    // 0x181355ae5: mov r9, rdx
    r9 = v20617;

    // 0x181355af7: sete dl
    rdx = t321;

    // 0x181355afa: mov r15, rdx
    r15 = v20677;

    // 0x181355b15: mov r11, rax
    r11 = v20532;

    // 0x181355b18: xor r11, r8
    r11 = t322;

    // 0x181355b1b: imul r11, r8
    r11 = t323;

    // 0x181355b1f: mov rsi, r11
    rsi = v20714;

    // 0x181355b2c: shr rsi, cl
    rsi = t324;

    // 0x181355b2f: mov r14, r11
    r14 = v20714;

    // 0x181355b32: shr r14, 0x20
    r14 = t325;

    // 0x181355b36: mov ecx, esi
    rcx = t326;

    // 0x181355b38: shr r14, cl
    r14 = t327;

    // 0x181355b3b: xor r14, r11
    r14 = t328;

    // 0x181355b3e: imul r14, r8
    r14 = t329;

    // 0x181355b42: xor r14, r9
    r14 = t330;

    // 0x181355b45: mov r10, r9
    r10 = v20658;

    // 0x181355b5c: sete r9b
    r9 = t331;

    // 0x181355b71: mov r11, rax
    r11 = v20532;

    // 0x181355b74: xor r11, r8
    r11 = t332;

    // 0x181355b77: imul r11, r8
    r11 = t333;

    // 0x181355b7b: mov rsi, r11
    rsi = v20812;

    // 0x181355b80: shr rsi, cl
    rsi = t334;

    // 0x181355b83: mov r14, r11
    r14 = v20812;

    // 0x181355b86: shr r14, 0x20
    r14 = t335;

    // 0x181355b8a: mov ecx, esi
    rcx = t336;

    // 0x181355b8c: shr r14, cl
    r14 = t337;

    // 0x181355b8f: xor r14, r11
    r14 = t338;

    // 0x181355b92: imul r14, r8
    r14 = t339;

    // 0x181355b96: mov r11d, r15d
    r11 = t340;

    // 0x181355b99: and r11b, r9b
    r11 = t341;

    // 0x181355b9c: and r11b, dil
    r11 = t342;

    // 0x181355b9f: xor r14, r10
    r14 = t343;

    // 0x181355bb1: sete al
    rax = t344;

    // 0x181355bb4: mov ebx, eax
    rbx = t345;

    // 0x181355bbc: mov rcx, qword ptr [r12 + 0x170]
    rcx = v16482;

    // 0x181355be3: mov r15, rdx
    r15 = v20925;

    // 0x181355be6: xor r15, r8
    r15 = v20929;

    // 0x181355bed: mov rsi, r15
    rsi = v20940;

    // 0x181355bf0: mov r9b, byte ptr [rbp - 0x90]
    r9 = t346;

    // 0x181355bf7: mov ecx, r9d
    rcx = t347;

    // 0x181355bfd: mov r14, r15
    r14 = v20940;

    // 0x181355c09: xor r14, r15
    r14 = v20940;

    // 0x181355c16: mov r12, rdx
    r12 = v20925;

    // 0x181355c19: xor r12, r15
    r12 = v20983;

    // 0x181355c20: mov rsi, r12
    rsi = v20994;

    // 0x181355c23: mov ecx, r9d
    rcx = t348;

    // 0x181355c2d: mov rax, r12
    rax = v20994;

    // 0x181355c40: mov rsi, rax
    rsi = v21039;

    // 0x181355c43: movzx eax, r11b
    rax = t349;

    // 0x181355c47: and eax, ebx
    rax = t350;

    // 0x181355c49: mov r10, rax
    r10 = v21050;

    // 0x181355c53: mov r8, r13
    r8 = v18255;

    // 0x181355c59: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17640;

    // 0x181355c60: mov rax, qword ptr [rbp - 0x40]
    rax = v18967;

    // 0x181355c64: mov r13d, eax
    r13 = t158;

    // 0x181355c71: mov rax, rsi
    rax = v21043;

    // 0x181355c9a: mov r15, rdx
    r15 = v20925;

    // 0x181355c9d: xor r15, r14
    r15 = v21130;

    // 0x181355ca4: mov rsi, r15
    rsi = v21152;

    // 0x181355ca7: mov ecx, r9d
    rcx = t351;

    // 0x181355caa: mov ebx, r9d
    rbx = t352;

    // 0x181355cb0: mov r12, r15
    r12 = v21152;

    // 0x181355cbc: xor r12, r15
    r12 = v21152;

    // 0x181355cc3: mov r9, rax
    r9 = v21112;

    // 0x181355cf3: xor rdx, r14
    rdx = v21250;

    // 0x181355cfa: mov rsi, rdx
    rsi = v21259;

    // 0x181355cfd: mov ecx, ebx
    rcx = t352;

    // 0x181355d02: mov r12, rdx
    r12 = v21259;

    // 0x181355d18: mov r14, qword ptr [rbp - 0x18]
    r14 = v17640;

    // 0x181355d3c: movzx esi, byte ptr [rbp - 0x20]
    rsi = t353;

    // 0x181355d40: mov rbx, qword ptr [rbp - 0x10]
    rbx = v20371;

    // 0x181355d44: and ebx, esi
    rbx = t354;

    // 0x181355d54: mov rsi, r10
    rsi = v21057;

    // 0x181355d57: or rsi, rbx
    rsi = t355;

    // 0x181355d69: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20246;

    // 0x181355d6d: or rdx, rcx
    rdx = v21432;

    // 0x181355d70: or rdx, qword ptr [rbp - 0x88]
    rdx = t356;

    // 0x181355d77: or rdx, rax
    rdx = v21441;

    // 0x181355d7a: or rdx, rsi
    rdx = t357;

    // 0x181355d7d: or rdx, r13
    rdx = v21455;

    // 0x181355d8a: imul rcx, rdx
    rcx = t358;

    // 0x181355d8e: mov rsi, rdx
    rsi = v21462;

    // 0x181355da2: add rax, rcx
    rax = t359;

    // 0x181355daf: imul rcx, rdx
    rcx = t360;

    // 0x181355dbd: add rdx, rcx
    rdx = t361;

    // 0x181355dca: imul rcx, rsi
    rcx = t362;

    // 0x181355dd8: add rsi, rcx
    rsi = t363;

    // 0x181355ddb: mov r10, rsi
    r10 = v21522;

    // 0x181355deb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v17699;

    // 0x181355e16: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17370;

    // 0x181355e1a: imul rax, qword ptr [rdi + 0x78]
    rax = t364;

    // 0x181355e35: imul r10, qword ptr [rdi + 0xc8]
    r10 = t365;

    // 0x181355e4e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v17565;

    // 0x181355e64: imul rsi, qword ptr [rbp - 0x40]
    rsi = t366;

    // 0x181355e69: add r11, rsi
    r11 = t367;

    // 0x181355e7c: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v19055;

    // 0x181355e83: mov ecx, edx
    rcx = t368;

    // 0x181355e85: and ecx, esi
    rcx = t369;

    // 0x181355e87: mov rax, qword ptr [rbp - 0x1d0]
    rax = v19085;

    // 0x181355e8e: lea ecx, [rax + rcx*2]
    rcx = t370;

    // 0x181355e91: lea ebx, [rdx + rsi]
    rbx = t371;

    // 0x181355e99: and ebx, eax
    rbx = t372;

    // 0x181355e9b: neg ecx
    rcx = t373;

    // 0x181355e9d: lea edi, [rdx + rcx]
    rdi = t374;

    // 0x181355ea0: add edi, 0x5cecdb
    rdi = t375;

    // 0x181355ea6: mov r10, rdx
    r10 = v21682;

    // 0x181355ea9: and edi, eax
    rdi = t376;

    // 0x181355eab: mov rdx, qword ptr [rbp - 0x50]
    rdx = v19298;

    // 0x181355eaf: mov ecx, edx
    rcx = t377;

    // 0x181355eb1: and ecx, eax
    rcx = t378;

    // 0x181355ebf: mov rax, qword ptr [rbp - 0x68]
    rax = v19387;

    // 0x181355ec3: mov ecx, eax
    rcx = t379;

    // 0x181355ec5: and ecx, 0x2971e0
    rcx = t380;

    // 0x181355ed0: setb r11b
    r11 = t381;

    // 0x181355ed8: seta sil
    rsi = t382;

    // 0x181355ee2: lea ebx, [rdx + r15]
    rbx = t383;

    // 0x181355ee6: add ebx, r11d
    rbx = t384;

    // 0x181355ee9: mov r14d, ebx
    r14 = t384;

    // 0x181355eec: sub r14d, ecx
    r14 = t385;

    // 0x181355eef: sub r14d, esi
    r14 = t386;

    // 0x181355ef2: mov r12d, r14d
    r12 = t386;

    // 0x181355ef5: shl r14, 0x18
    r14 = t387;

    // 0x181355ef9: or rdi, r14
    rdi = t388;

    // 0x181355efc: and r12d, r9d
    r12 = t389;

    // 0x181355eff: mov r8, r10
    r8 = v21734;

    // 0x181355f02: shr r8, 0x30
    r8 = t390;

    // 0x181355f0d: mov rax, r10
    rax = v21734;

    // 0x181355f10: shr rax, 0x2f
    rax = t391;

    // 0x181355f1b: mov r14d, eax
    r14 = t392;

    // 0x181355f1e: and r14d, 0x1f72e
    r14 = t393;

    // 0x181355f25: and ebx, r9d
    rbx = t394;

    // 0x181355f2e: setb r13b
    r13 = t395;

    // 0x181355f32: mov eax, edx
    rax = t396;

    // 0x181355f34: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17896;

    // 0x181355f38: sub eax, edx
    rax = t397;

    // 0x181355f41: add eax, r11d
    rax = t398;

    // 0x181355f44: and eax, r9d
    rax = t399;

    // 0x181355f53: sete r15b
    r15 = t400;

    // 0x181355f57: and r15d, r11d
    r15 = t401;

    // 0x181355f5a: or r15d, r13d
    r15 = t402;

    // 0x181355f62: seta al
    rax = t403;

    // 0x181355f65: or ecx, esi
    rcx = t404;

    // 0x181355f67: add ecx, edx
    rcx = t405;

    // 0x181355f69: and ecx, r9d
    rcx = t406;

    // 0x181355f75: sete bl
    rbx = t407;

    // 0x181355f78: and ebx, esi
    rbx = t408;

    // 0x181355f7a: or ebx, eax
    rbx = t409;

    // 0x181355f7c: or ebx, r14d
    rbx = t410;

    // 0x181355f7f: add r15d, r8d
    r15 = t411;

    // 0x181355f82: sub r15d, ebx
    r15 = t412;

    // 0x181355f85: add r15d, 0x7b97
    r15 = t413;

    // 0x181355f8c: shl r15, 0x30
    r15 = t414;

    // 0x181355f9a: and rdi, rax
    rdi = t415;

    // 0x181355f9d: or rdi, r15
    rdi = t416;

    // 0x181355fb1: mov r13, qword ptr [rbp - 0x80]
    r13 = v17591;

    // 0x181355fb8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17370;

    // 0x181355fbc: mov r10, qword ptr [rcx + 0x50]
    r10 = v2234;

    // 0x181355fd1: mov rcx, r14
    rcx = v22198;

    // 0x181355fe4: mov rcx, r10
    rcx = v22183;

    // 0x181356001: mov rdi, qword ptr [rbp - 0x40]
    rdi = v18967;

    // 0x181356005: imul rsi, rdi
    rsi = t417;

    // 0x181356009: add r8, rsi
    r8 = t418;

    // 0x18135600c: mov r15, r8
    r15 = v22262;

    // 0x18135601c: mov rsi, r14
    rsi = v22198;

    // 0x18135603f: imul r11, rdi
    r11 = t419;

    // 0x181356043: add rsi, r11
    rsi = t420;

    // 0x181356046: mov r12, rsi
    r12 = v22323;

    // 0x181356056: mov rsi, r14
    rsi = v22198;

    // 0x181356079: imul r11, rdi
    r11 = t421;

    // 0x18135607d: add rsi, r11
    rsi = t422;

    // 0x181356080: mov r8, rsi
    r8 = v22384;

    // 0x1813560a0: imul r11, rdi
    r11 = t423;

    // 0x1813560b1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v19595;

    // 0x1813560b8: xor rdx, rax
    rdx = t424;

    // 0x1813560bb: imul rdx, rax
    rdx = t425;

    // 0x1813560bf: mov rsi, rdx
    rsi = v22444;

    // 0x1813560c8: shr rsi, cl
    rsi = t426;

    // 0x1813560d8: mov r10, rdx
    r10 = v22444;

    // 0x1813560db: shr r10, 0x20
    r10 = t427;

    // 0x1813560df: mov ecx, esi
    rcx = t428;

    // 0x1813560e1: shr r10, cl
    r10 = t429;

    // 0x1813560e4: add rdi, r11
    rdi = t430;

    // 0x1813560e7: xor r10, rdx
    r10 = t431;

    // 0x1813560ea: imul r10, rax
    r10 = t432;

    // 0x1813560ee: xor r10, qword ptr [rbp - 0x140]
    r10 = t433;

    // 0x1813560fc: mov rax, qword ptr [rbp - 0x18]
    rax = v17640;

    // 0x181356100: imul r15, rax
    r15 = 0x0;

    // 0x181356136: add rsi, r10
    rsi = t434;

    // 0x181356139: imul rsi, qword ptr [rbp - 0x88]
    rsi = t435;

    // 0x181356153: mov r14, rcx
    r14 = v22618;

    // 0x181356167: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v20005;

    // 0x18135616e: xor r11, rax
    r11 = t436;

    // 0x181356171: imul r11, rax
    r11 = t437;

    // 0x181356175: mov rdx, r11
    rdx = v22644;

    // 0x181356178: mov bl, byte ptr [rbp - 1]
    rbx = 0xecb746b23eadc13c;

    // 0x18135617d: shr rdx, cl
    rdx = t438;

    // 0x181356180: mov r10, r11
    r10 = v22644;

    // 0x181356183: shr r10, 0x20
    r10 = t439;

    // 0x181356187: mov ecx, edx
    rcx = t440;

    // 0x181356189: shr r10, cl
    r10 = t441;

    // 0x18135618c: xor r10, r11
    r10 = t442;

    // 0x18135618f: imul r10, rax
    r10 = t443;

    // 0x181356193: xor r10, qword ptr [rbp - 0x108]
    r10 = t444;

    // 0x1813561a4: sub rdi, rsi
    rdi = t445;

    // 0x1813561a7: imul rdi, qword ptr [rbp - 0x28]
    rdi = v22700;

    // 0x1813561ac: add rdi, rsi
    rdi = t446;

    // 0x1813561af: sub r10, rdi
    r10 = t447;

    // 0x1813561bc: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v20532;

    // 0x1813561c3: xor rsi, rax
    rsi = t448;

    // 0x1813561c6: imul rsi, rax
    rsi = t449;

    // 0x1813561ca: mov rdx, rsi
    rdx = v22739;

    // 0x1813561cf: shr rdx, cl
    rdx = t450;

    // 0x1813561dc: add r11, r10
    r11 = t451;

    // 0x1813561df: mov r10, rsi
    r10 = v22739;

    // 0x1813561e2: shr r10, 0x20
    r10 = t452;

    // 0x1813561e6: mov ecx, edx
    rcx = t453;

    // 0x1813561e8: shr r10, cl
    r10 = t454;

    // 0x1813561eb: xor r10, rsi
    r10 = t455;

    // 0x1813561ee: imul r10, rax
    r10 = t456;

    // 0x1813561f2: xor r10, qword ptr [rbp - 0xc8]
    r10 = t457;

    // 0x181356200: imul r11, qword ptr [rbp - 0x10]
    r11 = t458;

    // 0x181356205: add r11, rdi
    r11 = t459;

    // 0x181356208: mov rax, r10
    rax = v22794;

    // 0x18135620b: sub rax, r11
    rax = t460;

    // 0x181356218: add rsi, rax
    rsi = t461;

    // 0x18135621b: imul rsi, qword ptr [rbp - 0x190]
    rsi = t462;

    // 0x181356223: add rsi, r11
    rsi = t463;

    // 0x181356226: movabs r9, 0x4dc632a6da3acb23
    r9 = 0x4dc632a6da3acb23;

    // 0x181356230: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v20925;

    // 0x181356237: xor r10, r9
    r10 = v22856;

    // 0x18135623a: imul r10, r9
    r10 = 0xfdc54cdc490c86c9;

    // 0x18135623e: mov rdx, r10
    rdx = v22867;

    // 0x181356241: mov cl, byte ptr [rbp - 0x90]
    rcx = t464;

    // 0x181356254: sub rax, rsi
    rax = t465;

    // 0x181356266: sub rdi, rsi
    rdi = t466;

    // 0x181356269: sub rdi, rax
    rdi = v22898;

    // 0x18135626c: mov r11, r10
    r11 = v22867;

    // 0x181356278: xor r11, r10
    r11 = v22867;

    // 0x181356286: imul rdi, qword ptr [rbp - 0x48]
    rdi = 0x0;

    // 0x18135628b: sub r11, rsi
    r11 = t467;

    // 0x18135628e: sub r11, rax
    r11 = v22954;

    // 0x181356291: sub r11, rdi
    r11 = v22962;

    // 0x18135629e: add rcx, r11
    rcx = t468;

    // 0x1813562a1: mov r8, qword ptr [rbp - 0x30]
    r8 = v17370;

    // 0x1813562a5: mov rdx, qword ptr [r8]
    rdx = v15544;

    // 0x1813562af: add rsi, rdx
    rsi = t469;

    // 0x1813562b2: add rsi, rax
    rsi = v23003;

    // 0x1813562b5: add rsi, rdi
    rsi = v23011;

    // 0x1813562c2: add rax, rsi
    rax = t470;

    // 0x1813562c5: mov r12, qword ptr [rbp - 0x78]
    r12 = v21381;

    // 0x1813562cd: add rax, rcx
    rax = v23029;

    // 0x1813562d7: mov r8, qword ptr [r8 + 8]
    r8 = v15557;

    // 0x1813562e9: imul rcx, r8
    rcx = t471;

    // 0x1813562ed: mov rax, qword ptr [rbp - 0x60]
    rax = v19070;

    // 0x1813562f1: and eax, 1
    rax = 0x0;

    // 0x1813562fb: mov rsi, r14
    rsi = v22620;

    // 0x1813562fe: or rsi, rax
    rsi = v23074;

    // 0x181356301: or rsi, qword ptr [rbp - 0x198]
    rsi = v21401;

    // 0x18135630c: imul rsi, r8
    rsi = t472;

    // 0x1803c50df: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1803c50e4;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t480;
    *(uint8_t*)0x7fff001fee7e = t481;
    *(uint8_t*)0x7fff001fee7d = t482;
    *(uint8_t*)0x7fff001fee7c = t483;
    *(uint8_t*)0x7fff001fee7b = t484;
    *(uint8_t*)0x7fff001fee7a = t485;
    *(uint8_t*)0x7fff001fee79 = t486;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t487;
    *(uint8_t*)0x7fff001fee26 = t488;
    *(uint8_t*)0x7fff001fee25 = t489;
    *(uint8_t*)0x7fff001fee24 = t490;
    *(uint8_t*)0x7fff001fee23 = t491;
    *(uint8_t*)0x7fff001fee22 = t492;
    *(uint8_t*)0x7fff001fee21 = t493;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t494;
    *(uint8_t*)0x7fff001feebe = t495;
    *(uint8_t*)0x7fff001feebd = t496;
    *(uint8_t*)0x7fff001feebc = t497;
    *(uint8_t*)0x7fff001feebb = t498;
    *(uint8_t*)0x7fff001feeba = t499;
    *(uint8_t*)0x7fff001feeb9 = t500;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t501;
    *(uint8_t*)0x7fff001feec6 = t502;
    *(uint8_t*)0x7fff001feec5 = t503;
    *(uint8_t*)0x7fff001feec4 = t504;
    *(uint8_t*)0x7fff001feec3 = t505;
    *(uint8_t*)0x7fff001feec2 = t506;
    *(uint8_t*)0x7fff001feec1 = t507;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t508;
    *(uint8_t*)0x7fff001feee6 = t509;
    *(uint8_t*)0x7fff001feee5 = t510;
    *(uint8_t*)0x7fff001feee4 = t511;
    *(uint8_t*)0x7fff001feee3 = t512;
    *(uint8_t*)0x7fff001feee2 = t513;
    *(uint8_t*)0x7fff001feee1 = t514;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t515;
    *(uint8_t*)0x7fff001feefe = t516;
    *(uint8_t*)0x7fff001feefd = t517;
    *(uint8_t*)0x7fff001feefc = t518;
    *(uint8_t*)0x7fff001feefb = t519;
    *(uint8_t*)0x7fff001feefa = t520;
    *(uint8_t*)0x7fff001feef9 = t521;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t522;
    *(uint8_t*)0x7fff001fef0e = t523;
    *(uint8_t*)0x7fff001fef0d = t524;
    *(uint8_t*)0x7fff001fef0c = t525;
    *(uint8_t*)0x7fff001fef0b = t526;
    *(uint8_t*)0x7fff001fef0a = t527;
    *(uint8_t*)0x7fff001fef09 = t528;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t529;
    *(uint8_t*)0x7fff001fef36 = t530;
    *(uint8_t*)0x7fff001fef35 = t531;
    *(uint8_t*)0x7fff001fef34 = t532;
    *(uint8_t*)0x7fff001fef33 = t533;
    *(uint8_t*)0x7fff001fef32 = t534;
    *(uint8_t*)0x7fff001fef31 = t535;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t543;
    *(uint8_t*)0x7fff001fef7e = t544;
    *(uint8_t*)0x7fff001fef7d = t545;
    *(uint8_t*)0x7fff001fef7c = t546;
    *(uint8_t*)0x7fff001fef7b = t547;
    *(uint8_t*)0x7fff001fef7a = t548;
    *(uint8_t*)0x7fff001fef79 = t549;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t550;
    *(uint8_t*)0x7fff001fefbe = t551;
    *(uint8_t*)0x7fff001fefbd = t552;
    *(uint8_t*)0x7fff001fefbc = t553;
    *(uint8_t*)0x7fff001fefbb = t554;
    *(uint8_t*)0x7fff001fefba = t555;
    *(uint8_t*)0x7fff001fefb9 = t556;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c50ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d13a0f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d13a20: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f44ba8: push rbp
    *(uint8_t*)0x7fff001fee37 = t550;
    *(uint8_t*)0x7fff001fee36 = t551;
    *(uint8_t*)0x7fff001fee35 = t552;
    *(uint8_t*)0x7fff001fee34 = t553;
    *(uint8_t*)0x7fff001fee33 = t554;
    *(uint8_t*)0x7fff001fee32 = t555;
    *(uint8_t*)0x7fff001fee31 = t556;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f44bbb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x180f44bc7: mov qword ptr [rbp - 0x250], rdi
    *(uint64_t*)0x7fff001febe0 = v2805;

    // 0x180f44bf0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf7c99319f4ff643a;

    // 0x180f44bf7: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x180f44c2c: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x180f44c40: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2929;

    // 0x180f44cd6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5b93670ef4f6c95d;

    // 0x180f44cde: mov dword ptr [rbp - 0x238], ecx
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x180f44cee: mov qword ptr [rbp - 0x280], r13
    *(uint64_t*)0x7fff001febb0 = v2962;

    // 0x180f44d25: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3104;

    // 0x180f44d35: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb51f9e432072a991;

    // 0x180f44d86: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x696f04591f98c925;

    // 0x180f44d8d: mov qword ptr [rbp - 0x288], rax
    *(uint64_t*)0x7fff001feba8 = v3333;

    // 0x180f44d99: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t557;
    *(uint8_t*)0x7fff001fecce = t558;
    *(uint8_t*)0x7fff001feccd = t559;
    *(uint8_t*)0x7fff001feccc = t560;
    *(uint8_t*)0x7fff001feccb = t561;
    *(uint8_t*)0x7fff001fecca = t562;
    *(uint8_t*)0x7fff001fecc9 = t563;
    *(uint64_t*)0x7fff001fecc8 = v3346;

    // 0x180f44da5: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = t564;
    *(uint8_t*)0x7fff001feb4e = t565;
    *(uint8_t*)0x7fff001feb4d = t566;
    *(uint8_t*)0x7fff001feb4c = t567;
    *(uint8_t*)0x7fff001feb4b = t568;
    *(uint8_t*)0x7fff001feb4a = t569;
    *(uint8_t*)0x7fff001feb49 = t570;
    *(uint64_t*)0x7fff001feb48 = v3359;

    // 0x180f44db1: mov qword ptr [rbp - 0x290], rax
    *(uint64_t*)0x7fff001feba0 = v3372;

    // 0x180f44dbd: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = t571;
    *(uint8_t*)0x7fff001feb46 = t572;
    *(uint8_t*)0x7fff001feb45 = t573;
    *(uint8_t*)0x7fff001feb44 = t574;
    *(uint8_t*)0x7fff001feb43 = t575;
    *(uint8_t*)0x7fff001feb42 = t576;
    *(uint8_t*)0x7fff001feb41 = t577;
    *(uint64_t*)0x7fff001feb40 = v3385;

    // 0x180f44dcc: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t578;
    *(uint8_t*)0x7fff001fec86 = t579;
    *(uint8_t*)0x7fff001fec85 = t580;
    *(uint8_t*)0x7fff001fec84 = t581;
    *(uint8_t*)0x7fff001fec83 = t582;
    *(uint8_t*)0x7fff001fec82 = t583;
    *(uint8_t*)0x7fff001fec81 = t584;
    *(uint64_t*)0x7fff001fec80 = v3398;

    // 0x180f44ddb: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v3411;

    // 0x180f44dea: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t585;
    *(uint8_t*)0x7fff001feb2e = t586;
    *(uint8_t*)0x7fff001feb2d = t587;
    *(uint8_t*)0x7fff001feb2c = t588;
    *(uint8_t*)0x7fff001feb2b = t589;
    *(uint8_t*)0x7fff001feb2a = t590;
    *(uint8_t*)0x7fff001feb29 = t591;
    *(uint64_t*)0x7fff001feb28 = v3424;

    // 0x180f44df9: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t592;
    *(uint8_t*)0x7fff001febbe = t593;
    *(uint8_t*)0x7fff001febbd = t594;
    *(uint8_t*)0x7fff001febbc = t595;
    *(uint8_t*)0x7fff001febbb = t596;
    *(uint8_t*)0x7fff001febba = t597;
    *(uint8_t*)0x7fff001febb9 = t598;
    *(uint64_t*)0x7fff001febb8 = v3437;

    // 0x180f44e08: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t599;
    *(uint8_t*)0x7fff001feb1e = t600;
    *(uint8_t*)0x7fff001feb1d = t601;
    *(uint8_t*)0x7fff001feb1c = t602;
    *(uint8_t*)0x7fff001feb1b = t603;
    *(uint8_t*)0x7fff001feb1a = t604;
    *(uint8_t*)0x7fff001feb19 = t605;
    *(uint64_t*)0x7fff001feb18 = v3450;

    // 0x180f44e17: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = t606;
    *(uint8_t*)0x7fff001feb3e = t607;
    *(uint8_t*)0x7fff001feb3d = t608;
    *(uint8_t*)0x7fff001feb3c = t609;
    *(uint8_t*)0x7fff001feb3b = t610;
    *(uint8_t*)0x7fff001feb3a = t611;
    *(uint8_t*)0x7fff001feb39 = t612;
    *(uint64_t*)0x7fff001feb38 = v3463;

    // 0x180f44e26: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3476;

    // 0x180f44e3b: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3491;

    // 0x180f44e4a: mov dword ptr [rbp - 0x234], ecx
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x180f44e64: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3519;

    // 0x180f44e7b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3558;

    // 0x180f44ee7: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3672;

    // 0x180f44f10: mov dword ptr [rbp - 0x218], ecx
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x180f44f23: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3753;

    // 0x180f44f4a: mov qword ptr [rbp - 0x270], rax
    *(uint64_t*)0x7fff001febc0 = v3791;

    // 0x180f44f56: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3703;

    // 0x180f44f64: mov dword ptr [rbp - 0x214], ecx
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x180f44f94: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44fa3: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44fad: mov qword ptr [rbp - 0x310], r11
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3884;

    // 0x180f44fc0: mov dword ptr [rbp - 0x210], r14d
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x180f44fc7: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f44fda: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45057: mov qword ptr [rbp - 0x198], r12
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x180f450ff: mov dword ptr [rbp - 0x204], ecx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x180f45108: mov dword ptr [rbp - 0x200], edi
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180f45129: cmp r14, r9
    *(bytes<0>*)<sym> = 0x5bb73dc33328967f;

    // 0x180f45132: mov dword ptr [rbp - 0x22c], esi
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x180f45141: mov dword ptr [rbp - 0x230], esi
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x180f45160: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v4557;

    // 0x180f4516a: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4570;

    // 0x180f45202: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4715;

    // 0x180f45209: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v4709;

    // 0x180f45234: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v4777;

    // 0x180f45247: mov dword ptr [rbp - 0x1f4], edx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x180f45255: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4819;

    // 0x180f45265: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x180f45279: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45283: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f452ae: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f452b6: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f452c7: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f452df: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v5023;

    // 0x180f453db: mov dword ptr [rbp - 0x1f0], ebx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x180f453fd: mov dword ptr [rbp - 0x228], ecx
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x180f4543f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9a6fc6f7defb9c6d;

    // 0x180f45445: mov dword ptr [rbp - 0x224], ecx
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x180f45464: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v5513;

    // 0x180f4546f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v5531;

    // 0x180f45511: mov dword ptr [rbp - 0x1dc], ecx
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x180f45523: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v5678;

    // 0x180f45538: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v5739;

    // 0x180f45549: mov qword ptr [rbp - 0x258], rax
    *(uint64_t*)0x7fff001febd8 = v5748;

    // 0x180f45563: mov dword ptr [rbp - 0x1d8], r9d
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x180f4557b: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x180f45584: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v5676;

    // 0x180f4558f: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f455a1: mov qword ptr [rbp - 0x2b0], r15
    *(uint64_t*)0x7fff001feb80 = v5847;

    // 0x180f455ac: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f455b2: mov dword ptr [rbp - 0x1d4], esi
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x180f455bf: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f455d1: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f456be: mov dword ptr [rbp - 0x1d0], edi
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x180f456ce: mov dword ptr [rbp - 0x1e0], esi
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180f456e6: mov qword ptr [rbp - 0x268], r8
    *(uint64_t*)0x7fff001febc8 = v6361;

    // 0x180f456ff: mov dword ptr [rbp - 0x220], ecx
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x180f45740: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8d087bd3f9833109;

    // 0x180f45746: mov dword ptr [rbp - 0x21c], ecx
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x180f4577d: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v6537;

    // 0x180f457e0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6646;

    // 0x180f457f7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6677;

    // 0x180f45831: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v6704;

    // 0x180f4584e: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v6774;

    // 0x180f4585b: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v6710;

    // 0x180f45883: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f458a4: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f458ac: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f458bb: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f458cc: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6995;

    // 0x180f459c4: mov dword ptr [rbp - 0x1cc], esi
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x180f459e2: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x180f45a24: cmp r8, rax
    *(bytes<0>*)<sym> = 0x50304efef6438aa6;

    // 0x180f45a2b: mov qword ptr [rbp - 0x260], rax
    *(uint64_t*)0x7fff001febd0 = v7445;

    // 0x180f45a35: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x180f45a4c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7476;

    // 0x180f45a54: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v7497;

    // 0x180f45a5e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7515;

    // 0x180f45a78: mov qword ptr [rbp - 0x2a8], rcx
    *(uint64_t*)0x7fff001feb88 = v7547;

    // 0x180f45a85: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180f45a94: cmp word ptr [rbp - 0x70], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45ab5: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v7628;

    // 0x180f45aef: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45b6c: cmp word ptr [rbp - 0x48], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45b77: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45ba8: cmp word ptr [rbp - 0x64], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45bb0: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45be5: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45beb: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f45c6c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcfbfb0510e26e804;

    // 0x180f45c7e: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v8118;

    // 0x180f45cba: cmp r8, rax
    *(bytes<0>*)<sym> = 0x333e4f79741300c2;

    // 0x180f45ceb: mov dword ptr [rbp - 0x1fc], ebx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x180f45d05: cmp r9, rax
    *(bytes<0>*)<sym> = 0x175a8b57674672d6;

    // 0x180f45d1a: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v8447;

    // 0x180f45e5a: mov qword ptr [rbp - 0x2e0], r12
    *(uint8_t*)0x7fff001feb57 = 0xde;
    *(uint8_t*)0x7fff001feb56 = 0xf3;
    *(uint8_t*)0x7fff001feb55 = 0x1c;
    *(uint8_t*)0x7fff001feb54 = 0xd7;
    *(uint8_t*)0x7fff001feb53 = 0x88;
    *(uint8_t*)0x7fff001feb52 = 0x7c;
    *(uint8_t*)0x7fff001feb51 = 0xe8;
    *(uint64_t*)0x7fff001feb50 = v8821;

    // 0x180f45e7c: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8857;

    // 0x180f45f9b: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v9186;

    // 0x180f45fb3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9210;

    // 0x180f46004: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0xb0;
    *(uint8_t*)0x7fff001feb5e = 0x4a;
    *(uint8_t*)0x7fff001feb5d = 0x38;
    *(uint8_t*)0x7fff001feb5c = 0x74;
    *(uint8_t*)0x7fff001feb5b = 0x44;
    *(uint8_t*)0x7fff001feb5a = 0x64;
    *(uint8_t*)0x7fff001feb59 = 0x6e;
    *(uint64_t*)0x7fff001feb58 = v9309;

    // 0x180f46051: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v9381;

    // 0x180f4605c: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v9399;

    // 0x180f460cb: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v9529;

    // 0x180f460e1: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v9556;

    // 0x180f460eb: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9574;

    // 0x180f46108: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa8135ec123061d6c;

    // 0x180f46111: mov dword ptr [rbp - 0x1e8], ecx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x180f4615f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf369a6bf528da4f3;

    // 0x180f46168: mov dword ptr [rbp - 0x1e4], ecx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x180f461b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe76361829d076da6;

    // 0x180f461f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9879;

    // 0x180f461ff: mov qword ptr [rbp - 0x2d0], r10
    *(uint8_t*)0x7fff001feb67 = 0x91;
    *(uint8_t*)0x7fff001feb66 = 0x15;
    *(uint8_t*)0x7fff001feb65 = 0xb0;
    *(uint8_t*)0x7fff001feb64 = 0xa2;
    *(uint8_t*)0x7fff001feb63 = 0x2c;
    *(uint8_t*)0x7fff001feb62 = 0xd2;
    *(uint8_t*)0x7fff001feb61 = 0x55;
    *(uint64_t*)0x7fff001feb60 = v9910;

    // 0x180f4625e: mov qword ptr [rbp - 0x2c8], r10
    *(uint8_t*)0x7fff001feb6f = 0x5f;
    *(uint8_t*)0x7fff001feb6e = 0x17;
    *(uint8_t*)0x7fff001feb6d = 0x63;
    *(uint8_t*)0x7fff001feb6c = 0xb6;
    *(uint8_t*)0x7fff001feb6b = 0x1;
    *(uint8_t*)0x7fff001feb6a = 0x37;
    *(uint8_t*)0x7fff001feb69 = 0x93;
    *(uint64_t*)0x7fff001feb68 = v10021;

    // 0x180f4627f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10054;

    // 0x180f46290: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v10074;

    // 0x180f462a0: mov qword ptr [rbp - 0x240], rcx
    *(uint64_t*)0x7fff001febf0 = v10096;

    // 0x180f462fd: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10240;

    // 0x180f4632f: mov qword ptr [rbp - 0x248], r8
    *(uint64_t*)0x7fff001febe8 = v10290;

    // 0x180f46382: mov qword ptr [rbp - 0x2b8], r8
    *(uint64_t*)0x7fff001feb78 = v10391;

    // 0x180f4639c: mov qword ptr [rbp - 0x2c0], rdx
    *(uint64_t*)0x7fff001feb70 = v10431;

    // 0x180f463fc: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10560;

    // 0x180f4641c: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v10610;

    // 0x180f46453: mov dword ptr [rbp - 0x1c0], eax
    *(uint32_t*)0x7fff001fec70 = 0x1d;

    // 0x180f46470: mov dword ptr [rbp - 0x1c4], esi
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x180f464ac: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10801;

    // 0x180f464f5: mov qword ptr [rbp - 0x298], rax
    *(uint64_t*)0x7fff001feb98 = v10918;

    // 0x180f464fe: cmp word ptr [rbp - 0xb4], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46509: mov dword ptr [rbp - 0xb4], ecx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180f46511: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4651b: mov dword ptr [rbp - 0x1c8], eax
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x180f4652a: mov qword ptr [rbp - 0x2a0], rdi
    *(uint64_t*)0x7fff001feb90 = v10998;

    // 0x180f46538: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v11019;

    // 0x180f46567: mov dword ptr [rbp - 0x1bc], r15d
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x180f46578: cmp word ptr [rbp - 0x70], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46580: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11160;

    // 0x180f465a4: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180f465dc: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180f46605: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180f46612: mov dword ptr [rbp - 0xbc], r15d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180f46619: shr dword ptr [rbp - 0x24], 6
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x180f46621: shr dword ptr [rbp - 0x144], 6
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x180f46628: shr dword ptr [rbp - 0x5c], 6
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x180f46637: cmp word ptr [rbp - 0x54], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4663e: mov dword ptr [rbp - 0x54], eax
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180f46652: mov dword ptr [rbp - 0xac], r15d
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180f46675: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180f4667a: cmp di, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4669e: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f466ee: cmp ax, word ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f466f6: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f466fe: cmp word ptr [rbp - 0x1bc], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4673a: cmp word ptr [rbp - 0x64], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46746: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f467e2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11993;

    // 0x180f467ed: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t613;
    *(uint8_t*)0x7fff001fed36 = t614;
    *(uint8_t*)0x7fff001fed35 = t615;
    *(uint8_t*)0x7fff001fed34 = t616;
    *(uint8_t*)0x7fff001fed33 = t617;
    *(uint8_t*)0x7fff001fed32 = t618;
    *(uint8_t*)0x7fff001fed31 = t619;
    *(uint64_t*)0x7fff001fed30 = v12015;

    // 0x180f4682c: cmp word ptr [rbp - 0x1d8], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46840: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46850: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v12113;

    // 0x180f46869: cmp word ptr [rbp - 0x1d4], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46926: cmp r8, rax
    *(bytes<0>*)<sym> = 0x10ec91d91db2cc20;

    // 0x180f4696e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3e6065b3fe03438c;

    // 0x180f469b3: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbb2f7ec178378906;

    // 0x180f469cb: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180f469d8: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180f469df: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x180f469f6: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x180f46a41: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12705;

    // 0x180f46a70: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t620;
    *(uint8_t*)0x7fff001feda6 = t621;
    *(uint8_t*)0x7fff001feda5 = t622;
    *(uint8_t*)0x7fff001feda4 = t623;
    *(uint8_t*)0x7fff001feda3 = t624;
    *(uint8_t*)0x7fff001feda2 = t625;
    *(uint8_t*)0x7fff001feda1 = t626;
    *(uint64_t*)0x7fff001feda0 = v12799;

    // 0x180f46b13: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v13014;

    // 0x180f46b21: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t627;
    *(uint8_t*)0x7fff001fecce = t628;
    *(uint8_t*)0x7fff001feccd = t629;
    *(uint8_t*)0x7fff001feccc = t630;
    *(uint8_t*)0x7fff001feccb = t631;
    *(uint8_t*)0x7fff001fecca = t632;
    *(uint8_t*)0x7fff001fecc9 = t633;
    *(uint64_t*)0x7fff001fecc8 = v13036;

    // 0x180f46bc7: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t634;
    *(uint8_t*)0x7fff001fec86 = t635;
    *(uint8_t*)0x7fff001fec85 = t636;
    *(uint8_t*)0x7fff001fec84 = t637;
    *(uint8_t*)0x7fff001fec83 = t638;
    *(uint8_t*)0x7fff001fec82 = t639;
    *(uint8_t*)0x7fff001fec81 = t640;
    *(uint64_t*)0x7fff001fec80 = v13259;

    // 0x180f46c45: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v13428;

    // 0x180f46c7b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t641;
    *(uint8_t*)0x7fff001fed3e = t642;
    *(uint8_t*)0x7fff001fed3d = t643;
    *(uint8_t*)0x7fff001fed3c = t644;
    *(uint8_t*)0x7fff001fed3b = t645;
    *(uint8_t*)0x7fff001fed3a = t646;
    *(uint8_t*)0x7fff001fed39 = t647;
    *(uint64_t*)0x7fff001fed38 = v13498;

    // 0x180f46c91: mov dword ptr [rbp - 0x64], eax
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180f46cce: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46ce0: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46cf8: cmp r10w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46d03: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46d13: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46d5d: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180f46d84: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180f46d98: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46d9f: mov dword ptr [rbp - 0x110], esi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180f46da7: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46dac: mov dword ptr [rbp - 0x160], edx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x180f46db4: mov dword ptr [rbp - 0x158], ebx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x180f46dd5: mov dword ptr [rbp - 0xc4], r8d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x180f46ddf: mov dword ptr [rbp - 0x150], edx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180f46df0: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180f46dfa: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180f46e1f: cmp word ptr [rbp - 0x1f8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e2b: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e40: cmp word ptr [rbp - 0x1f4], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e53: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e60: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46e9d: mov dword ptr [rbp - 0xcc], r8d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180f46ea9: mov dword ptr [rbp - 0x2c], eax
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x180f46ec5: cmp word ptr [rbp - 0x214], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46eda: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46ee9: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v14439;

    // 0x180f46f02: cmp word ptr [rbp - 0x210], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f46fb6: mov dword ptr [rbp - 0xc8], r9d
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x180f46fca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf930b4cb55b3aaf8;

    // 0x180f47016: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1b67747338538b4f;

    // 0x180f4705c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xab7437753006d571;

    // 0x180f47086: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180f47095: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v14986;

    // 0x180f470a2: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f470b3: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f470f1: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180f47179: mov dword ptr [rbp - 0x128], r12d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180f4718b: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f471b7: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f471c1: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4722c: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f4723d: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = 0x89;
    *(uint8_t*)0x7fff001fee46 = 0xd5;
    *(uint8_t*)0x7fff001fee45 = 0x65;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0xea;
    *(uint8_t*)0x7fff001fee42 = 0xee;
    *(uint8_t*)0x7fff001fee41 = 0x29;
    *(uint64_t*)0x7fff001fee40 = v15544;

    // 0x180f47247: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t648;
    *(uint8_t*)0x7fff001fee4e = t649;
    *(uint8_t*)0x7fff001fee4d = t650;
    *(uint8_t*)0x7fff001fee4c = t651;
    *(uint8_t*)0x7fff001fee4b = t652;
    *(uint8_t*)0x7fff001fee4a = t653;
    *(uint8_t*)0x7fff001fee49 = t654;
    *(uint64_t*)0x7fff001fee48 = v15557;

    // 0x180f47252: mov qword ptr [r11 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t655;
    *(uint8_t*)0x7fff001fee7e = t656;
    *(uint8_t*)0x7fff001fee7d = t657;
    *(uint8_t*)0x7fff001fee7c = t658;
    *(uint8_t*)0x7fff001fee7b = t659;
    *(uint8_t*)0x7fff001fee7a = t660;
    *(uint8_t*)0x7fff001fee79 = t661;
    *(uint64_t*)0x7fff001fee78 = v15570;

    // 0x180f4725d: mov qword ptr [r11 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t662;
    *(uint8_t*)0x7fff001feebe = t663;
    *(uint8_t*)0x7fff001feebd = t664;
    *(uint8_t*)0x7fff001feebc = t665;
    *(uint8_t*)0x7fff001feebb = t666;
    *(uint8_t*)0x7fff001feeba = t667;
    *(uint8_t*)0x7fff001feeb9 = t668;
    *(uint64_t*)0x7fff001feeb8 = v15583;

    // 0x180f47268: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t669;
    *(uint8_t*)0x7fff001feec6 = t670;
    *(uint8_t*)0x7fff001feec5 = t671;
    *(uint8_t*)0x7fff001feec4 = t672;
    *(uint8_t*)0x7fff001feec3 = t673;
    *(uint8_t*)0x7fff001feec2 = t674;
    *(uint8_t*)0x7fff001feec1 = t675;
    *(uint64_t*)0x7fff001feec0 = v15596;

    // 0x180f47276: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v15609;

    // 0x180f47284: mov qword ptr [r11 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t676;
    *(uint8_t*)0x7fff001feee6 = t677;
    *(uint8_t*)0x7fff001feee5 = t678;
    *(uint8_t*)0x7fff001feee4 = t679;
    *(uint8_t*)0x7fff001feee3 = t680;
    *(uint8_t*)0x7fff001feee2 = t681;
    *(uint8_t*)0x7fff001feee1 = t682;
    *(uint64_t*)0x7fff001feee0 = v15622;

    // 0x180f4729c: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f472ac: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f472e5: cmp eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f472ee: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f472fa: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v15805;

    // 0x180f47366: mov qword ptr [r11 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t683;
    *(uint8_t*)0x7fff001feefe = t684;
    *(uint8_t*)0x7fff001feefd = t685;
    *(uint8_t*)0x7fff001feefc = t686;
    *(uint8_t*)0x7fff001feefb = t687;
    *(uint8_t*)0x7fff001feefa = t688;
    *(uint8_t*)0x7fff001feef9 = t689;
    *(uint64_t*)0x7fff001feef8 = v15944;

    // 0x180f473bd: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v16021;

    // 0x180f473d5: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v16054;

    // 0x180f4741a: mov qword ptr [r11 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t690;
    *(uint8_t*)0x7fff001fef0e = t691;
    *(uint8_t*)0x7fff001fef0d = t692;
    *(uint8_t*)0x7fff001fef0c = t693;
    *(uint8_t*)0x7fff001fef0b = t694;
    *(uint8_t*)0x7fff001fef0a = t695;
    *(uint8_t*)0x7fff001fef09 = t696;
    *(uint64_t*)0x7fff001fef08 = v16171;

    // 0x180f47564: mov qword ptr [rsi + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16482;

    // 0x180f475e4: mov qword ptr [rsi + 0x190], r8
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16652;

    // 0x180f47602: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180f47683: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v16803;

    // 0x180f476a3: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180f4770f: mov dword ptr [rbp - 0xd4], r10d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180f4777a: mov dword ptr [rsi + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = 0x34;
    *(uint8_t*)0x7fff001fefda = 0x6c;
    *(uint8_t*)0x7fff001fefd9 = 0x18;
    *(uint32_t*)0x7fff001fefd8 = 0x346c181d;

    // 0x180f47814: mov dword ptr [r12 + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = 0x3d;
    *(uint8_t*)0x7fff001fefde = 0x48;
    *(uint8_t*)0x7fff001fefdd = 0x1f;
    *(uint8_t*)0x7fff001fefdc = 0xef;
    *(uint32_t*)0x7fff001fefdc = 0x3d481fef;

    // 0x180f4782e: mov dword ptr [r12 + 0x1a0], r15d
    *(uint8_t*)0x7fff001fefe3 = 0xc1;
    *(uint8_t*)0x7fff001fefe2 = 0x36;
    *(uint8_t*)0x7fff001fefe1 = 0x54;
    *(uint8_t*)0x7fff001fefe0 = 0xb5;
    *(uint32_t*)0x7fff001fefe0 = 0xc13654b5;

    // 0x1813551ed: push rbp
    *(uint8_t*)0x7fff001fee37 = t697;
    *(uint8_t*)0x7fff001fee36 = t698;
    *(uint8_t*)0x7fff001fee35 = t699;
    *(uint8_t*)0x7fff001fee34 = t700;
    *(uint8_t*)0x7fff001fee33 = t701;
    *(uint8_t*)0x7fff001fee32 = t702;
    *(uint8_t*)0x7fff001fee31 = t703;
    *(uint64_t*)0x7fff001fee30 = v17538;

    // 0x181355200: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v17565;

    // 0x18135520c: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v17370;

    // 0x181355224: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf63bb7022ac89861;

    // 0x18135522a: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v17610;

    // 0x18135523d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf63bb7022ac89862;

    // 0x181355243: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17640;

    // 0x18135524f: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = t704;
    *(uint8_t*)0x7fff001feb8e = t705;
    *(uint8_t*)0x7fff001feb8d = t706;
    *(uint8_t*)0x7fff001feb8c = t707;
    *(uint8_t*)0x7fff001feb8b = t708;
    *(uint8_t*)0x7fff001feb8a = t709;
    *(uint8_t*)0x7fff001feb89 = t710;
    *(uint64_t*)0x7fff001feb88 = v17653;

    // 0x181355263: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v17668;

    // 0x181355267: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xc1;
    *(uint8_t*)0x7fff001fedb6 = 0x36;
    *(uint8_t*)0x7fff001fedb5 = 0x54;
    *(uint8_t*)0x7fff001fedb4 = 0xb5;
    *(uint8_t*)0x7fff001fedb3 = 0x3d;
    *(uint8_t*)0x7fff001fedb2 = 0x48;
    *(uint8_t*)0x7fff001fedb1 = 0x1f;
    *(uint64_t*)0x7fff001fedb0 = v17591;

    // 0x181355275: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v17699;

    // 0x18135528c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17728;

    // 0x181355293: mov r9d, esi
    *(bytes<0>*)<sym> = t711;

    // 0x181355296: neg r9d
    *(bytes<0>*)<sym> = t712;

    // 0x18135529f: and r9d, r13d
    *(bytes<0>*)<sym> = t713;

    // 0x1813552b4: mov eax, edi
    *(bytes<0>*)<sym> = t714;

    // 0x1813552b6: and eax, r13d
    *(bytes<0>*)<sym> = t715;

    // 0x1813552b9: mov dword ptr [rbp - 0x1a4], eax
    *(uint8_t*)0x7fff001fec8f = t716;
    *(uint8_t*)0x7fff001fec8e = t717;
    *(uint8_t*)0x7fff001fec8d = t718;
    *(uint8_t*)0x7fff001fec8c = t719;
    *(uint32_t*)0x7fff001fec8c = v17782;

    // 0x1813552bf: mov r8d, edi
    *(bytes<0>*)<sym> = t714;

    // 0x1813552c2: sub r8d, esi
    *(bytes<0>*)<sym> = t720;

    // 0x1813552c5: and r8d, r13d
    *(bytes<0>*)<sym> = t721;

    // 0x1813552ce: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t722;
    *(uint8_t*)0x7fff001fec76 = t723;
    *(uint8_t*)0x7fff001fec75 = t724;
    *(uint8_t*)0x7fff001fec74 = t725;
    *(uint8_t*)0x7fff001fec73 = t726;
    *(uint8_t*)0x7fff001fec72 = t727;
    *(uint8_t*)0x7fff001fec71 = t728;
    *(uint64_t*)0x7fff001fec70 = v17747;

    // 0x1813552dc: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = t729;
    *(uint8_t*)0x7fff001feb76 = t730;
    *(uint8_t*)0x7fff001feb75 = t731;
    *(uint8_t*)0x7fff001feb74 = t732;
    *(uint8_t*)0x7fff001feb73 = t733;
    *(uint8_t*)0x7fff001feb72 = t734;
    *(uint8_t*)0x7fff001feb71 = t735;
    *(uint64_t*)0x7fff001feb70 = v17775;

    // 0x1813552e7: mov ecx, esi
    *(bytes<0>*)<sym> = t736;

    // 0x1813552e9: and ecx, r13d
    *(bytes<0>*)<sym> = t737;

    // 0x1813552ec: mov dword ptr [rbp - 0x1a0], ecx
    *(uint8_t*)0x7fff001fec93 = t738;
    *(uint8_t*)0x7fff001fec92 = t739;
    *(uint8_t*)0x7fff001fec91 = t740;
    *(uint32_t*)0x7fff001fec90 = v17862;

    // 0x1813552f4: cmp r9d, r8d
    *(bytes<0>*)<sym> = t741;

    // 0x181355311: cmp r9d, ebx
    *(bytes<0>*)<sym> = t742;

    // 0x181355317: add eax, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x181355319: mov r9d, esi
    *(bytes<0>*)<sym> = t736;

    // 0x18135531c: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = t744;
    *(uint8_t*)0x7fff001feb86 = t745;
    *(uint8_t*)0x7fff001feb85 = t746;
    *(uint8_t*)0x7fff001feb84 = t747;
    *(uint8_t*)0x7fff001feb83 = t748;
    *(uint8_t*)0x7fff001feb82 = t749;
    *(uint8_t*)0x7fff001feb81 = t750;
    *(uint64_t*)0x7fff001feb80 = v17852;

    // 0x181355323: sub r9d, eax
    *(bytes<0>*)<sym> = t751;

    // 0x181355326: add r9d, edx
    *(bytes<0>*)<sym> = t752;

    // 0x181355333: neg eax
    *(bytes<0>*)<sym> = t753;

    // 0x181355338: and r11d, r13d
    *(bytes<0>*)<sym> = t754;

    // 0x18135533b: and r10d, r13d
    *(bytes<0>*)<sym> = t755;

    // 0x181355342: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = t756;
    *(uint8_t*)0x7fff001feb7e = t757;
    *(uint8_t*)0x7fff001feb7d = t758;
    *(uint8_t*)0x7fff001feb7c = t759;
    *(uint8_t*)0x7fff001feb7b = t760;
    *(uint8_t*)0x7fff001feb7a = t761;
    *(uint8_t*)0x7fff001feb79 = t762;
    *(uint64_t*)0x7fff001feb78 = v18013;

    // 0x181355353: cmp r11d, r10d
    *(bytes<0>*)<sym> = t763;

    // 0x18135535a: lea r15d, [rdx + rsi]
    *(bytes<0>*)<sym> = t764;

    // 0x18135535e: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xc2;
    *(uint8_t*)0x7fff001fedda = 0xa7;
    *(uint8_t*)0x7fff001fedd9 = 0x51;
    *(uint64_t*)0x7fff001fedd8 = v17896;

    // 0x181355362: sub r15d, r12d
    *(bytes<0>*)<sym> = t765;

    // 0x181355365: and r15d, r13d
    *(bytes<0>*)<sym> = t766;

    // 0x181355370: cmp r15d, esi
    *(bytes<0>*)<sym> = t767;

    // 0x181355377: and r10d, edx
    *(bytes<0>*)<sym> = t768;

    // 0x18135537a: or r10d, r14d
    *(bytes<0>*)<sym> = t769;

    // 0x18135537f: cmp r11d, ebx
    *(bytes<0>*)<sym> = t770;

    // 0x181355385: sub eax, r12d
    *(bytes<0>*)<sym> = t771;

    // 0x181355388: and eax, r13d
    *(bytes<0>*)<sym> = t772;

    // 0x18135538d: cmp eax, esi
    *(bytes<0>*)<sym> = t773;

    // 0x181355392: and ebx, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x181355394: or ebx, edx
    *(bytes<0>*)<sym> = t775;

    // 0x181355396: add ebx, r9d
    *(bytes<0>*)<sym> = t776;

    // 0x181355399: add r10d, edi
    *(bytes<0>*)<sym> = t777;

    // 0x18135539c: sub r10d, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x1813553e5: mov ecx, edx
    *(bytes<0>*)<sym> = t779;

    // 0x181355410: mov ecx, edx
    *(bytes<0>*)<sym> = t780;

    // 0x181355430: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t781;
    *(uint8_t*)0x7fff001fecb6 = t782;
    *(uint8_t*)0x7fff001fecb5 = t783;
    *(uint8_t*)0x7fff001fecb4 = t784;
    *(uint8_t*)0x7fff001fecb3 = t785;
    *(uint8_t*)0x7fff001fecb2 = t786;
    *(uint8_t*)0x7fff001fecb1 = t787;
    *(uint64_t*)0x7fff001fecb0 = v18380;

    // 0x18135543b: mov byte ptr [rbp - 0x148], sil
    *(uint8_t*)0x7fff001fece8 = t788;
    *(uint8_t*)0x7fff001fece8 = t788;

    // 0x181355465: mov ecx, edx
    *(bytes<0>*)<sym> = t789;

    // 0x181355481: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t790;
    *(uint8_t*)0x7fff001fecbe = t791;
    *(uint8_t*)0x7fff001fecbd = t792;
    *(uint8_t*)0x7fff001fecbc = t793;
    *(uint8_t*)0x7fff001fecbb = t794;
    *(uint8_t*)0x7fff001fecba = t795;
    *(uint8_t*)0x7fff001fecb9 = t796;
    *(uint64_t*)0x7fff001fecb8 = v18469;

    // 0x1813554b4: mov ecx, edx
    *(bytes<0>*)<sym> = t797;

    // 0x1813554d5: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t798;
    *(uint8_t*)0x7fff001fecc6 = t799;
    *(uint8_t*)0x7fff001fecc5 = t800;
    *(uint8_t*)0x7fff001fecc4 = t801;
    *(uint8_t*)0x7fff001fecc3 = t802;
    *(uint8_t*)0x7fff001fecc2 = t803;
    *(uint8_t*)0x7fff001fecc1 = t804;
    *(uint64_t*)0x7fff001fecc0 = v18572;

    // 0x1813554df: mov eax, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x1813554e1: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = t805;

    // 0x18135550a: mov ecx, edx
    *(bytes<0>*)<sym> = t806;

    // 0x181355539: mov ecx, edx
    *(bytes<0>*)<sym> = t807;

    // 0x181355545: movzx ebx, bl
    *(bytes<0>*)<sym> = t808;
    *(bytes<0>*)<sym> = t809;

    // 0x181355548: and ebx, eax
    *(bytes<0>*)<sym> = t810;

    // 0x18135555a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t811;
    *(uint8_t*)0x7fff001fecce = t812;
    *(uint8_t*)0x7fff001feccd = t813;
    *(uint8_t*)0x7fff001feccc = t814;
    *(uint8_t*)0x7fff001feccb = t815;
    *(uint8_t*)0x7fff001fecca = t816;
    *(uint8_t*)0x7fff001fecc9 = t817;
    *(uint64_t*)0x7fff001fecc8 = v18735;

    // 0x181355596: mov ecx, edx
    *(bytes<0>*)<sym> = t818;

    // 0x1813555b2: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t819;
    *(uint8_t*)0x7fff001fecd6 = t820;
    *(uint8_t*)0x7fff001fecd5 = t821;
    *(uint8_t*)0x7fff001fecd4 = t822;
    *(uint8_t*)0x7fff001fecd3 = t823;
    *(uint8_t*)0x7fff001fecd2 = t824;
    *(uint8_t*)0x7fff001fecd1 = t825;
    *(uint64_t*)0x7fff001fecd0 = v18828;

    // 0x1813555e2: mov ecx, edx
    *(bytes<0>*)<sym> = t826;

    // 0x1813555f1: mov ecx, eax
    *(bytes<0>*)<sym> = t827;

    // 0x181355603: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t828;
    *(uint8_t*)0x7fff001fecde = t829;
    *(uint8_t*)0x7fff001fecdd = t830;
    *(uint8_t*)0x7fff001fecdc = t831;
    *(uint8_t*)0x7fff001fecdb = t832;
    *(uint8_t*)0x7fff001fecda = t833;
    *(uint8_t*)0x7fff001fecd9 = t834;
    *(uint64_t*)0x7fff001fecd8 = v18925;

    // 0x181355612: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = t835;
    *(uint32_t*)0x7fff001fedfc = t836;

    // 0x181355615: movzx ecx, cl
    *(bytes<0>*)<sym> = t837;
    *(bytes<0>*)<sym> = t838;

    // 0x181355618: and ecx, eax
    *(bytes<0>*)<sym> = t839;

    // 0x18135561a: or ecx, ebx
    *(bytes<0>*)<sym> = t840;

    // 0x18135561c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t841;
    *(uint8_t*)0x7fff001fedf6 = t842;
    *(uint8_t*)0x7fff001fedf5 = t843;
    *(uint8_t*)0x7fff001fedf4 = t844;
    *(uint8_t*)0x7fff001fedf3 = t845;
    *(uint8_t*)0x7fff001fedf2 = t846;
    *(uint8_t*)0x7fff001fedf1 = t847;
    *(uint64_t*)0x7fff001fedf0 = v18967;

    // 0x18135562e: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v18989;

    // 0x18135566e: mov esi, r10d
    *(bytes<0>*)<sym> = t848;

    // 0x181355671: and esi, ecx
    *(bytes<0>*)<sym> = t849;

    // 0x181355676: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19070;

    // 0x18135567f: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v19085;

    // 0x181355686: lea esi, [rdx + rsi*2]
    *(bytes<0>*)<sym> = t850;

    // 0x181355689: mov edi, r10d
    *(bytes<0>*)<sym> = t848;

    // 0x18135568c: sub edi, esi
    *(bytes<0>*)<sym> = t851;

    // 0x18135568e: add edi, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x181355692: or edi, 0x7ffff
    *(bytes<0>*)<sym> = t853;

    // 0x181355698: neg esi
    *(bytes<0>*)<sym> = t854;

    // 0x18135569a: lea r15d, [r10 + rsi]
    *(bytes<0>*)<sym> = t855;

    // 0x18135569e: add r15d, 0x2783bb
    *(bytes<0>*)<sym> = t856;

    // 0x1813556a8: sub r15d, edi
    *(bytes<0>*)<sym> = t857;

    // 0x1813556b0: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19169;

    // 0x1813556b7: mov ebx, r10d
    *(bytes<0>*)<sym> = t848;

    // 0x1813556bf: and ebx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1813556c1: and edx, eax
    *(bytes<0>*)<sym> = t859;

    // 0x1813556c3: and r8d, eax
    *(bytes<0>*)<sym> = t860;

    // 0x1813556c6: and r15d, eax
    *(bytes<0>*)<sym> = t861;

    // 0x1813556cb: cmp edx, r8d
    *(bytes<0>*)<sym> = t862;

    // 0x1813556d1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t863;
    *(uint8_t*)0x7fff001fed36 = t864;
    *(uint8_t*)0x7fff001fed35 = t865;
    *(uint8_t*)0x7fff001fed34 = t866;
    *(uint8_t*)0x7fff001fed33 = t867;
    *(uint8_t*)0x7fff001fed32 = t868;
    *(uint8_t*)0x7fff001fed31 = t869;
    *(uint64_t*)0x7fff001fed30 = v19198;

    // 0x1813556de: cmp r15d, r8d
    *(bytes<0>*)<sym> = t870;

    // 0x1813556e5: mov r8d, edi
    *(bytes<0>*)<sym> = t871;

    // 0x1813556e8: sub r8d, esi
    *(bytes<0>*)<sym> = t872;

    // 0x1813556fc: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t873;
    *(uint8_t*)0x7fff001fede6 = t874;
    *(uint8_t*)0x7fff001fede5 = t875;
    *(uint8_t*)0x7fff001fede4 = t876;
    *(uint8_t*)0x7fff001fede3 = t877;
    *(uint8_t*)0x7fff001fede2 = t878;
    *(uint8_t*)0x7fff001fede1 = t879;
    *(uint64_t*)0x7fff001fede0 = v19298;

    // 0x181355700: add ecx, r10d
    *(bytes<0>*)<sym> = t880;

    // 0x181355703: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t881;
    *(uint8_t*)0x7fff001fec86 = t882;
    *(uint8_t*)0x7fff001fec85 = t883;
    *(uint8_t*)0x7fff001fec84 = t884;
    *(uint8_t*)0x7fff001fec83 = t885;
    *(uint8_t*)0x7fff001fec82 = t886;
    *(uint8_t*)0x7fff001fec81 = t887;
    *(uint64_t*)0x7fff001fec80 = v19055;

    // 0x18135570a: and ecx, eax
    *(bytes<0>*)<sym> = t888;

    // 0x18135570e: cmp ebx, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x181355713: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19359;

    // 0x18135571a: movzx ebx, dl
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x18135571d: add ebx, eax
    *(bytes<0>*)<sym> = t892;

    // 0x181355726: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t893;
    *(uint8_t*)0x7fff001fedce = t894;
    *(uint8_t*)0x7fff001fedcd = t895;
    *(uint8_t*)0x7fff001fedcc = t896;
    *(uint8_t*)0x7fff001fedcb = t897;
    *(uint8_t*)0x7fff001fedca = t898;
    *(uint8_t*)0x7fff001fedc9 = t899;
    *(uint64_t*)0x7fff001fedc8 = v19387;

    // 0x18135572a: mov r10d, eax
    *(bytes<0>*)<sym> = t900;

    // 0x18135572d: and r10d, 0x1ba
    *(bytes<0>*)<sym> = t901;

    // 0x181355737: sub r9d, r10d
    *(bytes<0>*)<sym> = t902;

    // 0x18135573c: cmp r11d, ecx
    *(bytes<0>*)<sym> = t903;

    // 0x181355742: sub r9d, eax
    *(bytes<0>*)<sym> = t904;

    // 0x181355745: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = t905;

    // 0x18135574b: lea ecx, [r9 + rdi]
    *(bytes<0>*)<sym> = t906;

    // 0x18135574f: add ecx, 0xdd
    *(bytes<0>*)<sym> = t907;

    // 0x18135575b: add r9d, r11d
    *(bytes<0>*)<sym> = t908;

    // 0x181355761: cmp r8d, ecx
    *(bytes<0>*)<sym> = t909;

    // 0x181355768: sub r10d, ebx
    *(bytes<0>*)<sym> = t910;

    // 0x18135576b: add r10d, eax
    *(bytes<0>*)<sym> = t911;

    // 0x18135576e: sub r10d, esi
    *(bytes<0>*)<sym> = t912;

    // 0x181355773: cmp r10d, r11d
    *(bytes<0>*)<sym> = t913;

    // 0x18135577a: and edi, esi
    *(bytes<0>*)<sym> = t914;

    // 0x18135577c: or edi, r14d
    *(bytes<0>*)<sym> = t915;

    // 0x18135577f: cmp ecx, r9d
    *(bytes<0>*)<sym> = t916;

    // 0x1813557b0: neg edi
    *(bytes<0>*)<sym> = t917;

    // 0x1813557bd: mov ecx, esi
    *(bytes<0>*)<sym> = t918;

    // 0x1813557d2: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t919;
    *(uint8_t*)0x7fff001fed26 = t920;
    *(uint8_t*)0x7fff001fed25 = t921;
    *(uint8_t*)0x7fff001fed24 = t922;
    *(uint8_t*)0x7fff001fed23 = t923;
    *(uint8_t*)0x7fff001fed22 = t924;
    *(uint8_t*)0x7fff001fed21 = t925;
    *(uint64_t*)0x7fff001fed20 = v19667;

    // 0x181355803: mov ecx, esi
    *(bytes<0>*)<sym> = t926;

    // 0x18135581f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t927;
    *(uint8_t*)0x7fff001fed8e = t928;
    *(uint8_t*)0x7fff001fed8d = t929;
    *(uint8_t*)0x7fff001fed8c = t930;
    *(uint8_t*)0x7fff001fed8b = t931;
    *(uint8_t*)0x7fff001fed8a = t932;
    *(uint8_t*)0x7fff001fed89 = t933;
    *(uint64_t*)0x7fff001fed88 = v19595;

    // 0x18135584f: mov ecx, esi
    *(bytes<0>*)<sym> = t934;

    // 0x18135585b: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t935;
    *(uint8_t*)0x7fff001fecf6 = t936;
    *(uint8_t*)0x7fff001fecf5 = t937;
    *(uint8_t*)0x7fff001fecf4 = t938;
    *(uint8_t*)0x7fff001fecf3 = t939;
    *(uint8_t*)0x7fff001fecf2 = t940;
    *(uint8_t*)0x7fff001fecf1 = t941;
    *(uint64_t*)0x7fff001fecf0 = v19718;

    // 0x18135589e: mov ecx, esi
    *(bytes<0>*)<sym> = t942;

    // 0x1813558b7: cmp r11, rcx
    *(bytes<0>*)<sym> = t943;

    // 0x1813558c2: and eax, edi
    *(bytes<0>*)<sym> = t944;

    // 0x1813558c4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t945;
    *(uint8_t*)0x7fff001fedae = t946;
    *(uint8_t*)0x7fff001fedad = t947;
    *(uint8_t*)0x7fff001fedac = t948;
    *(uint8_t*)0x7fff001fedab = t949;
    *(uint8_t*)0x7fff001fedaa = t950;
    *(uint8_t*)0x7fff001feda9 = t951;
    *(uint64_t*)0x7fff001feda8 = v19960;

    // 0x1813558d7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1731d2dd1f1c7db2;

    // 0x181355919: mov ecx, esi
    *(bytes<0>*)<sym> = t952;

    // 0x181355942: mov ecx, esi
    *(bytes<0>*)<sym> = t953;

    // 0x18135595e: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t954;
    *(uint8_t*)0x7fff001fec56 = t955;
    *(uint8_t*)0x7fff001fec55 = t956;
    *(uint8_t*)0x7fff001fec54 = t957;
    *(uint8_t*)0x7fff001fec53 = t958;
    *(uint8_t*)0x7fff001fec52 = t959;
    *(uint8_t*)0x7fff001fec51 = t960;
    *(uint64_t*)0x7fff001fec50 = v20005;

    // 0x181355983: mov ecx, esi
    *(bytes<0>*)<sym> = t961;

    // 0x1813559a2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t962;
    *(uint8_t*)0x7fff001fed2e = t963;
    *(uint8_t*)0x7fff001fed2d = t964;
    *(uint8_t*)0x7fff001fed2c = t965;
    *(uint8_t*)0x7fff001fed2b = t966;
    *(uint8_t*)0x7fff001fed2a = t967;
    *(uint8_t*)0x7fff001fed29 = t968;
    *(uint64_t*)0x7fff001fed28 = v20165;

    // 0x1813559bb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20246;

    // 0x1813559e9: mov ecx, esi
    *(bytes<0>*)<sym> = t969;

    // 0x1813559fb: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x1;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x181355a10: cmp r11, rcx
    *(bytes<0>*)<sym> = t970;

    // 0x181355a16: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v20371;

    // 0x181355a34: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = t971;
    *(uint8_t*)0x7fff001febbe = t972;
    *(uint8_t*)0x7fff001febbd = t973;
    *(uint8_t*)0x7fff001febbc = t974;
    *(uint8_t*)0x7fff001febbb = t975;
    *(uint8_t*)0x7fff001febba = t976;
    *(uint8_t*)0x7fff001febb9 = t977;
    *(uint64_t*)0x7fff001febb8 = v20390;

    // 0x181355a43: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = t978;
    *(uint8_t*)0x7fff001febce = t979;
    *(uint8_t*)0x7fff001febcd = t980;
    *(uint8_t*)0x7fff001febcc = t981;
    *(uint8_t*)0x7fff001febcb = t982;
    *(uint8_t*)0x7fff001febca = t983;
    *(uint8_t*)0x7fff001febc9 = t984;
    *(uint64_t*)0x7fff001febc8 = v20410;

    // 0x181355a5d: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t985;
    *(uint8_t*)0x7fff001febc6 = t986;
    *(uint8_t*)0x7fff001febc5 = t987;
    *(uint8_t*)0x7fff001febc4 = t988;
    *(uint8_t*)0x7fff001febc3 = t989;
    *(uint8_t*)0x7fff001febc2 = t990;
    *(uint8_t*)0x7fff001febc1 = t991;
    *(uint64_t*)0x7fff001febc0 = v20450;

    // 0x181355a6b: cmp rsi, r11
    *(bytes<0>*)<sym> = t992;

    // 0x181355a6e: adc eax, 0
    *(bytes<0>*)<sym> = t993;

    // 0x181355a71: cmp rcx, 1
    *(bytes<0>*)<sym> = t994;

    // 0x181355a75: adc eax, -1
    *(bytes<0>*)<sym> = t995;

    // 0x181355a78: sub eax, r8d
    *(bytes<0>*)<sym> = t996;

    // 0x181355aa6: mov ecx, esi
    *(bytes<0>*)<sym> = t997;

    // 0x181355ad6: mov ecx, esi
    *(bytes<0>*)<sym> = t998;

    // 0x181355af4: cmp r8, rcx
    *(bytes<0>*)<sym> = t999;

    // 0x181355afd: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20677;

    // 0x181355b0e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t1000;
    *(uint8_t*)0x7fff001fec7e = t1001;
    *(uint8_t*)0x7fff001fec7d = t1002;
    *(uint8_t*)0x7fff001fec7c = t1003;
    *(uint8_t*)0x7fff001fec7b = t1004;
    *(uint8_t*)0x7fff001fec7a = t1005;
    *(uint8_t*)0x7fff001fec79 = t1006;
    *(uint64_t*)0x7fff001fec78 = v20532;

    // 0x181355b25: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x3c;

    // 0x181355b36: mov ecx, esi
    *(bytes<0>*)<sym> = t1007;

    // 0x181355b48: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t1008;
    *(uint8_t*)0x7fff001fed6e = t1009;
    *(uint8_t*)0x7fff001fed6d = t1010;
    *(uint8_t*)0x7fff001fed6c = t1011;
    *(uint8_t*)0x7fff001fed6b = t1012;
    *(uint8_t*)0x7fff001fed6a = t1013;
    *(uint8_t*)0x7fff001fed69 = t1014;
    *(uint64_t*)0x7fff001fed68 = v20658;

    // 0x181355b59: cmp r14, rcx
    *(bytes<0>*)<sym> = t1015;

    // 0x181355b8a: mov ecx, esi
    *(bytes<0>*)<sym> = t1016;

    // 0x181355b96: mov r11d, r15d
    *(bytes<0>*)<sym> = t1017;

    // 0x181355bae: cmp r14, rcx
    *(bytes<0>*)<sym> = t1018;

    // 0x181355bb4: mov ebx, eax
    *(bytes<0>*)<sym> = t1019;

    // 0x181355bb6: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = t1020;
    *(uint32_t*)0x7fff001fed60 = t1019;

    // 0x181355bc4: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v20910;

    // 0x181355bf7: mov ecx, r9d
    *(bytes<0>*)<sym> = t1021;

    // 0x181355c23: mov ecx, r9d
    *(bytes<0>*)<sym> = t1021;

    // 0x181355c43: movzx eax, r11b
    *(bytes<0>*)<sym> = t1022;
    *(bytes<0>*)<sym> = t1023;

    // 0x181355c47: and eax, ebx
    *(bytes<0>*)<sym> = t1024;

    // 0x181355c4c: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t1025;
    *(uint8_t*)0x7fff001feca6 = t1026;
    *(uint8_t*)0x7fff001feca5 = t1027;
    *(uint8_t*)0x7fff001feca4 = t1028;
    *(uint8_t*)0x7fff001feca3 = t1029;
    *(uint8_t*)0x7fff001feca2 = t1030;
    *(uint8_t*)0x7fff001feca1 = t1031;
    *(uint64_t*)0x7fff001feca0 = v21050;

    // 0x181355c6a: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21087;

    // 0x181355c7e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x93bf229faf391018;

    // 0x181355c85: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181355c93: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v20925;

    // 0x181355ca7: mov ecx, r9d
    *(bytes<0>*)<sym> = t1021;

    // 0x181355caa: mov ebx, r9d
    *(bytes<0>*)<sym> = t1021;

    // 0x181355cc6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x9f;
    *(uint8_t*)0x7fff001fed7e = 0xe3;
    *(uint8_t*)0x7fff001fed7d = 0xc6;
    *(uint8_t*)0x7fff001fed7c = 0xae;
    *(uint8_t*)0x7fff001fed7b = 0xf1;
    *(uint8_t*)0x7fff001fed7a = 0x1d;
    *(uint8_t*)0x7fff001fed79 = 0x9f;
    *(uint64_t*)0x7fff001fed78 = v21112;

    // 0x181355cdc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x953c70e4ea507abb;

    // 0x181355ce2: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v21237;

    // 0x181355d2e: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x42c32915f39813c5;

    // 0x181355d36: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x181355d3c: movzx esi, byte ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t1032;
    *(bytes<0>*)<sym> = t1033;

    // 0x181355d44: and ebx, esi
    *(bytes<0>*)<sym> = t1034;

    // 0x181355d46: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t1035;
    *(uint8_t*)0x7fff001fee26 = t1036;
    *(uint8_t*)0x7fff001fee25 = t1037;
    *(uint8_t*)0x7fff001fee24 = t1038;
    *(uint8_t*)0x7fff001fee23 = t1039;
    *(uint8_t*)0x7fff001fee22 = t1040;
    *(uint8_t*)0x7fff001fee21 = t1041;
    *(uint64_t*)0x7fff001fee20 = v21361;

    // 0x181355d50: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21381;

    // 0x181355d5a: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t1042;
    *(uint8_t*)0x7fff001fec9e = t1043;
    *(uint8_t*)0x7fff001fec9d = t1044;
    *(uint8_t*)0x7fff001fec9c = t1045;
    *(uint8_t*)0x7fff001fec9b = t1046;
    *(uint8_t*)0x7fff001fec9a = t1047;
    *(uint8_t*)0x7fff001fec99 = t1048;
    *(uint64_t*)0x7fff001fec98 = v21401;

    // 0x181355d65: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21419;

    // 0x181355d91: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = t1049;
    *(uint8_t*)0x7fff001febe6 = t1050;
    *(uint8_t*)0x7fff001febe5 = t1051;
    *(uint8_t*)0x7fff001febe4 = t1052;
    *(uint8_t*)0x7fff001febe3 = t1053;
    *(uint8_t*)0x7fff001febe2 = t1054;
    *(uint8_t*)0x7fff001febe1 = t1055;
    *(uint64_t*)0x7fff001febe0 = v21462;

    // 0x181355e1f: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = t1056;
    *(uint8_t*)0x7fff001febae = t1057;
    *(uint8_t*)0x7fff001febad = t1058;
    *(uint8_t*)0x7fff001febac = t1059;
    *(uint8_t*)0x7fff001febab = t1060;
    *(uint8_t*)0x7fff001febaa = t1061;
    *(uint8_t*)0x7fff001feba9 = t1062;
    *(uint64_t*)0x7fff001feba8 = v21581;

    // 0x181355e2e: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v21596;

    // 0x181355e3d: mov qword ptr [rbp - 0x290], r10
    *(uint8_t*)0x7fff001feba7 = t1063;
    *(uint8_t*)0x7fff001feba6 = t1064;
    *(uint8_t*)0x7fff001feba5 = t1065;
    *(uint8_t*)0x7fff001feba4 = t1066;
    *(uint8_t*)0x7fff001feba3 = t1067;
    *(uint8_t*)0x7fff001feba2 = t1068;
    *(uint8_t*)0x7fff001feba1 = t1069;
    *(uint64_t*)0x7fff001feba0 = v21611;

    // 0x181355e5d: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x3d;
    *(uint8_t*)0x7fff001febd6 = 0xce;
    *(uint8_t*)0x7fff001febd5 = 0xb;
    *(uint8_t*)0x7fff001febd4 = 0xdd;
    *(uint8_t*)0x7fff001febd3 = 0xfa;
    *(uint8_t*)0x7fff001febd2 = 0x7;
    *(uint8_t*)0x7fff001febd1 = 0xb4;
    *(uint64_t*)0x7fff001febd0 = v21634;

    // 0x181355e70: mov qword ptr [rbp - 0x248], r11
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v21665;

    // 0x181355e83: mov ecx, edx
    *(bytes<0>*)<sym> = t1070;

    // 0x181355e85: and ecx, esi
    *(bytes<0>*)<sym> = t1071;

    // 0x181355e8e: lea ecx, [rax + rcx*2]
    *(bytes<0>*)<sym> = t1072;

    // 0x181355e91: lea ebx, [rdx + rsi]
    *(bytes<0>*)<sym> = t1073;

    // 0x181355e99: and ebx, eax
    *(bytes<0>*)<sym> = t1074;

    // 0x181355e9b: neg ecx
    *(bytes<0>*)<sym> = t1075;

    // 0x181355e9d: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t1076;

    // 0x181355ea0: add edi, 0x5cecdb
    *(bytes<0>*)<sym> = t1077;

    // 0x181355ea9: and edi, eax
    *(bytes<0>*)<sym> = t1078;

    // 0x181355eaf: mov ecx, edx
    *(bytes<0>*)<sym> = t1079;

    // 0x181355eb1: and ecx, eax
    *(bytes<0>*)<sym> = t1080;

    // 0x181355eb3: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = t1081;
    *(uint8_t*)0x7fff001fed72 = t1082;
    *(uint8_t*)0x7fff001fed71 = t1083;
    *(uint8_t*)0x7fff001fed70 = t1084;
    *(uint32_t*)0x7fff001fed70 = v21749;

    // 0x181355ec3: mov ecx, eax
    *(bytes<0>*)<sym> = t1085;

    // 0x181355ec5: and ecx, 0x2971e0
    *(bytes<0>*)<sym> = t1086;

    // 0x181355ece: cmp ebx, esi
    *(bytes<0>*)<sym> = t1087;

    // 0x181355ed6: cmp edi, ebx
    *(bytes<0>*)<sym> = t1088;

    // 0x181355ee2: lea ebx, [rdx + r15]
    *(bytes<0>*)<sym> = t1089;

    // 0x181355ee6: add ebx, r11d
    *(bytes<0>*)<sym> = t1090;

    // 0x181355eec: sub r14d, ecx
    *(bytes<0>*)<sym> = t1091;

    // 0x181355eef: sub r14d, esi
    *(bytes<0>*)<sym> = t1092;

    // 0x181355efc: and r12d, r9d
    *(bytes<0>*)<sym> = t1093;

    // 0x181355f06: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t1094;
    *(uint8_t*)0x7fff001fed9e = t1095;
    *(uint8_t*)0x7fff001fed9d = t1096;
    *(uint8_t*)0x7fff001fed9c = t1097;
    *(uint8_t*)0x7fff001fed9b = t1098;
    *(uint8_t*)0x7fff001fed9a = t1099;
    *(uint8_t*)0x7fff001fed99 = t1100;
    *(uint64_t*)0x7fff001fed98 = v21873;

    // 0x181355f14: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t1101;
    *(uint8_t*)0x7fff001fed96 = t1102;
    *(uint8_t*)0x7fff001fed95 = t1103;
    *(uint8_t*)0x7fff001fed94 = t1104;
    *(uint8_t*)0x7fff001fed93 = t1105;
    *(uint8_t*)0x7fff001fed92 = t1106;
    *(uint8_t*)0x7fff001fed91 = t1107;
    *(uint64_t*)0x7fff001fed90 = v21893;

    // 0x181355f1b: mov r14d, eax
    *(bytes<0>*)<sym> = t1108;

    // 0x181355f1e: and r14d, 0x1f72e
    *(bytes<0>*)<sym> = t1109;

    // 0x181355f25: and ebx, r9d
    *(bytes<0>*)<sym> = t1110;

    // 0x181355f2b: cmp ebx, r15d
    *(bytes<0>*)<sym> = t1111;

    // 0x181355f32: mov eax, edx
    *(bytes<0>*)<sym> = t1079;

    // 0x181355f38: sub eax, edx
    *(bytes<0>*)<sym> = t1112;

    // 0x181355f3a: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t1113;
    *(uint8_t*)0x7fff001febde = t1114;
    *(uint8_t*)0x7fff001febdd = t1115;
    *(uint8_t*)0x7fff001febdc = t1116;
    *(uint8_t*)0x7fff001febdb = t1117;
    *(uint8_t*)0x7fff001febda = t1118;
    *(uint8_t*)0x7fff001febd9 = t1119;
    *(uint64_t*)0x7fff001febd8 = v21953;

    // 0x181355f41: add eax, r11d
    *(bytes<0>*)<sym> = t1120;

    // 0x181355f44: and eax, r9d
    *(bytes<0>*)<sym> = t1121;

    // 0x181355f50: cmp eax, r10d
    *(bytes<0>*)<sym> = t1122;

    // 0x181355f57: and r15d, r11d
    *(bytes<0>*)<sym> = t1123;

    // 0x181355f5a: or r15d, r13d
    *(bytes<0>*)<sym> = t1124;

    // 0x181355f5f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t1125;

    // 0x181355f65: or ecx, esi
    *(bytes<0>*)<sym> = t1126;

    // 0x181355f67: add ecx, edx
    *(bytes<0>*)<sym> = t1127;

    // 0x181355f69: and ecx, r9d
    *(bytes<0>*)<sym> = t1128;

    // 0x181355f73: cmp ecx, edx
    *(bytes<0>*)<sym> = t1129;

    // 0x181355f78: and ebx, esi
    *(bytes<0>*)<sym> = t1130;

    // 0x181355f7a: or ebx, eax
    *(bytes<0>*)<sym> = t1131;

    // 0x181355f7c: or ebx, r14d
    *(bytes<0>*)<sym> = t1132;

    // 0x181355f7f: add r15d, r8d
    *(bytes<0>*)<sym> = t1133;

    // 0x181355f82: sub r15d, ebx
    *(bytes<0>*)<sym> = t1134;

    // 0x181355f85: add r15d, 0x7b97
    *(bytes<0>*)<sym> = t1135;

    // 0x181355fa0: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = t1136;
    *(uint8_t*)0x7fff001fec06 = t1137;
    *(uint8_t*)0x7fff001fec05 = t1138;
    *(uint8_t*)0x7fff001fec04 = t1139;
    *(uint8_t*)0x7fff001fec03 = t1140;
    *(uint8_t*)0x7fff001fec02 = t1141;
    *(uint8_t*)0x7fff001fec01 = t1142;
    *(uint64_t*)0x7fff001fec00 = v22152;

    // 0x181355fc0: mov qword ptr [rbp - 0x2a0], r10
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x1;
    *(uint8_t*)0x7fff001feb93 = 0x7f;
    *(uint8_t*)0x7fff001feb92 = 0xff;
    *(uint8_t*)0x7fff001feb91 = 0xb6;
    *(uint64_t*)0x7fff001feb90 = v22183;

    // 0x1813560df: mov ecx, esi
    *(bytes<0>*)<sym> = t1143;

    // 0x1813560f5: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t1144;
    *(uint8_t*)0x7fff001fecfe = t1145;
    *(uint8_t*)0x7fff001fecfd = t1146;
    *(uint8_t*)0x7fff001fecfc = t1147;
    *(uint8_t*)0x7fff001fecfb = t1148;
    *(uint8_t*)0x7fff001fecfa = t1149;
    *(uint8_t*)0x7fff001fecf9 = t1150;
    *(uint64_t*)0x7fff001fecf8 = v22507;

    // 0x181356104: mov qword ptr [rbp - 0x220], r15
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v22527;

    // 0x18135610f: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v22542;

    // 0x18135611a: mov qword ptr [rbp - 0x238], r8
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v22557;

    // 0x181356125: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v22572;

    // 0x18135614d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1731d2dd1f1c7db1;

    // 0x181356156: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22618;

    // 0x181356187: mov ecx, edx
    *(bytes<0>*)<sym> = t1151;

    // 0x1813561e6: mov ecx, edx
    *(bytes<0>*)<sym> = t1152;

    // 0x1813561f9: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t1153;
    *(uint8_t*)0x7fff001fecf6 = t1154;
    *(uint8_t*)0x7fff001fecf5 = t1155;
    *(uint8_t*)0x7fff001fecf4 = t1156;
    *(uint8_t*)0x7fff001fecf3 = t1157;
    *(uint8_t*)0x7fff001fecf2 = t1158;
    *(uint8_t*)0x7fff001fecf1 = t1159;
    *(uint64_t*)0x7fff001fecf0 = v22794;

    // 0x1813562a8: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x89;
    *(uint8_t*)0x7fff001feda6 = 0xd5;
    *(uint8_t*)0x7fff001feda5 = 0x65;
    *(uint8_t*)0x7fff001feda4 = 0x81;
    *(uint8_t*)0x7fff001feda3 = 0xea;
    *(uint8_t*)0x7fff001feda2 = 0xee;
    *(uint8_t*)0x7fff001feda1 = 0x29;
    *(uint64_t*)0x7fff001feda0 = v22990;

    // 0x1813562d0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1160;
    *(uint8_t*)0x7fff001fed2e = t1161;
    *(uint8_t*)0x7fff001fed2d = t1162;
    *(uint8_t*)0x7fff001fed2c = t1163;
    *(uint8_t*)0x7fff001fed2b = t1164;
    *(uint8_t*)0x7fff001fed2a = t1165;
    *(uint8_t*)0x7fff001fed29 = t1166;
    *(uint64_t*)0x7fff001fed28 = v23043;

    // 0x1813562f4: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v23074;

    // 0x181356308: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t1167;
    *(uint8_t*)0x7fff001fedf6 = t1168;
    *(uint8_t*)0x7fff001fedf5 = t1169;
    *(uint8_t*)0x7fff001fedf4 = t1170;
    *(uint8_t*)0x7fff001fedf3 = t1171;
    *(uint8_t*)0x7fff001fedf2 = t1172;
    *(uint8_t*)0x7fff001fedf1 = t1173;
    *(uint64_t*)0x7fff001fedf0 = v23101;
```
