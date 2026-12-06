# Devirtualized pseudocode — chain driver_14039cafa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039cafa` |
| seed | `0xd4b72d7fec5dc392` |
| insns_emulated | `2523` |
| expected_insns | `2462` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14045be1e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2238 |
| raw mem_writes | 2449 |
| stmts after lifting | 4687 |
| constant-only writes before fold | 2658 |
| constant-only writes after fold  | 2658 |
| byte-stores coalesced | 258 |
| stmts killed by DCE | 2069 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff0c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3893 + v4041)
    t2 = (v5670 + v5678)
    t3 = (v5813 - v5815)
    t4 = (v5955 + v5815)
    t5 = zext<?>(v5982)
    t6 = zext<?>(v5985)
    t7 = zext<?>(v5993)
    t8 = zext<?>(v6002)
    t9 = zext<?>(v6007)
   t10 = zext<?>(v6015)
   t11 = zext<?>(v6024)
   t12 = zext<?>(v6027)
   t13 = zext<?>(v6036)
   t14 = (v6044 >> 0x1a)
   t15 = (v6053 >> 0x19)
   t16 = zext<?>(v6062)
   t17 = concat(0x0, ((v6079 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v6104)
   t20 = zext<?>(v6115)
   t21 = zext<?>(v6120)
   t22 = zext<?>(v6128)
   t23 = zext<?>(v6137)
   t24 = zext<?>(v6146)
   t25 = (v6138 << 0x1a)
   t26 = (v6037 | v6154)
   t27 = (v6168 >> 0x34)
   t28 = (v5980 >> 0x33)
   t29 = zext<?>(v6184)
   t30 = concat(0x0, ((v6201 == 1) ? 0x1 : 0x0))
   t31 = concat(0x0, ((v6221 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v6225)
   t33 = zext<?>(v6233)
   t34 = concat(0x0, (((~(v6250) & ~(v6254)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v6304)
   t36 = concat(0x0, ((v6310 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v6314)
   t38 = zext<?>(v6322)
   t39 = zext<?>(v6330)
   t40 = zext<?>(v6339)
   t41 = zext<?>(v6348)
   t42 = (v6357 & v6161)
   t43 = zext<?>(v6366)
   t44 = (v6367 << 0x34)
   t45 = (v6359 | v6375)
   t46 = (v6389 - v6382)
   t47 = (v6399 + v6382)
   t48 = (v6687 - v6685)
   t49 = (v6697 + v6685)
   t50 = (v7615 ^ v7613)
   t51 = (v7617 * v7613)
   t52 = (v7628 >> 0x3c)
   t53 = (v7637 >> 0x20)
   t54 = (v7639 >> (zext<64>(extract<7:0>(v7630)) & 0x3f))
   t55 = (v7666 ^ v7653)
   t56 = (v7668 * v7653)
   t57 = (v7679 >> 0x3c)
   t58 = (v7688 >> 0x20)
   t59 = (v7690 >> (zext<64>(extract<7:0>(v7681)) & 0x3f))
   t60 = (v7646 ^ v7624)
   t61 = (v7704 * v7613)
   t62 = (v7697 ^ v7675)
   t63 = (v7715 * v7653)
   t64 = (v7722 ^ v7711)
   t65 = (v7733 + v7726)
   t66 = (v7756 ^ v7754)
   t67 = (v7758 * v7754)
   t68 = (v7769 >> 0x3c)
   t69 = (v7778 >> 0x20)
   t70 = (v7780 >> (zext<64>(extract<7:0>(v7771)) & 0x3f))
   t71 = (v7787 ^ v7765)
   t72 = (v7794 * v7754)
   t73 = (v7801 ^ v7711)
   t74 = (v7812 ^ v7805)
   t75 = (v7823 ^ v7821)
   t76 = (v7836 * v7821)
   t77 = (v7847 >> 0x3c)
   t78 = (v7856 >> 0x20)
   t79 = (v7858 >> (zext<64>(extract<7:0>(v7849)) & 0x3f))
   t80 = (v7865 ^ v7843)
   t81 = (v7872 * v7821)
   t82 = (v7879 ^ v7711)
   t83 = (v7890 ^ v7883)
   t84 = (v7892 | v7814)
   t85 = concat(0x0, ((v7935 == 1) ? 0x1 : 0x0))
   t86 = (v7611 ^ v7939)
   t87 = (v7941 * v7939)
   t88 = (v7952 >> 0x3c)
   t89 = (v7961 >> 0x20)
   t90 = (v7963 >> (zext<64>(extract<7:0>(v7954)) & 0x3f))
   t91 = (v7970 ^ v7948)
   t92 = (v8107 * v7939)
   t93 = (v8114 ^ v7711)
   t94 = concat(0x0, ((v8140 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v8235)
   t96 = (v8236 * v7735)
   t97 = (v8422 - v8243)
   t98 = (v8432 + v8243)
   t99 = (v8659 - v8651)
  t100 = (v8669 + v8661)
  t101 = (v8919 - v8683)
  t102 = (v9142 - v8683)
  t103 = (v9202 + v9152)
  t104 = (v9382 - v9374)
  t105 = (v9560 - v8683)
  t106 = (v9599 + v9591)
  t107 = (v9374 + v7979)
  t108 = (v9625 + v9617)
  t109 = zext<?>(v9662)
  t110 = zext<?>(v9665)
  t111 = (v9666 + v9666)
  t112 = (v9660 + v9681)
  t113 = (v9683 - v9673)
  t114 = (v9685 & v9725)
  t115 = (v9734 >> 0x21)
  t116 = (v9743 >> 0x20)
  t117 = zext<?>(v9752)
  t118 = zext<?>(v9768)
  t119 = (v9687 & v9725)
  t120 = zext<?>(v9792)
  t121 = zext<?>(v9801)
  t122 = (v9802 << 0x21)
  t123 = (v9810 | v9777)
  t124 = (v9840 * v9817)
  t125 = (v9842 + v9832)
  t126 = (v9832 + v9817)
  t127 = (v10023 - v10021)
  t128 = (v9660 - v10062)
  t129 = (v9817 - v10062)
  t130 = (v10062 + v10074)
  t131 = (v10078 - v10074)
  t132 = (v10064 - v10074)
  t133 = (v10191 + v10021)
  t134 = concat(extract<63:8>(v10195), 0x0)
  t135 = (v10527 - v10525)
  t136 = (v10537 + v10525)
  t137 = (v10879 + v9641)
  t138 = zext<?>(v10993)
  t139 = zext<?>(v11144)
  t140 = zext<?>(v11205)
  t141 = zext<?>(v11236)
  t142 = zext<?>(v11267)
  t143 = zext<?>(v11538)
  t144 = zext<?>(v11599)
  t145 = zext<?>(v11690)
  t146 = (v11743 + v11741)
  t147 = (v11764 + v11741)
  t148 = (v11745 + 0x140003dc3)
  t149 = (v11793 + v11785)
  t150 = concat(0x140434e, ((v11848 == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, (((~(v11871) & ~(v11875)) == 1) ? 0x1 : 0x0))
  t152 = (v11892 ^ v11842)
  t153 = (v11894 + v11905)
  t154 = (v11921 + v11913)
  t155 = (v11923 * v11879)
  t156 = concat(0x0, (((~(v11960) & ~(v11964)) == 1) ? 0x1 : 0x0))
  t157 = (v11970 ^ v11842)
  t158 = (v11972 + v11905)
  t159 = (v11979 - v11931)
  t160 = (v11995 + v11987)
  t161 = (v11997 * v11968)
  t162 = (v12005 + v11931)
  t163 = concat(0x0, (((~(v12039) & ~(v12043)) == 1) ? 0x1 : 0x0))
  t164 = (v12058 ^ v11842)
  t165 = (v12067 ^ v11842)
  t166 = (v12069 + v11829)
  t167 = (v12078 - v12060)
  t168 = (v12094 + v12086)
  t169 = (v12096 * v11968)
  t170 = (v12119 + v12060)
  t171 = (v12121 + v12115)
  t172 = (v12137 ^ v12076)
  t173 = (v12165 - v12139)
  t174 = (v12175 + v12167)
  t175 = concat(0x140434e, (((v11848 == 1) ? 0x1 : 0x0) | (((~(v11960) & ~(v11964)) == 1) ? 0x1 : 0x0)))
  t176 = zext<?>(v12193)
  t177 = (v12177 * v12194)
  t178 = (v12139 + v11827)
  t179 = (v12200 + v12196)
  t180 = (v12216 ^ v12076)
  t181 = (v12225 - v12218)
  t182 = (v12235 + v12227)
  t183 = (v12237 * v12194)
  t184 = (v12218 + v11827)
  t185 = (v12249 + v12245)
  t186 = (v12265 ^ v12076)
  t187 = (v12274 - v12267)
  t188 = (v12284 + v12276)
  t189 = (v12286 * v12194)
  t190 = (v12267 + v11827)
  t191 = (v12298 + v12294)
  t192 = (v12314 ^ v12076)
  t193 = (v12157 - v12316)
  t194 = (v12331 + v12323)
  t195 = (v12333 * v12194)
  t196 = (v12316 + v11827)
  t197 = (v12345 + v12341)
  t198 = (v12649 + v11817)
  t199 = (v12651 + 0xfffffffffffffee8)
  t200 = -(v12649)
  t201 = (v12661 * v12045)
  t202 = (v12945 ^ v12943)
  t203 = (v12949 * v12943)
  t204 = (v12960 >> 0x3c)
  t205 = (v12969 >> 0x20)
  t206 = (v12971 >> (zext<64>(extract<7:0>(v12962)) & 0x3f))
  t207 = (v12978 ^ v12956)
  t208 = (v12996 * v12943)
  t209 = (v13009 ^ v13007)
  t210 = (v13011 * v13007)
  t211 = (v13022 >> 0x3c)
  t212 = (v13031 >> 0x20)
  t213 = (v13033 >> (zext<64>(extract<7:0>(v13024)) & 0x3f))
  t214 = (v13040 ^ v13018)
  t215 = (v13047 * v13007)
  t216 = (v13054 ^ v13003)
  t217 = (v13067 ^ v13065)
  t218 = (v13071 * v13065)
  t219 = (v13082 >> 0x3c)
  t220 = (v13091 >> 0x20)
  t221 = (v13093 >> (zext<64>(extract<7:0>(v13084)) & 0x3f))
  t222 = (v13107 ^ v13058)
  t223 = (v13100 ^ v13078)
  t224 = (v13116 * v13065)
  t225 = (v13123 ^ v13003)
  t226 = (v13134 ^ v13127)
  t227 = zext<?>(v13145)
  t228 = concat(extract<63:8>(v13146), (extract<7:0>(v13143) ^ 0x1))
  t229 = zext<?>(v13159)
  t230 = zext<?>(v13166)
  t231 = (v13176 * v13167)
  t232 = (v13136 | v13109)
  t233 = concat(extract<63:8>(v13143), ((v13193 == 1) ? 0x1 : 0x0))
  t234 = (v13210 ^ v13208)
  t235 = (v13225 * v13208)
  t236 = (v13236 >> 0x3c)
  t237 = (v13245 >> 0x20)
  t238 = (v13247 >> (zext<64>(extract<7:0>(v13238)) & 0x3f))
  t239 = (v13254 ^ v13232)
  t240 = (v13261 * v13208)
  t241 = concat(0x0, ((((~(v11871) & ~(v11875)) == 1) ? 0x1 : 0x0) & ((v13193 == 1) ? 0x1 : 0x0)))
  t242 = (v13268 ^ v13003)
  t243 = (v13288 ^ v13281)
  t244 = concat(0x0, ((v13295 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v13313)
  t246 = zext<?>(v13316)
  t247 = (v13339 ^ v13337)
  t248 = (v13341 * v13337)
  t249 = (v13352 >> 0x3c)
  t250 = (v13361 >> 0x20)
  t251 = (v13363 >> (zext<64>(extract<7:0>(v13354)) & 0x3f))
  t252 = (v13370 ^ v13348)
  t253 = (v13377 * v13337)
  t254 = (v13384 ^ v13003)
  t255 = (v13414 - v13406)
  t256 = (v13424 + v13416)
  t257 = (v13426 * v13324)
  t258 = (v13434 + v13406)
  t259 = zext<?>(v13663)
  t260 = concat(extract<63:8>(v13664), (extract<7:0>(v13162) & (((~(v11960) & ~(v11964)) == 1) ? 0x1 : 0x0)))
  t261 = (v13675 - v13438)
  t262 = zext<?>(v13686)
  t263 = (v13677 * v13687)
  t264 = (v13900 - v13438)
  t265 = (v13902 - v13700)
  t266 = (v13960 + v13910)
  t267 = zext<?>(v14119)
  t268 = concat(extract<63:8>(v14120), (extract<7:0>(v13162) & (((~(v12039) & ~(v12043)) == 1) ? 0x1 : 0x0)))
  t269 = (v14131 + v13438)
  t270 = (v14141 - v14133)
  t271 = zext<?>(v14152)
  t272 = (v14143 * v14153)
  t273 = (v14321 - v13438)
  t274 = (v14328 - v13700)
  t275 = (v14344 - v14166)
  t276 = (v14360 + v14352)
  t277 = (v14133 + v12729)
  t278 = (v14370 + v14166)
  t279 = (v14386 + v14378)
  t280 = zext<?>(v14423)
  t281 = zext<?>(v14426)
  t282 = (v14427 + v14427)
  t283 = (v14421 + v14442)
  t284 = (v14444 - v14434)
  t285 = (v13167 | v13317)
  t286 = (v14456 * v14474)
  t287 = (v14480 * v14476)
  t288 = (v14446 & v14486)
  t289 = (v14495 >> 0x21)
  t290 = (v14504 >> 0x20)
  t291 = zext<?>(v14513)
  t292 = zext<?>(v14529)
  t293 = (v14448 & v14486)
  t294 = zext<?>(v14553)
  t295 = zext<?>(v14562)
  t296 = (v14563 << 0x21)
  t297 = (v14571 | v14538)
  t298 = (v14585 * v14476)
  t299 = (v14591 - v14474)
  t300 = (v14601 * v14578)
  t301 = (v14603 + v14593)
  t302 = (v14615 ^ v14617)
  t303 = (v14619 + v14593)
  t304 = (v14593 + v14578)
  t305 = (v14634 * v14642)
  t306 = (v14607 - v14644)
  t307 = (v14626 - v14644)
  t308 = (v14678 + v14670)
  t309 = (v14482 + v14474)
  t310 = (v14587 - v14644)
  t311 = (v14688 + v14644)
  t312 = (v14680 * v14728)
  t313 = (v14712 - v14730)
  t314 = (v14720 + v14730)
  t315 = concat(extract<63:8>(v14476), (extract<7:0>(v13143) ^ 0x1))
  t316 = zext<?>(v14803)
  t317 = concat(0x0, ((v11939 == 1) ? 0x1 : 0x0))
  t318 = concat(extract<63:8>(v14804), ((extract<7:0>(v13143) ^ 0x1) | ((v11939 == 1) ? 0x1 : 0x0)))
  t319 = concat(extract<63:8>(v14644), 0x1)
  t320 = (v14834 * v14826)
  t321 = (v14840 - v14836)
  t322 = (v14826 - v14836)
  t323 = (v14856 * v14642)
  t324 = (v14848 + v14872)
  t325 = (v14864 - v14872)
  t326 = (v14884 * v14896)
  t327 = (v14903 + v14876)
  t328 = concat(extract<63:8>(v14644), (0x1 | ((v11939 == 1) ? 0x1 : 0x0)))
  t329 = concat(extract<63:8>(v14644), ((0x1 | ((v11939 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v13143) ^ 0x1) | ((v11939 == 1) ? 0x1 : 0x0))))
  t330 = zext<?>(v14932)
  t331 = (v14933 | v14794)
  t332 = (v14786 * v14935)
  t333 = -(v12924)
  t334 = concat(extract<63:8>(v14959), ((v11848 == 1) ? 0x1 : 0x0))
  t335 = concat(extract<63:8>(v14476), ((extract<7:0>(v13143) ^ 0x1) | ((v11848 == 1) ? 0x1 : 0x0)))
  t336 = (v14992 | v13188)
  t337 = concat(extract<63:8>(v14765), ((v14999 == 0) ? 0x1 : 0x0))
  t338 = (v15051 ^ v12076)
  t339 = (v15070 + v15062)
  t340 = (v15080 * v15082)
  t341 = (v15090 * v15082)
  t342 = (v15125 * v15112)
  t343 = concat(extract<63:8>(v14765), (((v14999 == 0) ? 0x1 : 0x0) | ((v11848 == 1) ? 0x1 : 0x0)))
  t344 = concat(extract<63:8>(v14765), ((((v14999 == 0) ? 0x1 : 0x0) | ((v11848 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v13143) ^ 0x1) | ((v11848 == 1) ? 0x1 : 0x0))))
  t345 = -(v15133)
  t346 = (v15151 * v14953)
  t347 = (v15159 | v15110)
  t348 = zext<?>(v15182)
  t349 = (v15172 | v15183)
  t350 = (v14971 * v15185)
  t351 = (v15192 + v12924)
  t352 = (v15161 + v15229)
  t353 = -(v15258)
  t354 = (v15260 * v15185)
  t355 = (v15268 + v15258)
  t356 = (v15295 * v14935)
  t357 = -(v15315)
  t358 = (v15317 * v15185)
  t359 = (v15325 + v15315)
  t360 = (v15361 - v15363)
  t361 = (v15373 + v15365)
  t362 = (v15375 + v13882)
  t363 = (v15411 + v15403)
  t364 = (v15413 * v15421)
  t365 = (v15423 + v15395)
  t366 = (v15446 ^ v12076)
  t367 = (v15455 + v15448)
  t368 = (v15476 + v13388)
  t369 = (v15478 * v13317)
  t370 = (v15359 + v15490)
  t371 = (v15500 + v15492)
  t372 = (v15502 + v15486)
  t373 = (v15098 + v15529)
  t374 = (v15533 * v15110)
  t375 = (v15531 - v15535)
  t376 = (v15547 + v15539)
  t377 = (v15569 + v15561)
  t378 = (v15571 * v15421)
  t379 = (v15561 - v15579)
  t380 = (v15583 + v15529)
  t381 = (v15084 + v15490)
  t382 = (v15603 + v15535)
  t383 = (v15619 + v15579)
  t384 = (v15643 + v15635)
  t385 = (v15645 + v14402)
  t386 = extract<63:56>(v2048)
  t387 = extract<55:48>(v2048)
  t388 = extract<47:40>(v2048)
  t389 = extract<39:32>(v2048)
  t390 = extract<31:24>(v2048)
  t391 = extract<23:16>(v2048)
  t392 = extract<15:8>(v2048)
  t393 = extract<63:56>(v2050)
  t394 = extract<55:48>(v2050)
  t395 = extract<47:40>(v2050)
  t396 = extract<39:32>(v2050)
  t397 = extract<31:24>(v2050)
  t398 = extract<23:16>(v2050)
  t399 = extract<15:8>(v2050)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2058)
  t408 = extract<55:48>(v2058)
  t409 = extract<47:40>(v2058)
  t410 = extract<39:32>(v2058)
  t411 = extract<31:24>(v2058)
  t412 = extract<23:16>(v2058)
  t413 = extract<15:8>(v2058)
  t414 = extract<63:56>(v2056)
  t415 = extract<55:48>(v2056)
  t416 = extract<47:40>(v2056)
  t417 = extract<39:32>(v2056)
  t418 = extract<31:24>(v2056)
  t419 = extract<23:16>(v2056)
  t420 = extract<15:8>(v2056)
  t421 = extract<63:56>(v2051)
  t422 = extract<55:48>(v2051)
  t423 = extract<47:40>(v2051)
  t424 = extract<39:32>(v2051)
  t425 = extract<31:24>(v2051)
  t426 = extract<23:16>(v2051)
  t427 = extract<15:8>(v2051)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2055)
  t436 = extract<55:48>(v2055)
  t437 = extract<47:40>(v2055)
  t438 = extract<39:32>(v2055)
  t439 = extract<31:24>(v2055)
  t440 = extract<23:16>(v2055)
  t441 = extract<15:8>(v2055)
  t442 = extract<63:56>(v2057)
  t443 = extract<55:48>(v2057)
  t444 = extract<47:40>(v2057)
  t445 = extract<39:32>(v2057)
  t446 = extract<31:24>(v2057)
  t447 = extract<23:16>(v2057)
  t448 = extract<15:8>(v2057)
  t449 = extract<63:56>(v2403)
  t450 = extract<55:48>(v2403)
  t451 = extract<47:40>(v2403)
  t452 = extract<39:32>(v2403)
  t453 = extract<31:24>(v2403)
  t454 = extract<23:16>(v2403)
  t455 = extract<15:8>(v2403)
  t456 = extract<63:56>(v2059)
  t457 = extract<55:48>(v2059)
  t458 = extract<47:40>(v2059)
  t459 = extract<39:32>(v2059)
  t460 = extract<31:24>(v2059)
  t461 = extract<23:16>(v2059)
  t462 = extract<15:8>(v2059)
  t463 = extract<63:56>(v2049)
  t464 = extract<55:48>(v2049)
  t465 = extract<47:40>(v2049)
  t466 = extract<39:32>(v2049)
  t467 = extract<31:24>(v2049)
  t468 = extract<23:16>(v2049)
  t469 = extract<15:8>(v2049)
  t470 = extract<63:56>(v3802)
  t471 = extract<55:48>(v3802)
  t472 = extract<47:40>(v3802)
  t473 = extract<39:32>(v3802)
  t474 = extract<31:24>(v3802)
  t475 = extract<23:16>(v3802)
  t476 = extract<15:8>(v3802)
  t477 = extract<63:56>(v3815)
  t478 = extract<55:48>(v3815)
  t479 = extract<47:40>(v3815)
  t480 = extract<39:32>(v3815)
  t481 = extract<31:24>(v3815)
  t482 = extract<23:16>(v3815)
  t483 = extract<15:8>(v3815)
  t484 = extract<63:56>(v3841)
  t485 = extract<55:48>(v3841)
  t486 = extract<47:40>(v3841)
  t487 = extract<39:32>(v3841)
  t488 = extract<31:24>(v3841)
  t489 = extract<23:16>(v3841)
  t490 = extract<15:8>(v3841)
  t491 = extract<63:56>(v3854)
  t492 = extract<55:48>(v3854)
  t493 = extract<47:40>(v3854)
  t494 = extract<39:32>(v3854)
  t495 = extract<31:24>(v3854)
  t496 = extract<23:16>(v3854)
  t497 = extract<15:8>(v3854)
  t498 = extract<63:56>(v3867)
  t499 = extract<55:48>(v3867)
  t500 = extract<47:40>(v3867)
  t501 = extract<39:32>(v3867)
  t502 = extract<31:24>(v3867)
  t503 = extract<23:16>(v3867)
  t504 = extract<15:8>(v3867)
  t505 = extract<63:56>(v3880)
  t506 = extract<55:48>(v3880)
  t507 = extract<47:40>(v3880)
  t508 = extract<39:32>(v3880)
  t509 = extract<31:24>(v3880)
  t510 = extract<23:16>(v3880)
  t511 = extract<15:8>(v3880)
  t512 = extract<63:56>(v4060)
  t513 = extract<55:48>(v4060)
  t514 = extract<47:40>(v4060)
  t515 = extract<39:32>(v4060)
  t516 = extract<31:24>(v4060)
  t517 = extract<23:16>(v4060)
  t518 = extract<15:8>(v4060)
  t519 = extract<63:56>(v5959)
  t520 = extract<55:48>(v5959)
  t521 = extract<47:40>(v5959)
  t522 = extract<39:32>(v5959)
  t523 = extract<31:24>(v5959)
  t524 = extract<23:16>(v5959)
  t525 = extract<15:8>(v5959)
  t526 = extract<31:0>(v5980)
  t527 = (v5982 & 0x1582418)
  t528 = (v5985 + v5985)
  t529 = extract<31:0>((v5980 + v5978))
  t530 = (v6002 & 0x3ffffff)
  t531 = -(v5993)
  t532 = extract<31:0>((v5980 + v6016))
  t533 = (v6024 + 0x1582418)
  t534 = (v6027 & 0x3ffffff)
  t535 = (extract<31:0>(v6055) & 0xc5dcb2)
  t536 = (v6007 - 0x1582418)
  t537 = (v6036 - v6007)
  t538 = (extract<31:0>(v6046) + extract<31:0>(v6085))
  t539 = extract<31:0>((v6105 + v6113))
  t540 = (v6115 & 0x3ffffff)
  t541 = (v6115 - v6062)
  t542 = (v6128 - extract<31:0>(v6102))
  t543 = (0x3ffffff & v6137)
  t544 = (extract<31:0>(v6177) & 0xa0f)
  t545 = (v6120 - 0x262ee59)
  t546 = (v6104 & 0x3ffffff)
  t547 = (extract<31:0>(v6223) & extract<31:0>(v6085))
  t548 = (v6225 | extract<31:0>(v6207))
  t549 = (v6146 - v6120)
  t550 = extract<63:56>(v6282)
  t551 = extract<55:48>(v6282)
  t552 = extract<47:40>(v6282)
  t553 = extract<39:32>(v6282)
  t554 = extract<31:24>(v6282)
  t555 = extract<23:16>(v6282)
  t556 = extract<15:8>(v6282)
  t557 = (v6062 | extract<31:0>(v6102))
  t558 = (extract<31:0>(v6312) & extract<31:0>(v6102))
  t559 = (v6314 | extract<31:0>(v6295))
  t560 = (v6322 + v6184)
  t561 = (v6233 + extract<31:0>(v6170))
  t562 = (v6339 - v6330)
  t563 = (v6348 + 0x507)
  t564 = extract<63:56>(v6403)
  t565 = extract<55:48>(v6403)
  t566 = extract<47:40>(v6403)
  t567 = extract<39:32>(v6403)
  t568 = extract<31:24>(v6403)
  t569 = extract<23:16>(v6403)
  t570 = extract<15:8>(v6403)
  t571 = extract<63:56>(v6701)
  t572 = extract<55:48>(v6701)
  t573 = extract<47:40>(v6701)
  t574 = extract<39:32>(v6701)
  t575 = extract<31:24>(v6701)
  t576 = extract<23:16>(v6701)
  t577 = extract<15:8>(v6701)
  t578 = extract<63:56>(v7052)
  t579 = extract<55:48>(v7052)
  t580 = extract<47:40>(v7052)
  t581 = extract<39:32>(v7052)
  t582 = extract<31:24>(v7052)
  t583 = extract<23:16>(v7052)
  t584 = extract<15:8>(v7052)
  t585 = extract<63:56>(v7735)
  t586 = extract<55:48>(v7735)
  t587 = extract<47:40>(v7735)
  t588 = extract<39:32>(v7735)
  t589 = extract<31:24>(v7735)
  t590 = extract<23:16>(v7735)
  t591 = extract<15:8>(v7735)
  t592 = extract<63:56>(v7611)
  t593 = extract<55:48>(v7611)
  t594 = extract<47:40>(v7611)
  t595 = extract<39:32>(v7611)
  t596 = extract<31:24>(v7611)
  t597 = extract<23:16>(v7611)
  t598 = extract<15:8>(v7611)
  t599 = extract<63:56>(v8005)
  t600 = extract<55:48>(v8005)
  t601 = extract<47:40>(v8005)
  t602 = extract<39:32>(v8005)
  t603 = extract<31:24>(v8005)
  t604 = extract<23:16>(v8005)
  t605 = extract<15:8>(v8005)
  t606 = extract<63:56>(v8018)
  t607 = extract<55:48>(v8018)
  t608 = extract<47:40>(v8018)
  t609 = extract<39:32>(v8018)
  t610 = extract<31:24>(v8018)
  t611 = extract<23:16>(v8018)
  t612 = extract<15:8>(v8018)
  t613 = extract<63:56>(v8031)
  t614 = extract<55:48>(v8031)
  t615 = extract<47:40>(v8031)
  t616 = extract<39:32>(v8031)
  t617 = extract<31:24>(v8031)
  t618 = extract<23:16>(v8031)
  t619 = extract<15:8>(v8031)
  t620 = extract<63:56>(v8057)
  t621 = extract<55:48>(v8057)
  t622 = extract<47:40>(v8057)
  t623 = extract<39:32>(v8057)
  t624 = extract<31:24>(v8057)
  t625 = extract<23:16>(v8057)
  t626 = extract<15:8>(v8057)
  t627 = extract<63:56>(v8070)
  t628 = extract<55:48>(v8070)
  t629 = extract<47:40>(v8070)
  t630 = extract<39:32>(v8070)
  t631 = extract<31:24>(v8070)
  t632 = extract<23:16>(v8070)
  t633 = extract<15:8>(v8070)
  t634 = (v8118 - v8125)
  t635 = (extract<31:0>(v8191) & extract<31:0>(v7937))
  t636 = extract<63:56>(v9641)
  t637 = extract<55:48>(v9641)
  t638 = extract<47:40>(v9641)
  t639 = extract<39:32>(v9641)
  t640 = extract<31:24>(v9641)
  t641 = extract<23:16>(v9641)
  t642 = extract<15:8>(v9641)
  t643 = extract<31:0>(v9660)
  t644 = (v9662 & 0xadbd89be)
  t645 = (extract<31:0>(v9745) & 0x2a173f97)
  t646 = (v9727 - v9681)
  t647 = (extract<31:0>(v9736) + zext<?>(v9762))
  t648 = (v9727 - v9777)
  t649 = (v9768 - (v9752 + zext<?>(v9786)))
  t650 = (v9792 + 0x550b9fcb)
  t651 = extract<63:56>(v10239)
  t652 = extract<55:48>(v10239)
  t653 = extract<47:40>(v10239)
  t654 = extract<39:32>(v10239)
  t655 = extract<31:24>(v10239)
  t656 = extract<23:16>(v10239)
  t657 = extract<15:8>(v10239)
  t658 = extract<63:56>(v10203)
  t659 = extract<55:48>(v10203)
  t660 = extract<47:40>(v10203)
  t661 = extract<39:32>(v10203)
  t662 = extract<31:24>(v10203)
  t663 = extract<23:16>(v10203)
  t664 = extract<15:8>(v10203)
  t665 = extract<63:56>(v10153)
  t666 = extract<55:48>(v10153)
  t667 = extract<47:40>(v10153)
  t668 = extract<39:32>(v10153)
  t669 = extract<31:24>(v10153)
  t670 = extract<23:16>(v10153)
  t671 = extract<15:8>(v10153)
  t672 = extract<63:56>(v10541)
  t673 = extract<55:48>(v10541)
  t674 = extract<47:40>(v10541)
  t675 = extract<39:32>(v10541)
  t676 = extract<31:24>(v10541)
  t677 = extract<23:16>(v10541)
  t678 = extract<15:8>(v10541)
  t679 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10583, v10584, v10585, v10586, v10587, v10588, v10589, v10590)
  t680 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t681 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t682 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v10480, v10481, v10482, v10483, v10484, v10485, v10486, v10487)
  t683 = concat(v6412, v6413, v6414, v6415, v6416, v6417, v6418, v6419, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t684 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v10275, v10276, v10277, v10278, v10279, v10280, v10281, v10282)
  t685 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v10264, v10265, v10266, v10267, v10268, v10269, v10270, v10271)
  t686 = concat(v10253, v10254, v10255, v10256, v10257, v10258, v10259, v10260, v10242, v10243, v10244, v10245, v10246, v10247, v10248, v10249)
  t687 = extract<63:56>(v11745)
  t688 = extract<55:48>(v11745)
  t689 = extract<47:40>(v11745)
  t690 = extract<39:32>(v11745)
  t691 = extract<31:24>(v11745)
  t692 = extract<23:16>(v11745)
  t693 = extract<15:8>(v11745)
  t694 = extract<63:56>(v11766)
  t695 = extract<55:48>(v11766)
  t696 = extract<47:40>(v11766)
  t697 = extract<39:32>(v11766)
  t698 = extract<31:24>(v11766)
  t699 = extract<23:16>(v11766)
  t700 = extract<15:8>(v11766)
  t701 = extract<63:56>(v10903)
  t702 = extract<55:48>(v10903)
  t703 = extract<47:40>(v10903)
  t704 = extract<39:32>(v10903)
  t705 = extract<31:24>(v10903)
  t706 = extract<23:16>(v10903)
  t707 = extract<15:8>(v10903)
  t708 = (v11842 - v11844)
  t709 = ((v11848 == 1) ? 0x1 : 0x0)
  t710 = (v11842 - v11860)
  t711 = (v11842 - v11935)
  t712 = (v11842 - v11949)
  t713 = extract<63:56>(v12009)
  t714 = extract<55:48>(v12009)
  t715 = extract<47:40>(v12009)
  t716 = extract<39:32>(v12009)
  t717 = extract<31:24>(v12009)
  t718 = extract<23:16>(v12009)
  t719 = extract<15:8>(v12009)
  t720 = (v11842 - v12028)
  t721 = extract<63:56>(v12076)
  t722 = extract<55:48>(v12076)
  t723 = extract<47:40>(v12076)
  t724 = extract<39:32>(v12076)
  t725 = extract<31:24>(v12076)
  t726 = extract<23:16>(v12076)
  t727 = extract<15:8>(v12076)
  t728 = (((v11848 == 1) ? 0x1 : 0x0) | (((~(v11960) & ~(v11964)) == 1) ? 0x1 : 0x0))
  t729 = zext<?>(v12192)
  t730 = extract<63:56>(v12729)
  t731 = extract<55:48>(v12729)
  t732 = extract<47:40>(v12729)
  t733 = extract<39:32>(v12729)
  t734 = extract<31:24>(v12729)
  t735 = extract<23:16>(v12729)
  t736 = extract<15:8>(v12729)
  t737 = extract<63:56>(v12755)
  t738 = extract<55:48>(v12755)
  t739 = extract<47:40>(v12755)
  t740 = extract<39:32>(v12755)
  t741 = extract<31:24>(v12755)
  t742 = extract<23:16>(v12755)
  t743 = extract<15:8>(v12755)
  t744 = extract<63:56>(v12768)
  t745 = extract<55:48>(v12768)
  t746 = extract<47:40>(v12768)
  t747 = extract<39:32>(v12768)
  t748 = extract<31:24>(v12768)
  t749 = extract<23:16>(v12768)
  t750 = extract<15:8>(v12768)
  t751 = extract<63:56>(v12820)
  t752 = extract<55:48>(v12820)
  t753 = extract<47:40>(v12820)
  t754 = extract<39:32>(v12820)
  t755 = extract<31:24>(v12820)
  t756 = extract<23:16>(v12820)
  t757 = extract<15:8>(v12820)
  t758 = extract<63:56>(v12129)
  t759 = extract<55:48>(v12129)
  t760 = extract<47:40>(v12129)
  t761 = extract<39:32>(v12129)
  t762 = extract<31:24>(v12129)
  t763 = extract<23:16>(v12129)
  t764 = extract<15:8>(v12129)
  t765 = extract<63:56>(v12894)
  t766 = extract<55:48>(v12894)
  t767 = extract<47:40>(v12894)
  t768 = extract<39:32>(v12894)
  t769 = extract<31:24>(v12894)
  t770 = extract<23:16>(v12894)
  t771 = extract<15:8>(v12894)
  t772 = extract<63:56>(v12909)
  t773 = extract<55:48>(v12909)
  t774 = extract<47:40>(v12909)
  t775 = extract<39:32>(v12909)
  t776 = extract<31:24>(v12909)
  t777 = extract<23:16>(v12909)
  t778 = extract<15:8>(v12909)
  t779 = extract<63:56>(v12924)
  t780 = extract<55:48>(v12924)
  t781 = extract<47:40>(v12924)
  t782 = extract<39:32>(v12924)
  t783 = extract<31:24>(v12924)
  t784 = extract<23:16>(v12924)
  t785 = extract<15:8>(v12924)
  t786 = extract<31:0>(v13143)
  t787 = (v13159 & extract<31:0>(v13164))
  t788 = extract<63:56>(v13188)
  t789 = extract<55:48>(v13188)
  t790 = extract<47:40>(v13188)
  t791 = extract<39:32>(v13188)
  t792 = extract<31:24>(v13188)
  t793 = extract<23:16>(v13188)
  t794 = extract<15:8>(v13188)
  t795 = extract<63:56>(v13069)
  t796 = extract<55:48>(v13069)
  t797 = extract<47:40>(v13069)
  t798 = extract<39:32>(v13069)
  t799 = extract<31:24>(v13069)
  t800 = extract<23:16>(v13069)
  t801 = extract<15:8>(v13069)
  t802 = extract<63:56>(v13290)
  t803 = extract<55:48>(v13290)
  t804 = extract<47:40>(v13290)
  t805 = extract<39:32>(v13290)
  t806 = extract<31:24>(v13290)
  t807 = extract<23:16>(v13290)
  t808 = extract<15:8>(v13290)
  t809 = ((((~(v11871) & ~(v11875)) == 1) ? 0x1 : 0x0) & ((v13193 == 1) ? 0x1 : 0x0))
  t810 = zext<?>(v13312)
  t811 = (extract<31:0>(v13310) & v13313)
  t812 = extract<63:56>(v13317)
  t813 = extract<55:48>(v13317)
  t814 = extract<47:40>(v13317)
  t815 = extract<39:32>(v13317)
  t816 = extract<31:24>(v13316)
  t817 = extract<23:16>(v13316)
  t818 = extract<15:8>(v13316)
  t819 = extract<63:56>(v13388)
  t820 = extract<55:48>(v13388)
  t821 = extract<47:40>(v13388)
  t822 = extract<39:32>(v13388)
  t823 = extract<31:24>(v13388)
  t824 = extract<23:16>(v13388)
  t825 = extract<15:8>(v13388)
  t826 = extract<31:0>(v13162)
  t827 = (extract<7:0>(v13162) & (((~(v11960) & ~(v11964)) == 1) ? 0x1 : 0x0))
  t828 = zext<?>(v13685)
  t829 = extract<63:56>(v13687)
  t830 = extract<55:48>(v13687)
  t831 = extract<47:40>(v13687)
  t832 = extract<39:32>(v13687)
  t833 = extract<31:24>(v13686)
  t834 = extract<23:16>(v13686)
  t835 = extract<15:8>(v13686)
  t836 = (extract<7:0>(v13162) & (((~(v12039) & ~(v12043)) == 1) ? 0x1 : 0x0))
  t837 = zext<?>(v14151)
  t838 = extract<63:56>(v14153)
  t839 = extract<55:48>(v14153)
  t840 = extract<47:40>(v14153)
  t841 = extract<39:32>(v14153)
  t842 = extract<31:24>(v14152)
  t843 = extract<23:16>(v14152)
  t844 = extract<15:8>(v14152)
  t845 = extract<63:56>(v14402)
  t846 = extract<55:48>(v14402)
  t847 = extract<47:40>(v14402)
  t848 = extract<39:32>(v14402)
  t849 = extract<31:24>(v14402)
  t850 = extract<23:16>(v14402)
  t851 = extract<15:8>(v14402)
  t852 = extract<31:0>(v14421)
  t853 = (v14423 & 0xadbd89be)
  t854 = extract<63:56>(v14456)
  t855 = extract<55:48>(v14456)
  t856 = extract<47:40>(v14456)
  t857 = extract<39:32>(v14456)
  t858 = extract<31:24>(v14456)
  t859 = extract<23:16>(v14456)
  t860 = extract<15:8>(v14456)
  t861 = (extract<31:0>(v14506) & 0x2a173f97)
  t862 = (v14488 - v14442)
  t863 = (extract<31:0>(v14497) + zext<?>(v14523))
  t864 = (v14488 - v14538)
  t865 = (v14529 - (v14513 + zext<?>(v14547)))
  t866 = (v14553 + 0x550b9fcb)
  t867 = extract<31:0>(v14801)
  t868 = ((0x1 | ((v11939 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v13143) ^ 0x1) | ((v11939 == 1) ? 0x1 : 0x0)))
  t869 = zext<?>(v14931)
  t870 = extract<63:56>(v14935)
  t871 = extract<55:48>(v14935)
  t872 = extract<47:40>(v14935)
  t873 = extract<39:32>(v14935)
  t874 = extract<31:24>(v14935)
  t875 = extract<23:16>(v14935)
  t876 = extract<15:8>(v14935)
  t877 = extract<63:56>(v15003)
  t878 = extract<55:48>(v15003)
  t879 = extract<47:40>(v15003)
  t880 = extract<39:32>(v15003)
  t881 = extract<31:24>(v15003)
  t882 = extract<23:16>(v15003)
  t883 = extract<15:8>(v15003)
  t884 = extract<63:56>(v14765)
  t885 = extract<55:48>(v14765)
  t886 = extract<47:40>(v14765)
  t887 = extract<39:32>(v14765)
  t888 = extract<31:24>(v14765)
  t889 = extract<23:16>(v14765)
  t890 = extract<15:8>(v14765)
  t891 = extract<63:56>(v14967)
  t892 = extract<55:48>(v14967)
  t893 = extract<47:40>(v14967)
  t894 = extract<39:32>(v14967)
  t895 = extract<31:24>(v14967)
  t896 = extract<23:16>(v14967)
  t897 = extract<15:8>(v14967)
  t898 = extract<63:56>(v14915)
  t899 = extract<55:48>(v14915)
  t900 = extract<47:40>(v14915)
  t901 = extract<39:32>(v14915)
  t902 = extract<31:24>(v14915)
  t903 = extract<23:16>(v14915)
  t904 = extract<15:8>(v14915)
  t905 = ((((v14999 == 0) ? 0x1 : 0x0) | ((v11848 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v13143) ^ 0x1) | ((v11848 == 1) ? 0x1 : 0x0)))
  t906 = zext<?>(v15181)
  t907 = extract<63:56>(v15196)
  t908 = extract<55:48>(v15196)
  t909 = extract<47:40>(v15196)
  t910 = extract<39:32>(v15196)
  t911 = extract<31:24>(v15196)
  t912 = extract<23:16>(v15196)
  t913 = extract<15:8>(v15196)
  t914 = extract<63:56>(v15237)
  t915 = extract<55:48>(v15237)
  t916 = extract<47:40>(v15237)
  t917 = extract<39:32>(v15237)
  t918 = extract<31:24>(v15237)
  t919 = extract<23:16>(v15237)
  t920 = extract<15:8>(v15237)
  t921 = extract<63:56>(v15272)
  t922 = extract<55:48>(v15272)
  t923 = extract<47:40>(v15272)
  t924 = extract<39:32>(v15272)
  t925 = extract<31:24>(v15272)
  t926 = extract<23:16>(v15272)
  t927 = extract<15:8>(v15272)
  t928 = extract<63:56>(v15329)
  t929 = extract<55:48>(v15329)
  t930 = extract<47:40>(v15329)
  t931 = extract<39:32>(v15329)
  t932 = extract<31:24>(v15329)
  t933 = extract<23:16>(v15329)
  t934 = extract<15:8>(v15329)
  t935 = extract<63:56>(v15307)
  t936 = extract<55:48>(v15307)
  t937 = extract<47:40>(v15307)
  t938 = extract<39:32>(v15307)
  t939 = extract<31:24>(v15307)
  t940 = extract<23:16>(v15307)
  t941 = extract<15:8>(v15307)
  t942 = extract<63:56>(v15427)
  t943 = extract<55:48>(v15427)
  t944 = extract<47:40>(v15427)
  t945 = extract<39:32>(v15427)
  t946 = extract<31:24>(v15427)
  t947 = extract<23:16>(v15427)
  t948 = extract<15:8>(v15427)
  t949 = extract<63:56>(v15457)
  t950 = extract<55:48>(v15457)
  t951 = extract<47:40>(v15457)
  t952 = extract<39:32>(v15457)
  t953 = extract<31:24>(v15457)
  t954 = extract<23:16>(v15457)
  t955 = extract<15:8>(v15457)
  t956 = extract<63:56>(v15510)
  t957 = extract<55:48>(v15510)
  t958 = extract<47:40>(v15510)
  t959 = extract<39:32>(v15510)
  t960 = extract<31:24>(v15510)
  t961 = extract<23:16>(v15510)
  t962 = extract<15:8>(v15510)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142303cf0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f37aa2: mov rbp, rsp
    rbp = v2770;

    // 0x141f37aac: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141f37ab4: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141f37abc: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141f37ae7: mov r11, rcx
    r11 = v2829;

    // 0x141f37b05: mov rdi, rax
    rdi = v2866;

    // 0x141f37b16: mov rdx, rax
    rdx = v2888;

    // 0x141f37b4b: add rbx, rsi
    rbx = v2951;

    // 0x141f37b58: mov rsi, r10
    rsi = v2794;

    // 0x141f37b5b: xor rsi, rdx
    rsi = v2967;

    // 0x141f37b62: mov rcx, rsi
    rcx = v2978;

    // 0x141f37b69: mov r14, rsi
    r14 = v2978;

    // 0x141f37b7d: mov r8, r10
    r8 = v2794;

    // 0x141f37b80: xor r8, rdi
    r8 = v3007;

    // 0x141f37b87: mov rcx, r8
    rcx = v3018;

    // 0x141f37b8e: mov r9, r8
    r9 = v3018;

    // 0x141f37bc0: mov rdi, r10
    rdi = v2794;

    // 0x141f37bc3: xor rdi, rdx
    rdi = v3085;

    // 0x141f37bca: mov rcx, rdi
    rcx = v3096;

    // 0x141f37bd1: mov r8, rdi
    r8 = v3096;

    // 0x141f37c0c: mov rdi, r10
    rdi = v2794;

    // 0x141f37c0f: mov r9, r10
    r9 = v2794;

    // 0x141f37c16: xor rdi, rsi
    rdi = v3183;

    // 0x141f37c1d: mov rcx, rdi
    rcx = v3207;

    // 0x141f37c24: mov r8, rdi
    r8 = v3207;

    // 0x141f37c4b: mov r10, rsi
    r10 = v3271;

    // 0x141f37c5c: mov r9, r14
    r9 = v3275;

    // 0x141f37c5f: xor r9, rsi
    r9 = v3277;

    // 0x141f37c66: mov rcx, r9
    rcx = v3288;

    // 0x141f37c6d: mov rdi, r9
    rdi = v3288;

    // 0x141f37c7a: mov r13, r10
    r13 = v3317;

    // 0x141f37c92: mov rsi, r14
    rsi = v3275;

    // 0x141f37c95: xor rsi, rdx
    rsi = v3348;

    // 0x141f37c9c: mov rcx, rsi
    rcx = v3359;

    // 0x141f37ca3: mov r9, rsi
    r9 = v3359;

    // 0x141f37cce: mov r9, r14
    r9 = v3275;

    // 0x141f37cd1: xor r9, rdx
    r9 = v3415;

    // 0x141f37cd8: mov rcx, r9
    rcx = v3426;

    // 0x141f37cdf: mov r11, r9
    r11 = v3426;

    // 0x141f37d06: or rcx, rsi
    rcx = v3408;

    // 0x141f37d16: mov r9, r14
    r9 = v3275;

    // 0x141f37d19: xor r9, rsi
    r9 = v3509;

    // 0x141f37d20: mov rcx, r9
    rcx = v3520;

    // 0x141f37d27: mov r11, r9
    r11 = v3520;

    // 0x141f37d4e: mov r10, rsi
    r10 = v3584;

    // 0x141f37d5b: mov r11, r14
    r11 = v3275;

    // 0x141f37d5e: xor r11, r9
    r11 = v3588;

    // 0x141f37d65: mov rcx, r11
    rcx = v3599;

    // 0x141f37d6c: mov rsi, r11
    rsi = v3599;

    // 0x141f37d91: mov r9, r14
    r9 = v3275;

    // 0x141f37d94: xor r9, rdx
    r9 = v3657;

    // 0x141f37d9b: mov rcx, r9
    rcx = v3668;

    // 0x141f37da2: mov r11, r9
    r11 = v3668;

    // 0x141f37e06: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f37e11: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f37e1a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141f37e26: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141f37e35: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141f37e44: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141f37e53: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141f37e62: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141f37e71: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f37e8b: mov rdx, r9
    rdx = v3897;

    // 0x141f37e8e: xor rdx, r8
    rdx = v3899;

    // 0x141f37e95: mov rcx, rdx
    rcx = v3910;

    // 0x141f37ea3: mov r12, rdx
    r12 = v3910;

    // 0x141f37eb7: mov rbx, r9
    rbx = v3897;

    // 0x141f37eba: xor rbx, rsi
    rbx = v3950;

    // 0x141f37ec1: mov rcx, rbx
    rcx = v3961;

    // 0x141f37ec8: mov r15, rbx
    r15 = v3961;

    // 0x141f37eee: add rdi, rcx
    rdi = v3743;

    // 0x141f37ef1: imul rdi, r10
    rdi = v4018;

    // 0x141f37f06: add rax, rcx
    rax = t1;

    // 0x141f37f33: mov rsi, r9
    rsi = v3897;

    // 0x141f37f36: xor rsi, rdx
    rsi = v4115;

    // 0x141f37f3d: mov rcx, rsi
    rcx = v4126;

    // 0x141f37f44: mov rbx, rsi
    rbx = v4126;

    // 0x141f37f82: mov rdx, r9
    rdx = v3897;

    // 0x141f37f85: xor rdx, rax
    rdx = v4211;

    // 0x141f37f8c: mov rcx, rdx
    rcx = v4222;

    // 0x141f37f93: mov rsi, rdx
    rsi = v4222;

    // 0x141f37fc6: mov rcx, r9
    rcx = v3897;

    // 0x141f37fe3: mov rbx, r10
    rbx = v4342;

    // 0x141f37fe6: xor rbx, rsi
    rbx = v4344;

    // 0x141f37fed: mov rcx, rbx
    rcx = v4355;

    // 0x141f37ff4: mov rax, rbx
    rax = v4355;

    // 0x141f3800f: mov rbx, r10
    rbx = v4342;

    // 0x141f38012: xor rbx, rsi
    rbx = v4395;

    // 0x141f38019: mov rcx, rbx
    rcx = v4406;

    // 0x141f38020: mov r15, rbx
    r15 = v4406;

    // 0x141f38058: mov rdx, r10
    rdx = v4342;

    // 0x141f3805b: xor rdx, r15
    rdx = v4487;

    // 0x141f38062: mov rcx, rdx
    rcx = v4498;

    // 0x141f38069: mov r13, rdx
    r13 = v4498;

    // 0x141f38094: mov r9, r10
    r9 = v4342;

    // 0x141f38097: xor r9, r15
    r9 = v4554;

    // 0x141f3809e: mov rcx, r9
    rcx = v4565;

    // 0x141f380a5: mov r13, r9
    r13 = v4565;

    // 0x141f380e1: imul rcx, qword ptr [rbp - 0x40]
    rcx = v3770;

    // 0x141f38104: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2796;

    // 0x141f38129: mov r9, qword ptr [rbp - 0x50]
    r9 = v2794;

    // 0x141f3812d: xor r9, rdx
    r9 = v4723;

    // 0x141f38134: mov rcx, r9
    rcx = v4734;

    // 0x141f3813b: mov r11, r9
    r11 = v4734;

    // 0x141f38152: xor r14, r9
    r14 = v4770;

    // 0x141f38159: mov rcx, r14
    rcx = v4779;

    // 0x141f38160: mov rdi, r14
    rdi = v4779;

    // 0x141f38197: mov rcx, rdi
    rcx = v4841;

    // 0x141f3819a: sub rcx, r8
    rcx = v4873;

    // 0x141f381b4: xor r10, rdx
    r10 = v4893;

    // 0x141f381bb: mov rcx, r10
    rcx = v4902;

    // 0x141f381c2: mov r9, r10
    r9 = v4902;

    // 0x141f381d6: imul rdi, qword ptr [rbp - 0x88]
    rdi = v4885;

    // 0x141f381de: add rdi, r8
    rdi = v4949;

    // 0x141f381f3: mov r9, qword ptr [rbp - 0x30]
    r9 = v2829;

    // 0x141f38202: add rdx, rdi
    rdx = v4953;

    // 0x141f3820f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2794;

    // 0x141f38213: mov rdi, rsi
    rdi = v5015;

    // 0x141f38216: xor rdi, rax
    rdi = v5013;

    // 0x141f3821d: mov rcx, rdi
    rcx = v5026;

    // 0x141f38224: mov r14, rdi
    r14 = v5026;

    // 0x141f3823b: mov r8, rsi
    r8 = v5015;

    // 0x141f3823e: mov r11, rsi
    r11 = v5015;

    // 0x141f38241: xor r8, rdi
    r8 = v5062;

    // 0x141f38248: mov rcx, r8
    rcx = v5075;

    // 0x141f3824f: mov r10, r8
    r10 = v5075;

    // 0x141f38264: mov rdi, r9
    rdi = v4981;

    // 0x141f38282: mov rbx, r8
    rbx = v5134;

    // 0x141f382ab: mov r9, r11
    r9 = v5066;

    // 0x141f382ae: mov rax, r11
    rax = v5066;

    // 0x141f382b1: xor rax, r10
    rax = v5193;

    // 0x141f382b8: mov rcx, rax
    rcx = v5206;

    // 0x141f382bf: mov r11, rax
    r11 = v5206;

    // 0x141f382f5: mov r11, r9
    r11 = v5195;

    // 0x141f382f8: xor r11, r10
    r11 = v5275;

    // 0x141f382ff: mov rcx, r11
    rcx = v5286;

    // 0x141f38306: mov r15, r11
    r15 = v5286;

    // 0x141f3833c: mov r14, qword ptr [rbp - 0x48]
    r14 = v4102;

    // 0x141f3834d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3897;

    // 0x141f38351: mov rsi, r9
    rsi = v5394;

    // 0x141f38354: xor rsi, rax
    rsi = v5392;

    // 0x141f3835b: mov rcx, rsi
    rcx = v5405;

    // 0x141f38362: mov r11, rsi
    r11 = v5405;

    // 0x141f38379: sub r11, rbx
    r11 = v5452;

    // 0x141f3838d: sub r8, rbx
    r8 = v5134;

    // 0x141f38397: add rdx, rbx
    rdx = v5493;

    // 0x141f3839a: mov rcx, r14
    rcx = v5385;

    // 0x141f3839d: mov r11, qword ptr [rbp - 0x18]
    r11 = v5142;

    // 0x141f383a8: mov r14, rcx
    r14 = v5513;

    // 0x141f383af: sub r8, rax
    r8 = v5485;

    // 0x141f383b2: add rdx, rax
    rdx = v5501;

    // 0x141f383ca: mov rdi, rcx
    rdi = v5563;

    // 0x141f383cd: add rax, r8
    rax = v5555;

    // 0x141f383de: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2796;

    // 0x141f38407: or r8, rcx
    r8 = v5637;

    // 0x141f3840a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4041;

    // 0x141f3841c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4060;

    // 0x141f38423: sub rdx, rax
    rdx = v5668;

    // 0x141f38430: add rdx, rcx
    rdx = t2;

    // 0x141f38433: mov rsi, r11
    rsi = v5511;

    // 0x141f38436: mov r15, r11
    r15 = v5511;

    // 0x141f3843d: sub r8, rax
    r8 = v5656;

    // 0x141f38440: sub r8, rsi
    r8 = v5696;

    // 0x141f38455: add rcx, qword ptr [rbp - 0xc0]
    rcx = v4026;

    // 0x141f3845c: add rcx, rax
    rcx = v5726;

    // 0x141f3845f: sub rdx, rsi
    rdx = v5680;

    // 0x141f38462: add rcx, rsi
    rcx = v5734;

    // 0x141f38469: sub rdx, r8
    rdx = v5742;

    // 0x141f3846c: add rcx, r8
    rcx = v5750;

    // 0x141f3847c: mov r11, rdi
    r11 = v5569;

    // 0x141f38487: add r8, rdx
    r8 = v5780;

    // 0x141f3848a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3802;

    // 0x141f3848e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3867;

    // 0x141f38495: sub rdx, rdi
    rdx = t3;

    // 0x141f384df: or rsi, r11
    rsi = v5939;

    // 0x141f384e2: mov rax, rdx
    rax = v5817;

    // 0x141f384e5: imul rax, rsi
    rax = v5953;

    // 0x141f384e9: add rax, rdi
    rax = t4;

    // 0x141f384f5: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3815;

    // 0x141f384fc: mov eax, r9d
    rax = t5;

    // 0x141f384ff: and eax, edx
    rax = t6;

    // 0x141f38501: add eax, eax
    rax = t7;

    // 0x141f38503: lea r15d, [r9 + rdx]
    r15 = t8;

    // 0x141f3850c: and r15d, ebx
    r15 = t9;

    // 0x141f3850f: neg eax
    rax = t10;

    // 0x141f38511: lea edi, [r9 + rax]
    rdi = t11;

    // 0x141f38515: add edi, 0x1582418
    rdi = t12;

    // 0x141f3851b: and edi, ebx
    rdi = t13;

    // 0x141f3851d: mov rcx, r9
    rcx = v5980;

    // 0x141f38520: shr rcx, 0x1a
    rcx = t14;

    // 0x141f38524: mov r10, r9
    r10 = v5980;

    // 0x141f38527: shr r10, 0x19
    r10 = t15;

    // 0x141f3852b: and r10d, 0xc5dcb2
    r10 = t16;

    // 0x141f38538: setb r14b
    r14 = t17;

    // 0x141f38542: seta r11b
    r11 = t18;

    // 0x141f38546: add ecx, r14d
    rcx = t19;

    // 0x141f3854f: lea r12d, [rcx + r15]
    r12 = t20;

    // 0x141f38553: mov edx, r12d
    rdx = t20;

    // 0x141f38556: and edx, ebx
    rdx = t21;

    // 0x141f38558: sub r12d, r10d
    r12 = t22;

    // 0x141f3855b: sub r12d, r11d
    r12 = t23;

    // 0x141f3855e: and ebx, r12d
    rbx = t24;

    // 0x141f38561: shl r12, 0x1a
    r12 = t25;

    // 0x141f38565: or rdi, r12
    rdi = t26;

    // 0x141f38568: mov r13, r9
    r13 = v5980;

    // 0x141f3856b: shr r13, 0x34
    r13 = t27;

    // 0x141f3856f: shr r9, 0x33
    r9 = t28;

    // 0x141f38573: and r9d, 0xa0f
    r9 = t29;

    // 0x141f3857f: setb al
    rax = t30;

    // 0x141f3858b: sete r12b
    r12 = t31;

    // 0x141f3858f: and r12d, r14d
    r12 = t32;

    // 0x141f38592: or r12d, eax
    r12 = t33;

    // 0x141f38599: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x141f385a0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5571;

    // 0x141f385ab: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5959;

    // 0x141f385b3: seta al
    rax = t34;

    // 0x141f385b8: or r10d, r11d
    r10 = t35;

    // 0x141f385bb: sete cl
    rcx = t36;

    // 0x141f385be: and ecx, r11d
    rcx = t37;

    // 0x141f385c1: or ecx, eax
    rcx = t38;

    // 0x141f385c3: add ecx, r9d
    rcx = t39;

    // 0x141f385c6: add r12d, r13d
    r12 = t40;

    // 0x141f385c9: sub r12d, ecx
    r12 = t41;

    // 0x141f385d6: and rax, rdi
    rax = t42;

    // 0x141f385d9: add r12d, 0x507
    r12 = t43;

    // 0x141f385e0: shl r12, 0x34
    r12 = t44;

    // 0x141f385e4: or rax, r12
    rax = t45;

    // 0x141f385e7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3841;

    // 0x141f385ee: sub rcx, rax
    rcx = t46;

    // 0x141f385f1: imul rcx, rsi
    rcx = v6391;

    // 0x141f385f5: add rcx, rax
    rcx = t47;

    // 0x141f38610: mov r8, qword ptr [rbp - 0x28]
    r8 = v3317;

    // 0x141f38614: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x141f3864c: mov rcx, rdi
    rcx = v6441;

    // 0x141f3864f: sub rcx, r13
    rcx = v6472;

    // 0x141f38652: add r10, rcx
    r10 = v6474;

    // 0x141f38663: mov r9, qword ptr [rbp - 0x80]
    r9 = v3897;

    // 0x141f3866f: add rax, rcx
    rax = v6474;

    // 0x141f38672: mov r15, qword ptr [rbp - 0x88]
    r15 = v3628;

    // 0x141f3867d: sub r11, r10
    r11 = v6500;

    // 0x141f38680: mov rcx, r11
    rcx = v6516;

    // 0x141f38683: mov r9, qword ptr [rbp - 0x20]
    r9 = v4983;

    // 0x141f3868b: sub rax, r10
    rax = v6502;

    // 0x141f3868e: sub rax, rcx
    rax = v6532;

    // 0x141f38696: sub r11, rcx
    r11 = v6516;

    // 0x141f38699: sub r11, rax
    r11 = v6552;

    // 0x141f3869c: mov rbx, r13
    rbx = v6433;

    // 0x141f3869f: add r8, r13
    r8 = v6433;

    // 0x141f386a6: add r8, r10
    r8 = v6512;

    // 0x141f386a9: sub rdi, r10
    rdi = v6441;

    // 0x141f386ac: add rdi, rbx
    rdi = v6578;

    // 0x141f386af: add r8, rcx
    r8 = v6528;

    // 0x141f386b2: sub rdi, rcx
    rdi = v6598;

    // 0x141f386b5: mov r13, qword ptr [rbp - 0x48]
    r13 = v5513;

    // 0x141f386bd: sub rdi, r11
    rdi = v6614;

    // 0x141f386c0: sub rdi, rax
    rdi = v6628;

    // 0x141f386c3: add rax, r8
    rax = v6606;

    // 0x141f386c6: add rax, r11
    rax = v6624;

    // 0x141f386c9: mov r12, qword ptr [rbp - 0x30]
    r12 = v5569;

    // 0x141f386d1: add rax, rdi
    rax = v6662;

    // 0x141f386db: mov rax, qword ptr [rbp - 0xf8]
    rax = v3854;

    // 0x141f386e2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3880;

    // 0x141f386e9: sub rcx, rax
    rcx = t48;

    // 0x141f386ec: imul rcx, rsi
    rcx = v6689;

    // 0x141f386f0: add rcx, rax
    rcx = t49;

    // 0x141f38704: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3789;

    // 0x141f3870e: mov r10, qword ptr [rbp - 0x28]
    r10 = v3317;

    // 0x141f38712: or r10, r15
    r10 = v6510;

    // 0x141f38715: mov r11, r15
    r11 = v6510;

    // 0x141f38718: imul rcx, r10
    rcx = v6724;

    // 0x141f3874a: imul r15, r10
    r15 = v6777;

    // 0x141f3875f: sub r15, rdi
    r15 = v6785;

    // 0x141f38770: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5142;

    // 0x141f38778: or rdx, r12
    rdx = v6660;

    // 0x141f3877f: add rsi, rax
    rsi = v6767;

    // 0x141f38789: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4812;

    // 0x141f3878d: mov r9, qword ptr [rbp - 0x38]
    r9 = v4841;

    // 0x141f387a1: imul rax, r11
    rax = v6865;

    // 0x141f387c9: add rdx, rsi
    rdx = v6909;

    // 0x141f387d3: sub r15, r8
    r15 = v6803;

    // 0x141f387e7: mov rdx, r10
    rdx = v6734;

    // 0x141f387ea: imul rdx, rcx
    rdx = v6811;

    // 0x141f387ee: sub r15, rax
    r15 = v6936;

    // 0x141f387ff: add rdx, rdi
    rdx = v6984;

    // 0x141f38802: add rdx, r8
    rdx = v6992;

    // 0x141f38805: add rdx, rax
    rdx = v7000;

    // 0x141f38808: add rdx, r15
    rdx = v7008;

    // 0x141f3881c: mov r12, r14
    r12 = v6256;

    // 0x141f38826: pop rbp
    rbp = v2057;

    // 0x142540ce5: mov rbp, rsp
    rbp = v7057;

    // 0x142540cef: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142540cf7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142540d06: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v6917;

    // 0x142540d34: mov r9, rsi
    r9 = v7129;

    // 0x142540d4f: mov rsi, rcx
    rsi = v7079;

    // 0x142540d65: imul r8, r9
    r8 = v7175;

    // 0x142540d8e: mov r11, r9
    r11 = v7218;

    // 0x142540db5: add rax, r8
    rax = v7183;

    // 0x142540dec: mov rax, r10
    rax = v7094;

    // 0x142540e17: add r9, r10
    r9 = v7367;

    // 0x142540e2e: mov r8, rdi
    r8 = v7409;

    // 0x142540e4f: add rsi, r10
    rsi = v7450;

    // 0x142540e5f: mov r11, rdi
    r11 = v7409;

    // 0x142540e79: add r10, rbx
    r10 = v7499;

    // 0x142540e89: mov rbx, rdi
    rbx = v7409;

    // 0x142540ea3: add r11, r14
    r11 = v7548;

    // 0x142540eca: add rbx, r14
    rbx = v7595;

    // 0x142540ecd: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142540edf: mov r8, rdx
    r8 = v7611;

    // 0x142540ee2: xor r8, rdi
    r8 = t50;

    // 0x142540ee5: imul r8, rdi
    r8 = t51;

    // 0x142540ee9: mov rcx, r8
    rcx = v7624;

    // 0x142540eec: shr rcx, 0x3c
    rcx = t52;

    // 0x142540ef0: mov r15, r8
    r15 = v7624;

    // 0x142540ef3: shr r15, 0x20
    r15 = t53;

    // 0x142540ef7: shr r15, cl
    r15 = t54;

    // 0x142540f08: mov r12, rdx
    r12 = v7611;

    // 0x142540f0b: xor r12, r14
    r12 = t55;

    // 0x142540f0e: imul r12, r14
    r12 = t56;

    // 0x142540f12: mov rcx, r12
    rcx = v7675;

    // 0x142540f15: shr rcx, 0x3c
    rcx = t57;

    // 0x142540f19: mov r13, r12
    r13 = v7675;

    // 0x142540f1c: shr r13, 0x20
    r13 = t58;

    // 0x142540f20: shr r13, cl
    r13 = t59;

    // 0x142540f23: xor r15, r8
    r15 = t60;

    // 0x142540f26: imul r15, rdi
    r15 = t61;

    // 0x142540f2a: xor r13, r12
    r13 = t62;

    // 0x142540f2d: imul r13, r14
    r13 = t63;

    // 0x142540f31: xor r13, r15
    r13 = t64;

    // 0x142540f3e: add rcx, r13
    rcx = t65;

    // 0x142540f4f: mov r14, rdx
    r14 = v7611;

    // 0x142540f52: xor r14, r8
    r14 = t66;

    // 0x142540f55: imul r14, r8
    r14 = t67;

    // 0x142540f59: mov rcx, r14
    rcx = v7765;

    // 0x142540f5c: shr rcx, 0x3c
    rcx = t68;

    // 0x142540f60: mov r12, r14
    r12 = v7765;

    // 0x142540f63: shr r12, 0x20
    r12 = t69;

    // 0x142540f67: shr r12, cl
    r12 = t70;

    // 0x142540f6a: xor r12, r14
    r12 = t71;

    // 0x142540f6d: imul r12, r8
    r12 = t72;

    // 0x142540f71: xor r12, r15
    r12 = t73;

    // 0x142540f7e: xor r8, r12
    r8 = t74;

    // 0x142540f8b: mov r12, rdx
    r12 = v7611;

    // 0x142540f95: xor r12, r14
    r12 = t75;

    // 0x142540f98: imul r12, r14
    r12 = t76;

    // 0x142540f9c: mov rcx, r12
    rcx = v7843;

    // 0x142540f9f: shr rcx, 0x3c
    rcx = t77;

    // 0x142540fa3: mov r13, r12
    r13 = v7843;

    // 0x142540fa6: shr r13, 0x20
    r13 = t78;

    // 0x142540faa: shr r13, cl
    r13 = t79;

    // 0x142540fad: xor r13, r12
    r13 = t80;

    // 0x142540fb0: imul r13, r14
    r13 = t81;

    // 0x142540fb4: xor r13, r15
    r13 = t82;

    // 0x142540fc1: xor rcx, r13
    rcx = t83;

    // 0x142540fc4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7261;

    // 0x142540fde: or rcx, r8
    rcx = t84;

    // 0x142540fe1: sete r14b
    r14 = t85;

    // 0x142540fef: xor rdx, r8
    rdx = t86;

    // 0x142540ff2: imul rdx, r8
    rdx = t87;

    // 0x142540ff6: mov rcx, rdx
    rcx = v7948;

    // 0x142540ff9: shr rcx, 0x3c
    rcx = t88;

    // 0x142540ffd: mov rax, rdx
    rax = v7948;

    // 0x142541000: shr rax, 0x20
    rax = t89;

    // 0x142541004: shr rax, cl
    rax = t90;

    // 0x142541007: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7042;

    // 0x14254100b: mov r12, qword ptr [rcx]
    r12 = v6258;

    // 0x142541012: mov r12, qword ptr [rcx + 8]
    r12 = v5805;

    // 0x14254101d: mov r12, qword ptr [rcx + 0x30]
    r12 = v6282;

    // 0x142541028: mov r12, qword ptr [rcx + 0x50]
    r12 = v2054;

    // 0x142541033: mov r12, qword ptr [rcx + 0x88]
    r12 = v2058;

    // 0x142541041: mov r12, qword ptr [rcx + 0xf0]
    r12 = v6666;

    // 0x14254104c: mov r12, qword ptr [rcx + 0x150]
    r12 = v2403;

    // 0x142541057: mov r12, qword ptr [rcx + 0x170]
    r12 = v6701;

    // 0x142541065: mov rcx, qword ptr [rcx + 0x198]
    rcx = v6832;

    // 0x142541077: xor rax, rdx
    rax = t91;

    // 0x14254107a: imul rax, r8
    rax = t92;

    // 0x14254107e: xor rax, r15
    rax = t93;

    // 0x1425410da: sete dl
    rdx = t94;

    // 0x1425410e7: mov rsi, rcx
    rsi = v8189;

    // 0x1425410ea: mov r8, rcx
    r8 = v8189;

    // 0x1425410ed: xor rsi, rax
    rsi = v8193;

    // 0x1425410f4: mov rcx, rsi
    rcx = v8206;

    // 0x1425410fb: mov r9, rsi
    r9 = v8206;

    // 0x142541105: and edx, r14d
    rdx = t95;

    // 0x142541108: imul rdx, qword ptr [rbp - 0x28]
    rdx = t96;

    // 0x14254111e: mov rdi, r8
    rdi = v8197;

    // 0x142541121: xor rdi, rax
    rdi = v8258;

    // 0x142541128: mov rcx, rdi
    rcx = v8269;

    // 0x14254112f: mov rsi, rdi
    rsi = v8269;

    // 0x14254114d: mov rdi, r8
    rdi = v8197;

    // 0x142541150: mov r10, r8
    r10 = v8197;

    // 0x142541153: xor rdi, rax
    rdi = v8316;

    // 0x14254115a: mov rcx, rdi
    rcx = v8329;

    // 0x142541161: mov r8, rdi
    r8 = v8329;

    // 0x14254118f: mov rax, qword ptr [rbp - 0x38]
    rax = v7328;

    // 0x14254119e: mov r14, rax
    r14 = v8394;

    // 0x1425411a1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7129;

    // 0x1425411b2: sub rdi, rdx
    rdi = t97;

    // 0x1425411b5: imul rdi, r12
    rdi = v8424;

    // 0x1425411d0: mov r8, r10
    r8 = v8320;

    // 0x1425411d3: mov r11, r10
    r11 = v8320;

    // 0x1425411dd: xor r8, rsi
    r8 = v8456;

    // 0x1425411e4: mov rcx, r8
    rcx = v8480;

    // 0x1425411eb: mov r10, r8
    r10 = v8480;

    // 0x1425411fc: mov rsi, rbx
    rsi = v8413;

    // 0x142541227: mov r8, rcx
    r8 = v8562;

    // 0x142541238: mov rsi, r11
    rsi = v8460;

    // 0x14254123b: xor rsi, rax
    rsi = v8582;

    // 0x142541242: mov rcx, rsi
    rcx = v8593;

    // 0x142541249: mov r10, rsi
    r10 = v8593;

    // 0x142541264: add rdi, rdx
    rdi = t98;

    // 0x142541267: mov rax, r10
    rax = v8633;

    // 0x14254126a: sub rax, rdi
    rax = t99;

    // 0x142541277: add r11, rax
    r11 = t100;

    // 0x14254127e: add r11, rdi
    r11 = v8651;

    // 0x14254128b: mov r10, qword ptr [rbp - 0x50]
    r10 = v8044;

    // 0x14254129d: mov rdx, rdi
    rdx = v8695;

    // 0x1425412a0: xor rdx, rax
    rdx = v8699;

    // 0x1425412a7: mov rcx, rdx
    rcx = v8710;

    // 0x1425412ae: mov rbx, rdx
    rbx = v8710;

    // 0x1425412c5: mov r9, rdi
    r9 = v8695;

    // 0x1425412c8: xor r9, r8
    r9 = v8746;

    // 0x1425412cf: mov rcx, r9
    rcx = v8757;

    // 0x1425412d6: mov rdx, r9
    rdx = v8757;

    // 0x1425412f8: mov r8, rdi
    r8 = v8695;

    // 0x1425412fb: xor r8, rax
    r8 = v8808;

    // 0x142541302: mov rcx, r8
    rcx = v8819;

    // 0x142541309: mov r9, r8
    r9 = v8819;

    // 0x142541320: mov rdx, rcx
    rdx = v8850;

    // 0x14254134b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7220;

    // 0x14254135c: sub r15, r11
    r15 = t101;

    // 0x14254136a: mov rax, rdx
    rax = v8857;

    // 0x14254137d: mov r9, rdi
    r9 = v8695;

    // 0x142541380: xor r9, rdx
    r9 = v8957;

    // 0x142541387: mov rcx, r9
    rcx = v8968;

    // 0x14254138e: mov r13, r9
    r13 = v8968;

    // 0x1425413be: mov r8, rcx
    r8 = v9049;

    // 0x1425413cb: xor rdi, rdx
    rdi = v9053;

    // 0x1425413d2: mov rcx, rdi
    rcx = v9062;

    // 0x1425413d9: mov rsi, rdi
    rsi = v9062;

    // 0x1425413e9: mov r9, r8
    r9 = v9093;

    // 0x142541401: mov rax, rsi
    rax = v9124;

    // 0x142541404: sub rax, r11
    rax = t102;

    // 0x142541407: sub rax, r15
    rax = v9144;

    // 0x142541414: mov r8, r10
    r8 = v8693;

    // 0x142541417: mov r13, r10
    r13 = v8693;

    // 0x14254141a: xor r13, rbx
    r13 = v9160;

    // 0x142541421: mov rcx, r13
    rcx = v9173;

    // 0x142541428: mov rdx, r13
    rdx = v9173;

    // 0x14254143c: add r10, rax
    r10 = t103;

    // 0x142541450: mov r13, r8
    r13 = v9162;

    // 0x142541453: xor r13, rbx
    r13 = v9223;

    // 0x14254145a: mov rcx, r13
    rcx = v9234;

    // 0x142541461: mov rsi, r13
    rsi = v9234;

    // 0x14254148c: mov rax, r8
    rax = v9162;

    // 0x14254148f: xor rax, rdx
    rax = v9290;

    // 0x142541496: mov rcx, rax
    rcx = v9301;

    // 0x14254149d: mov r13, rax
    r13 = v9301;

    // 0x1425414c5: mov r14, qword ptr [rbp - 0x10]
    r14 = v7297;

    // 0x1425414d0: add rdi, r11
    rdi = v8683;

    // 0x1425414dd: sub r13, rdi
    r13 = t104;

    // 0x1425414fb: mov rdx, r8
    rdx = v9162;

    // 0x1425414fe: xor rdx, r9
    rdx = v9418;

    // 0x142541505: mov rcx, rdx
    rcx = v9429;

    // 0x14254150c: mov rax, rdx
    rax = v9429;

    // 0x142541544: xor r8, rax
    r8 = v9511;

    // 0x14254154b: mov rcx, r8
    rcx = v9520;

    // 0x142541552: mov r9, r8
    r9 = v9520;

    // 0x142541566: sub r9, r11
    r9 = t105;

    // 0x142541569: sub r9, r15
    r9 = v9567;

    // 0x14254156c: sub r9, r10
    r9 = v9575;

    // 0x14254156f: sub r9, r13
    r9 = v9583;

    // 0x14254157c: add rax, r9
    rax = t106;

    // 0x14254157f: add rdi, qword ptr [rbp - 0x70]
    rdi = t107;

    // 0x142541583: add rdi, r13
    rdi = v9609;

    // 0x142541590: add rcx, rdi
    rcx = t108;

    // 0x142541597: mov r15, rdx
    r15 = v9504;

    // 0x14254159a: add rcx, rax
    rcx = v9627;

    // 0x1425415a1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8018;

    // 0x1425415a8: mov edx, ecx
    rdx = t109;

    // 0x1425415aa: and edx, 0xadbd89be
    rdx = t110;

    // 0x1425415b0: add rdx, rdx
    rdx = t111;

    // 0x1425415bd: lea rax, [rcx + r8]
    rax = t112;

    // 0x1425415c1: mov r9, rax
    r9 = v9683;

    // 0x1425415c4: sub rax, rdx
    rax = t113;

    // 0x1425415c7: or r12, qword ptr [rbp - 0x30]
    r12 = v8415;

    // 0x1425415cf: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7992;

    // 0x1425415d6: imul r12, rbx
    r12 = v9713;

    // 0x1425415f2: and r9, r10
    r9 = t114;

    // 0x1425415f5: mov rdi, rcx
    rdi = v9660;

    // 0x1425415f8: shr rdi, 0x21
    rdi = t115;

    // 0x1425415fc: mov r11, rcx
    r11 = v9660;

    // 0x1425415ff: shr r11, 0x20
    r11 = t116;

    // 0x142541603: and r11d, 0x2a173f97
    r11 = t117;

    // 0x14254160d: adc edi, 0
    rdi = t118;

    // 0x142541610: and rax, r10
    rax = t119;

    // 0x142541616: sbb edi, r11d
    rdi = t120;

    // 0x142541619: add edi, 0x550b9fcb
    rdi = t121;

    // 0x14254161f: shl rdi, 0x21
    rdi = t122;

    // 0x142541623: or rdi, rax
    rdi = t123;

    // 0x142541634: mov r8, rax
    r8 = v9826;

    // 0x142541644: imul rsi, rdi
    rsi = t124;

    // 0x142541648: add rsi, r8
    rsi = t125;

    // 0x142541655: mov r10, qword ptr [rbp - 0x38]
    r10 = v7328;

    // 0x14254165f: add r8, rdi
    r8 = t126;

    // 0x142541662: mov r11, qword ptr [rbp - 0x28]
    r11 = v8929;

    // 0x14254166a: sub rsi, r8
    rsi = v9846;

    // 0x14254166d: mov r14, qword ptr [rbp - 0x78]
    r14 = v9093;

    // 0x142541675: sub r9, r8
    r9 = v9865;

    // 0x142541678: sub r9, rsi
    r9 = v9901;

    // 0x14254168b: sub rax, r8
    rax = v9826;

    // 0x14254168e: add rdx, r8
    rdx = v9927;

    // 0x142541691: sub rax, rsi
    rax = v9935;

    // 0x142541694: add rdx, rsi
    rdx = v9943;

    // 0x142541697: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9392;

    // 0x14254169f: sub rax, r10
    rax = v9951;

    // 0x1425416a2: add rdx, r10
    rdx = v9959;

    // 0x1425416ad: add rdx, rax
    rdx = v9981;

    // 0x1425416b0: mov r9, qword ptr [rbp - 0x88]
    r9 = v9031;

    // 0x1425416be: mov r13, qword ptr [rbp - 0x58]
    r13 = v8057;

    // 0x1425416c2: mov rax, qword ptr [rbp - 0xc8]
    rax = v8005;

    // 0x1425416c9: sub rax, r13
    rax = t127;

    // 0x1425416cc: or r15, rsi
    r15 = v9967;

    // 0x1425416e7: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8083;

    // 0x1425416ee: sub rcx, r10
    rcx = t128;

    // 0x1425416f1: mov r9, qword ptr [rbp - 0x48]
    r9 = v9695;

    // 0x1425416f5: imul r9, rcx
    r9 = v10064;

    // 0x1425416f9: sub rdi, r10
    rdi = t129;

    // 0x1425416fc: add r10, r9
    r10 = t130;

    // 0x1425416ff: sub rdi, r9
    rdi = t131;

    // 0x142541702: sub rcx, r9
    rcx = t132;

    // 0x142541709: add r10, rdi
    r10 = v10086;

    // 0x14254170c: sub rcx, rdi
    rcx = v10102;

    // 0x14254170f: mov rdi, r14
    rdi = v9895;

    // 0x142541712: mov r11, r14
    r11 = v9895;

    // 0x142541715: or rdi, r15
    rdi = v10033;

    // 0x14254171c: add rcx, r10
    rcx = v10114;

    // 0x14254171f: mov r9, rcx
    r9 = v10145;

    // 0x14254172c: or rsi, r15
    rsi = v10169;

    // 0x142541733: mov r14, r15
    r14 = v10033;

    // 0x142541736: imul rax, rsi
    rax = v10025;

    // 0x14254173a: add rax, r13
    rax = t133;

    // 0x14254173d: mov rdi, rax
    rdi = v10195;

    // 0x142541740: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8031;

    // 0x142541747: sub r13, qword ptr [rbp - 0x60]
    r13 = v10205;

    // 0x14254174b: mov al, byte ptr [rbp - 1]
    rax = t134;

    // 0x142541755: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8538;

    // 0x142541763: mov r12, qword ptr [rbp - 0x68]
    r12 = v7042;

    // 0x142541767: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9641;

    // 0x14254178f: mov r10, qword ptr [rbp - 0x50]
    r10 = v8044;

    // 0x142541793: sub rsi, r10
    rsi = v10289;

    // 0x1425417ad: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9695;

    // 0x1425417b1: imul r8, rsi
    r8 = v10316;

    // 0x1425417c6: imul r15, rsi
    r15 = v10326;

    // 0x1425417ce: mov rcx, r11
    rcx = v10132;

    // 0x1425417d1: mov r9, r11
    r9 = v10132;

    // 0x1425417d4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8929;

    // 0x1425417d8: or r9, rbx
    r9 = v10346;

    // 0x1425417e9: add rdi, r11
    rdi = v10308;

    // 0x1425417f5: sub r11, rdi
    r11 = v10357;

    // 0x1425417f8: mov rax, r14
    rax = v10189;

    // 0x1425417ff: or rax, rbx
    rax = v10346;

    // 0x142541802: or rax, rcx
    rax = v10342;

    // 0x142541805: mov r14, rcx
    r14 = v10342;

    // 0x14254180b: or rax, rdx
    rax = v10417;

    // 0x142541812: add r13, qword ptr [rbp - 0x60]
    r13 = v8174;

    // 0x14254182c: add rdx, r10
    rdx = v10296;

    // 0x14254182f: add rdx, rdi
    rdx = v10369;

    // 0x142541832: add r11, rdx
    r11 = v10463;

    // 0x14254183d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8057;

    // 0x142541841: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8144;

    // 0x142541848: sub rdx, rcx
    rdx = v10490;

    // 0x14254184f: add rdx, rcx
    rdx = v10492;

    // 0x14254185a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7611;

    // 0x142541861: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8070;

    // 0x142541868: sub rsi, rdx
    rsi = t135;

    // 0x14254186b: imul rsi, qword ptr [rbp - 0x40]
    rsi = v10529;

    // 0x142541870: add rsi, rdx
    rsi = t136;

    // 0x142541873: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8159;

    // 0x14254187a: sub rdx, rdi
    rdx = v10525;

    // 0x142541881: add rdx, rdi
    rdx = v10549;

    // 0x142541894: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7979;

    // 0x142541898: mov rax, rsi
    rax = v10593;

    // 0x14254189b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8320;

    // 0x1425418a2: sub rax, rdi
    rax = v10595;

    // 0x1425418bd: add rdi, rdx
    rdi = v10625;

    // 0x1425418c0: sub rax, rdx
    rax = v10599;

    // 0x1425418d0: mov r10, qword ptr [rbp - 0x20]
    r10 = v9392;

    // 0x1425418d8: add rdx, rdi
    rdx = v10629;

    // 0x14254191c: mov r9, qword ptr [rbp - 0x110]
    r9 = v7081;

    // 0x142541933: add rdx, rax
    rdx = v10736;

    // 0x142541948: mov rcx, r15
    rcx = v10334;

    // 0x142541953: sub rcx, rdx
    rcx = v10765;

    // 0x142541967: sub rcx, rsi
    rcx = v10773;

    // 0x14254197b: sub rcx, rdi
    rcx = v10795;

    // 0x142541989: add r8, rdx
    r8 = v10837;

    // 0x14254198c: add r8, rsi
    r8 = v10845;

    // 0x14254198f: add r8, rdi
    r8 = v10853;

    // 0x142541992: add r8, rcx
    r8 = v10861;

    // 0x1425419a2: add rax, qword ptr [rbp - 0x10]
    rax = t137;

    // 0x1425419ad: pop rbp
    rbp = v7052;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10691;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10744;

    // 0x14038d65a: mov rsp, r12
    rsp = v10237;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;

    // 0x14038d691: mov r12, rsp
    r12 = v11713;

    // 0x141bc3635: mov rax, qword ptr [r12]
    rax = v10239;

    // 0x141bc3643: add rcx, rax
    rcx = t146;

    // 0x141bc3654: add rdx, rax
    rdx = t147;

    // 0x141bc365f: add rcx, qword ptr [r12 + 0xc0]
    rcx = t148;

    // 0x141bc3671: add rax, rcx
    rax = t149;

    // 0x142540ce5: mov rbp, rsp
    rbp = v11805;

    // 0x142540d06: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v11766;

    // 0x142540d1b: setb bl
    rbx = t150;

    // 0x142540d30: seta sil
    rsi = t151;

    // 0x142540d34: mov r9, rsi
    r9 = v11877;

    // 0x142540d45: xor rax, r10
    rax = t152;

    // 0x142540d4f: mov rsi, rcx
    rsi = v11827;

    // 0x142540d55: add rax, rsi
    rax = t153;

    // 0x142540d62: add r8, rax
    r8 = t154;

    // 0x142540d65: imul r8, r9
    r8 = t155;

    // 0x142540d8a: seta r9b
    r9 = t156;

    // 0x142540d8e: mov r11, r9
    r11 = v11966;

    // 0x142540d9b: xor r9, r10
    r9 = t157;

    // 0x142540d9e: add r9, rsi
    r9 = t158;

    // 0x142540da1: sub r9, r8
    r9 = t159;

    // 0x142540dae: add rax, r9
    rax = t160;

    // 0x142540db1: imul rax, r11
    rax = t161;

    // 0x142540db5: add rax, r8
    rax = t162;

    // 0x142540dcb: seta al
    rax = t163;

    // 0x142540ddc: xor rsi, r10
    rsi = t164;

    // 0x142540de9: xor r8, r10
    r8 = t165;

    // 0x142540dec: mov rax, r10
    rax = v11842;

    // 0x142540def: add r8, rdx
    r8 = t166;

    // 0x142540df2: sub r8, rsi
    r8 = t167;

    // 0x142540dff: add r10, r8
    r10 = t168;

    // 0x142540e06: imul r10, r11
    r10 = t169;

    // 0x142540e14: add r9, rsi
    r9 = t170;

    // 0x142540e17: add r9, r10
    r9 = t171;

    // 0x142540e24: xor rsi, rax
    rsi = t172;

    // 0x142540e2e: mov r8, rdi
    r8 = v12157;

    // 0x142540e31: sub r8, rsi
    r8 = t173;

    // 0x142540e3e: add r10, r8
    r10 = t174;

    // 0x142540e41: or bl, r11b
    rbx = t175;

    // 0x142540e44: movzx r8d, bl
    r8 = t176;

    // 0x142540e48: imul r10, r8
    r10 = t177;

    // 0x142540e4c: add rsi, rcx
    rsi = t178;

    // 0x142540e4f: add rsi, r10
    rsi = t179;

    // 0x142540e5c: xor r10, rax
    r10 = t180;

    // 0x142540e5f: mov r11, rdi
    r11 = v12157;

    // 0x142540e62: sub r11, r10
    r11 = t181;

    // 0x142540e6f: add rbx, r11
    rbx = t182;

    // 0x142540e72: imul rbx, r8
    rbx = t183;

    // 0x142540e76: add r10, rcx
    r10 = t184;

    // 0x142540e79: add r10, rbx
    r10 = t185;

    // 0x142540e86: xor r11, rax
    r11 = t186;

    // 0x142540e89: mov rbx, rdi
    rbx = v12157;

    // 0x142540e8c: sub rbx, r11
    rbx = t187;

    // 0x142540e99: add r14, rbx
    r14 = t188;

    // 0x142540e9c: imul r14, r8
    r14 = t189;

    // 0x142540ea0: add r11, rcx
    r11 = t190;

    // 0x142540ea3: add r11, r14
    r11 = t191;

    // 0x142540eb0: xor rbx, rax
    rbx = t192;

    // 0x142540eb3: sub rdi, rbx
    rdi = t193;

    // 0x142540ec0: add r14, rdi
    r14 = t194;

    // 0x142540ec3: imul r14, r8
    r14 = t195;

    // 0x142540ec7: add rbx, rcx
    rbx = t196;

    // 0x142540eca: add rbx, r14
    rbx = t197;

    // 0x142540edf: mov r8, rdx
    r8 = v12361;

    // 0x142540ee2: xor r8, rdi
    r8 = v12363;

    // 0x142540ee9: mov rcx, r8
    rcx = v12374;

    // 0x142540ef0: mov r15, r8
    r15 = v12374;

    // 0x142540f08: mov r12, rdx
    r12 = v12361;

    // 0x142540f0b: xor r12, r14
    r12 = v12403;

    // 0x142540f12: mov rcx, r12
    rcx = v12425;

    // 0x142540f19: mov r13, r12
    r13 = v12425;

    // 0x142540f4f: mov r14, rdx
    r14 = v12361;

    // 0x142540f52: xor r14, r8
    r14 = v12504;

    // 0x142540f59: mov rcx, r14
    rcx = v12515;

    // 0x142540f60: mov r12, r14
    r12 = v12515;

    // 0x142540f8b: mov r12, rdx
    r12 = v12361;

    // 0x142540f95: xor r12, r14
    r12 = v12571;

    // 0x142540f9c: mov rcx, r12
    rcx = v12593;

    // 0x142540fa3: mov r13, r12
    r13 = v12593;

    // 0x142540fc4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12009;

    // 0x142540fc8: lea r13, [rdi + rbp]
    r13 = t198;

    // 0x142540fcc: add r13, -0x118
    r13 = t199;

    // 0x142540fd3: neg rdi
    rdi = t200;

    // 0x142540fd6: imul rdi, qword ptr [rbp - 0x10]
    rdi = t201;

    // 0x142540fef: xor rdx, r8
    rdx = v12689;

    // 0x142540ff6: mov rcx, rdx
    rcx = v12698;

    // 0x142540ffd: mov rax, rdx
    rax = v12698;

    // 0x142541007: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11722;

    // 0x14254100b: mov r12, qword ptr [rcx]
    r12 = v11745;

    // 0x14254101d: mov r12, qword ptr [rcx + 0x30]
    r12 = v10203;

    // 0x142541028: mov r12, qword ptr [rcx + 0x50]
    r12 = v10153;

    // 0x142541057: mov r12, qword ptr [rcx + 0x170]
    r12 = v10541;

    // 0x14254109a: mov rax, qword ptr [rax + rsi]
    rax = v12129;

    // 0x1425410af: mov rax, qword ptr [rax + r10]
    rax = v12129;

    // 0x1425410c4: mov rax, qword ptr [rax + r11]
    rax = v12129;

    // 0x1425410d6: mov rcx, qword ptr [rax + rbx]
    rcx = v12129;

    // 0x1425410e7: mov rsi, rcx
    rsi = v12939;

    // 0x1425410ea: mov r8, rcx
    r8 = v12939;

    // 0x1425410ed: xor rsi, rax
    rsi = t202;

    // 0x1425410f0: imul rsi, rax
    rsi = t203;

    // 0x1425410f4: mov rcx, rsi
    rcx = v12956;

    // 0x1425410f7: shr rcx, 0x3c
    rcx = t204;

    // 0x1425410fb: mov r9, rsi
    r9 = v12956;

    // 0x1425410fe: shr r9, 0x20
    r9 = t205;

    // 0x142541102: shr r9, cl
    r9 = t206;

    // 0x14254110d: xor r9, rsi
    r9 = t207;

    // 0x142541110: imul r9, rax
    r9 = t208;

    // 0x14254111e: mov rdi, r8
    rdi = v12947;

    // 0x142541121: xor rdi, rax
    rdi = t209;

    // 0x142541124: imul rdi, rax
    rdi = t210;

    // 0x142541128: mov rcx, rdi
    rcx = v13018;

    // 0x14254112b: shr rcx, 0x3c
    rcx = t211;

    // 0x14254112f: mov rsi, rdi
    rsi = v13018;

    // 0x142541132: shr rsi, 0x20
    rsi = t212;

    // 0x142541136: shr rsi, cl
    rsi = t213;

    // 0x142541139: xor rsi, rdi
    rsi = t214;

    // 0x14254113c: imul rsi, rax
    rsi = t215;

    // 0x142541140: xor rsi, r9
    rsi = t216;

    // 0x14254114d: mov rdi, r8
    rdi = v12947;

    // 0x142541150: mov r10, r8
    r10 = v12947;

    // 0x142541153: xor rdi, rax
    rdi = t217;

    // 0x142541156: imul rdi, rax
    rdi = t218;

    // 0x14254115a: mov rcx, rdi
    rcx = v13078;

    // 0x14254115d: shr rcx, 0x3c
    rcx = t219;

    // 0x142541161: mov r8, rdi
    r8 = v13078;

    // 0x142541164: shr r8, 0x20
    r8 = t220;

    // 0x142541168: shr r8, cl
    r8 = t221;

    // 0x142541175: xor rcx, rsi
    rcx = t222;

    // 0x142541178: xor r8, rdi
    r8 = t223;

    // 0x14254117b: imul r8, rax
    r8 = t224;

    // 0x14254117f: xor r8, r9
    r8 = t225;

    // 0x14254118c: xor rsi, r8
    rsi = t226;

    // 0x14254118f: mov rax, qword ptr [rbp - 0x38]
    rax = v12076;

    // 0x142541193: mov ebx, eax
    rbx = t227;

    // 0x142541195: xor bl, 1
    rbx = t228;

    // 0x14254119b: mov r12d, eax
    r12 = t229;

    // 0x14254119e: mov r14, rax
    r14 = v13143;

    // 0x1425411a1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v11877;

    // 0x1425411a5: and r12d, ebx
    r12 = t230;

    // 0x1425411b2: sub rdi, rdx
    rdi = v13174;

    // 0x1425411b5: imul rdi, r12
    rdi = t231;

    // 0x1425411b9: or rsi, rcx
    rsi = t232;

    // 0x1425411c3: sete al
    rax = t233;

    // 0x1425411d0: mov r8, r10
    r8 = v13069;

    // 0x1425411d3: mov r11, r10
    r11 = v13069;

    // 0x1425411dd: xor r8, rsi
    r8 = t234;

    // 0x1425411e0: imul r8, rsi
    r8 = t235;

    // 0x1425411e4: mov rcx, r8
    rcx = v13232;

    // 0x1425411e7: shr rcx, 0x3c
    rcx = t236;

    // 0x1425411eb: mov r10, r8
    r10 = v13232;

    // 0x1425411ee: shr r10, 0x20
    r10 = t237;

    // 0x1425411f2: shr r10, cl
    r10 = t238;

    // 0x1425411f5: xor r10, r8
    r10 = t239;

    // 0x1425411f8: imul r10, rsi
    r10 = t240;

    // 0x1425411fc: mov rsi, rbx
    rsi = v13164;

    // 0x1425411ff: and sil, al
    rsi = t241;

    // 0x142541202: xor r10, r9
    r10 = t242;

    // 0x14254120f: xor rax, r10
    rax = t243;

    // 0x14254121e: sete cl
    rcx = t244;

    // 0x142541221: movzx eax, sil
    rax = t245;

    // 0x142541225: and ecx, eax
    rcx = t246;

    // 0x142541227: mov r8, rcx
    r8 = v13317;

    // 0x142541238: mov rsi, r11
    rsi = v13212;

    // 0x14254123b: xor rsi, rax
    rsi = t247;

    // 0x14254123e: imul rsi, rax
    rsi = t248;

    // 0x142541242: mov rcx, rsi
    rcx = v13348;

    // 0x142541245: shr rcx, 0x3c
    rcx = t249;

    // 0x142541249: mov r10, rsi
    r10 = v13348;

    // 0x14254124c: shr r10, 0x20
    r10 = t250;

    // 0x142541250: shr r10, cl
    r10 = t251;

    // 0x142541253: xor r10, rsi
    r10 = t252;

    // 0x142541256: imul r10, rax
    r10 = t253;

    // 0x14254125a: xor r10, r9
    r10 = t254;

    // 0x142541264: add rdi, rdx
    rdi = v13184;

    // 0x142541267: mov rax, r10
    rax = v13388;

    // 0x14254126a: sub rax, rdi
    rax = t255;

    // 0x142541277: add r11, rax
    r11 = t256;

    // 0x14254127a: imul r11, r8
    r11 = t257;

    // 0x14254127e: add r11, rdi
    r11 = t258;

    // 0x14254128b: mov r10, qword ptr [rbp - 0x50]
    r10 = v12794;

    // 0x14254129d: mov rdx, rdi
    rdx = v13450;

    // 0x1425412a0: xor rdx, rax
    rdx = v13454;

    // 0x1425412a7: mov rcx, rdx
    rcx = v13465;

    // 0x1425412ae: mov rbx, rdx
    rbx = v13465;

    // 0x1425412c5: mov r9, rdi
    r9 = v13450;

    // 0x1425412c8: xor r9, r8
    r9 = v13501;

    // 0x1425412cf: mov rcx, r9
    rcx = v13512;

    // 0x1425412d6: mov rdx, r9
    rdx = v13512;

    // 0x1425412f8: mov r8, rdi
    r8 = v13450;

    // 0x1425412fb: xor r8, rax
    r8 = v13563;

    // 0x142541302: mov rcx, r8
    rcx = v13574;

    // 0x142541309: mov r9, r8
    r9 = v13574;

    // 0x142541320: mov rdx, rcx
    rdx = v13605;

    // 0x142541348: mov eax, r14d
    rax = t259;

    // 0x14254134b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11968;

    // 0x14254134f: and al, sil
    rax = t260;

    // 0x14254135c: sub r15, r11
    r15 = t261;

    // 0x14254135f: movzx eax, al
    rax = t262;

    // 0x142541366: imul r15, rax
    r15 = t263;

    // 0x14254136a: mov rax, rdx
    rax = v13612;

    // 0x14254137d: mov r9, rdi
    r9 = v13450;

    // 0x142541380: xor r9, rdx
    r9 = v13715;

    // 0x142541387: mov rcx, r9
    rcx = v13726;

    // 0x14254138e: mov r13, r9
    r13 = v13726;

    // 0x1425413be: mov r8, rcx
    r8 = v13807;

    // 0x1425413cb: xor rdi, rdx
    rdi = v13811;

    // 0x1425413d2: mov rcx, rdi
    rcx = v13820;

    // 0x1425413d9: mov rsi, rdi
    rsi = v13820;

    // 0x1425413e9: mov r9, r8
    r9 = v13851;

    // 0x142541401: mov rax, rsi
    rax = v13882;

    // 0x142541404: sub rax, r11
    rax = t264;

    // 0x142541407: sub rax, r15
    rax = t265;

    // 0x142541414: mov r8, r10
    r8 = v13448;

    // 0x142541417: mov r13, r10
    r13 = v13448;

    // 0x14254141a: xor r13, rbx
    r13 = v13918;

    // 0x142541421: mov rcx, r13
    rcx = v13931;

    // 0x142541428: mov rdx, r13
    rdx = v13931;

    // 0x14254143c: add r10, rax
    r10 = t266;

    // 0x142541450: mov r13, r8
    r13 = v13920;

    // 0x142541453: xor r13, rbx
    r13 = v13981;

    // 0x14254145a: mov rcx, r13
    rcx = v13992;

    // 0x142541461: mov rsi, r13
    rsi = v13992;

    // 0x14254148c: mov rax, r8
    rax = v13920;

    // 0x14254148f: xor rax, rdx
    rax = v14048;

    // 0x142541496: mov rcx, rax
    rcx = v14059;

    // 0x14254149d: mov r13, rax
    r13 = v14059;

    // 0x1425414c2: mov ecx, r14d
    rcx = t267;

    // 0x1425414c5: mov r14, qword ptr [rbp - 0x10]
    r14 = v12045;

    // 0x1425414c9: and cl, r14b
    rcx = t268;

    // 0x1425414cc: lea rdi, [r15 + r10]
    rdi = v13700;

    // 0x1425414d0: add rdi, r11
    rdi = t269;

    // 0x1425414dd: sub r13, rdi
    r13 = t270;

    // 0x1425414e0: movzx ecx, cl
    rcx = t271;

    // 0x1425414e7: imul r13, rcx
    r13 = t272;

    // 0x1425414fb: mov rdx, r8
    rdx = v13920;

    // 0x1425414fe: xor rdx, r9
    rdx = v14179;

    // 0x142541505: mov rcx, rdx
    rcx = v14190;

    // 0x14254150c: mov rax, rdx
    rax = v14190;

    // 0x142541544: xor r8, rax
    r8 = v14272;

    // 0x14254154b: mov rcx, r8
    rcx = v14281;

    // 0x142541552: mov r9, r8
    r9 = v14281;

    // 0x142541566: sub r9, r11
    r9 = t273;

    // 0x142541569: sub r9, r15
    r9 = t274;

    // 0x14254156c: sub r9, r10
    r9 = v14336;

    // 0x14254156f: sub r9, r13
    r9 = t275;

    // 0x14254157c: add rax, r9
    rax = t276;

    // 0x14254157f: add rdi, qword ptr [rbp - 0x70]
    rdi = t277;

    // 0x142541583: add rdi, r13
    rdi = t278;

    // 0x142541590: add rcx, rdi
    rcx = t279;

    // 0x142541597: mov r15, rdx
    r15 = v14265;

    // 0x14254159a: add rcx, rax
    rcx = v14388;

    // 0x1425415a1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12768;

    // 0x1425415a8: mov edx, ecx
    rdx = t280;

    // 0x1425415aa: and edx, 0xadbd89be
    rdx = t281;

    // 0x1425415b0: add rdx, rdx
    rdx = t282;

    // 0x1425415bd: lea rax, [rcx + r8]
    rax = t283;

    // 0x1425415c1: mov r9, rax
    r9 = v14444;

    // 0x1425415c4: sub rax, rdx
    rax = t284;

    // 0x1425415c7: or r12, qword ptr [rbp - 0x30]
    r12 = t285;

    // 0x1425415cf: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v12742;

    // 0x1425415d6: imul r12, rbx
    r12 = t286;

    // 0x1425415e4: imul rdx, r12
    rdx = t287;

    // 0x1425415f2: and r9, r10
    r9 = t288;

    // 0x1425415f5: mov rdi, rcx
    rdi = v14421;

    // 0x1425415f8: shr rdi, 0x21
    rdi = t289;

    // 0x1425415fc: mov r11, rcx
    r11 = v14421;

    // 0x1425415ff: shr r11, 0x20
    r11 = t290;

    // 0x142541603: and r11d, 0x2a173f97
    r11 = t291;

    // 0x14254160d: adc edi, 0
    rdi = t292;

    // 0x142541610: and rax, r10
    rax = t293;

    // 0x142541616: sbb edi, r11d
    rdi = t294;

    // 0x142541619: add edi, 0x550b9fcb
    rdi = t295;

    // 0x14254161f: shl rdi, 0x21
    rdi = t296;

    // 0x142541623: or rdi, rax
    rdi = t297;

    // 0x142541630: imul rax, r12
    rax = t298;

    // 0x142541634: mov r8, rax
    r8 = v14587;

    // 0x142541637: sub r8, rbx
    r8 = t299;

    // 0x142541644: imul rsi, rdi
    rsi = t300;

    // 0x142541648: add rsi, r8
    rsi = t301;

    // 0x142541655: mov r10, qword ptr [rbp - 0x38]
    r10 = v12076;

    // 0x142541659: xor r9, r10
    r9 = t302;

    // 0x14254165c: add r9, r8
    r9 = t303;

    // 0x14254165f: add r8, rdi
    r8 = t304;

    // 0x142541662: mov r11, qword ptr [rbp - 0x28]
    r11 = v13687;

    // 0x142541666: imul r8, r11
    r8 = t305;

    // 0x14254166a: sub rsi, r8
    rsi = t306;

    // 0x14254166d: mov r14, qword ptr [rbp - 0x78]
    r14 = v13851;

    // 0x142541675: sub r9, r8
    r9 = t307;

    // 0x142541678: sub r9, rsi
    r9 = v14662;

    // 0x142541685: add r10, r9
    r10 = t308;

    // 0x142541688: add rdx, rbx
    rdx = t309;

    // 0x14254168b: sub rax, r8
    rax = t310;

    // 0x14254168e: add rdx, r8
    rdx = t311;

    // 0x142541691: sub rax, rsi
    rax = v14696;

    // 0x142541694: add rdx, rsi
    rdx = v14704;

    // 0x142541697: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14153;

    // 0x14254169b: imul r10, rsi
    r10 = t312;

    // 0x14254169f: sub rax, r10
    rax = t313;

    // 0x1425416a2: add rdx, r10
    rdx = t314;

    // 0x1425416ad: add rdx, rax
    rdx = v14742;

    // 0x1425416b0: mov r9, qword ptr [rbp - 0x88]
    r9 = v13789;

    // 0x1425416be: mov r13, qword ptr [rbp - 0x58]
    r13 = v12807;

    // 0x1425416c2: mov rax, qword ptr [rbp - 0xc8]
    rax = v12755;

    // 0x1425416c9: sub rax, r13
    rax = v14784;

    // 0x1425416cc: or r15, rsi
    r15 = v14728;

    // 0x1425416cf: mov r12b, byte ptr [rbp - 0x18]
    r12 = t315;

    // 0x1425416d3: mov esi, r12d
    rsi = t316;

    // 0x1425416d6: mov bl, byte ptr [rbp - 0x40]
    rbx = t317;

    // 0x1425416d9: or sil, bl
    rsi = t318;

    // 0x1425416e3: setne r8b
    r8 = t319;

    // 0x1425416e7: mov r10, qword ptr [rbp - 0xd0]
    r10 = v12833;

    // 0x1425416ee: sub rcx, r10
    rcx = v14421;

    // 0x1425416f1: mov r9, qword ptr [rbp - 0x48]
    r9 = v14456;

    // 0x1425416f5: imul r9, rcx
    r9 = t320;

    // 0x1425416f9: sub rdi, r10
    rdi = v14578;

    // 0x1425416fc: add r10, r9
    r10 = v14836;

    // 0x1425416ff: sub rdi, r9
    rdi = t321;

    // 0x142541702: sub rcx, r9
    rcx = t322;

    // 0x142541705: imul rdi, r11
    rdi = t323;

    // 0x142541709: add r10, rdi
    r10 = t324;

    // 0x14254170c: sub rcx, rdi
    rcx = t325;

    // 0x14254170f: mov rdi, r14
    rdi = v14656;

    // 0x142541712: mov r11, r14
    r11 = v14656;

    // 0x142541715: or rdi, r15
    rdi = v14794;

    // 0x142541718: imul rcx, rdi
    rcx = t326;

    // 0x14254171c: add rcx, r10
    rcx = t327;

    // 0x14254171f: mov r9, rcx
    r9 = v14907;

    // 0x142541722: or r8b, bl
    r8 = t328;

    // 0x142541725: and r8b, sil
    r8 = t329;

    // 0x142541728: movzx esi, r8b
    rsi = t330;

    // 0x14254172c: or rsi, r15
    rsi = t331;

    // 0x142541733: mov r14, r15
    r14 = v14794;

    // 0x142541736: imul rax, rsi
    rax = t332;

    // 0x14254173a: add rax, r13
    rax = v14955;

    // 0x14254173d: mov rdi, rax
    rdi = v14959;

    // 0x142541740: mov r13, qword ptr [rbp - 0xd8]
    r13 = v12781;

    // 0x142541747: sub r13, qword ptr [rbp - 0x60]
    r13 = t333;

    // 0x14254174b: mov al, byte ptr [rbp - 1]
    rax = t334;

    // 0x14254174e: or r12b, al
    r12 = t335;

    // 0x142541755: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13290;

    // 0x14254175c: or rcx, qword ptr [rbp - 0xc0]
    rcx = t336;

    // 0x142541763: mov r12, qword ptr [rbp - 0x68]
    r12 = v11722;

    // 0x142541767: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14402;

    // 0x14254177e: setne dl
    rdx = t337;

    // 0x14254178b: xor rsi, qword ptr [rbp - 0x38]
    rsi = t338;

    // 0x14254178f: mov r10, qword ptr [rbp - 0x50]
    r10 = v12794;

    // 0x142541793: sub rsi, r10
    rsi = v15053;

    // 0x1425417a0: add rdi, rsi
    rdi = t339;

    // 0x1425417ad: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14456;

    // 0x1425417b1: imul r8, rsi
    r8 = t340;

    // 0x1425417c6: imul r15, rsi
    r15 = t341;

    // 0x1425417ce: mov rcx, r11
    rcx = v14894;

    // 0x1425417d1: mov r9, r11
    r9 = v14894;

    // 0x1425417d4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v13687;

    // 0x1425417d8: or r9, rbx
    r9 = v15110;

    // 0x1425417e9: add rdi, r11
    rdi = v15072;

    // 0x1425417ec: imul rdi, r9
    rdi = t342;

    // 0x1425417f0: or dl, al
    rdx = t343;

    // 0x1425417f2: and dl, byte ptr [rbp - 0x18]
    rdx = t344;

    // 0x1425417f5: sub r11, rdi
    r11 = t345;

    // 0x1425417f8: mov rax, r14
    rax = v14953;

    // 0x1425417fb: imul r11, r14
    r11 = t346;

    // 0x1425417ff: or rax, rbx
    rax = t347;

    // 0x142541802: or rax, rcx
    rax = v15165;

    // 0x142541805: mov r14, rcx
    r14 = v15106;

    // 0x142541808: movzx edx, dl
    rdx = t348;

    // 0x14254180b: or rax, rdx
    rax = t349;

    // 0x14254180e: imul r13, rax
    r13 = t350;

    // 0x142541812: add r13, qword ptr [rbp - 0x60]
    r13 = t351;

    // 0x14254182c: add rdx, r10
    rdx = v15060;

    // 0x14254182f: add rdx, rdi
    rdx = v15133;

    // 0x142541832: add r11, rdx
    r11 = t352;

    // 0x14254183d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12807;

    // 0x142541841: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12894;

    // 0x142541848: sub rdx, rcx
    rdx = t353;

    // 0x14254184b: imul rdx, rax
    rdx = t354;

    // 0x14254184f: add rdx, rcx
    rdx = t355;

    // 0x14254185a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v12361;

    // 0x142541861: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12820;

    // 0x142541868: sub rsi, rdx
    rsi = v15293;

    // 0x14254186b: imul rsi, qword ptr [rbp - 0x40]
    rsi = t356;

    // 0x142541870: add rsi, rdx
    rsi = v15303;

    // 0x142541873: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v12909;

    // 0x14254187a: sub rdx, rdi
    rdx = t357;

    // 0x14254187d: imul rdx, rax
    rdx = t358;

    // 0x142541881: add rdx, rdi
    rdx = t359;

    // 0x142541894: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12729;

    // 0x142541898: mov rax, rsi
    rax = v15359;

    // 0x14254189b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v13069;

    // 0x1425418a2: sub rax, rdi
    rax = t360;

    // 0x1425418af: add rdx, rax
    rdx = t361;

    // 0x1425418b2: add rdx, qword ptr [rbp - 0xa8]
    rdx = t362;

    // 0x1425418bd: add rdi, rdx
    rdi = v15363;

    // 0x1425418c0: sub rax, rdx
    rax = v15365;

    // 0x1425418cd: add rdx, rax
    rdx = t363;

    // 0x1425418d0: mov r10, qword ptr [rbp - 0x20]
    r10 = v14153;

    // 0x1425418d4: imul rdx, r10
    rdx = t364;

    // 0x1425418d8: add rdx, rdi
    rdx = t365;

    // 0x1425418ed: xor rax, qword ptr [rbp - 0x38]
    rax = t366;

    // 0x1425418fb: add rdx, rax
    rdx = t367;

    // 0x142541910: add rax, qword ptr [rbp - 0xe0]
    rax = t368;

    // 0x142541917: imul rax, qword ptr [rbp - 0x30]
    rax = t369;

    // 0x14254191c: mov r9, qword ptr [rbp - 0x110]
    r9 = v11829;

    // 0x142541923: add rsi, r9
    rsi = t370;

    // 0x142541930: add rdx, rsi
    rdx = t371;

    // 0x142541933: add rdx, rax
    rdx = t372;

    // 0x142541948: mov rcx, r15
    rcx = v15098;

    // 0x14254194b: lea rdx, [r15 + rax]
    rdx = t373;

    // 0x14254194f: imul rdx, rbx
    rdx = t374;

    // 0x142541953: sub rcx, rdx
    rcx = t375;

    // 0x142541960: add rsi, rcx
    rsi = t376;

    // 0x142541967: sub rcx, rsi
    rcx = v15539;

    // 0x142541974: add rdi, rcx
    rdi = t377;

    // 0x142541977: imul rdi, r10
    rdi = t378;

    // 0x14254197b: sub rcx, rdi
    rcx = t379;

    // 0x14254197e: add rcx, rax
    rcx = t380;

    // 0x142541986: add r8, r9
    r8 = t381;

    // 0x142541989: add r8, rdx
    r8 = t382;

    // 0x14254198c: add r8, rsi
    r8 = v15611;

    // 0x14254198f: add r8, rdi
    r8 = t383;

    // 0x142541992: add r8, rcx
    r8 = v15627;

    // 0x14254199f: add rax, r8
    rax = t384;

    // 0x1425419a2: add rax, qword ptr [rbp - 0x10]
    rax = t385;

    // 0x1425419ad: pop rbp
    rbp = v10903;

    // 0x14045be0e: mov rsp, r12
    rsp = v15001;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14765;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14967;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14915;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15196;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6403;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15237;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15272;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15329;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15307;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045be1e: ret
    rsp = 0x7fff001ff0c0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t407;
    *(uint8_t*)0x7fff001feece = t408;
    *(uint8_t*)0x7fff001feecd = t409;
    *(uint8_t*)0x7fff001feecc = t410;
    *(uint8_t*)0x7fff001feecb = t411;
    *(uint8_t*)0x7fff001feeca = t412;
    *(uint8_t*)0x7fff001feec9 = t413;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t421;
    *(uint8_t*)0x7fff001fef2e = t422;
    *(uint8_t*)0x7fff001fef2d = t423;
    *(uint8_t*)0x7fff001fef2c = t424;
    *(uint8_t*)0x7fff001fef2b = t425;
    *(uint8_t*)0x7fff001fef2a = t426;
    *(uint8_t*)0x7fff001fef29 = t427;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t428;
    *(uint8_t*)0x7fff001fef3e = t429;
    *(uint8_t*)0x7fff001fef3d = t430;
    *(uint8_t*)0x7fff001fef3c = t431;
    *(uint8_t*)0x7fff001fef3b = t432;
    *(uint8_t*)0x7fff001fef3a = t433;
    *(uint8_t*)0x7fff001fef39 = t434;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t435;
    *(uint8_t*)0x7fff001fef46 = t436;
    *(uint8_t*)0x7fff001fef45 = t437;
    *(uint8_t*)0x7fff001fef44 = t438;
    *(uint8_t*)0x7fff001fef43 = t439;
    *(uint8_t*)0x7fff001fef42 = t440;
    *(uint8_t*)0x7fff001fef41 = t441;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t442;
    *(uint8_t*)0x7fff001fef66 = t443;
    *(uint8_t*)0x7fff001fef65 = t444;
    *(uint8_t*)0x7fff001fef64 = t445;
    *(uint8_t*)0x7fff001fef63 = t446;
    *(uint8_t*)0x7fff001fef62 = t447;
    *(uint8_t*)0x7fff001fef61 = t448;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t449;
    *(uint8_t*)0x7fff001fef96 = t450;
    *(uint8_t*)0x7fff001fef95 = t451;
    *(uint8_t*)0x7fff001fef94 = t452;
    *(uint8_t*)0x7fff001fef93 = t453;
    *(uint8_t*)0x7fff001fef92 = t454;
    *(uint8_t*)0x7fff001fef91 = t455;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14039cb11: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142303d01: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142303d12: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f37aa1: push rbp
    *(uint8_t*)0x7fff001fee37 = t442;
    *(uint8_t*)0x7fff001fee36 = t443;
    *(uint8_t*)0x7fff001fee35 = t444;
    *(uint8_t*)0x7fff001fee34 = t445;
    *(uint8_t*)0x7fff001fee33 = t446;
    *(uint8_t*)0x7fff001fee32 = t447;
    *(uint8_t*)0x7fff001fee31 = t448;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f37ace: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcd254be384560d07;

    // 0x141f37ae1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcd254be384560d08;

    // 0x141f37aea: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2829;

    // 0x141f37afb: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x141f37b08: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x141f37b37: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2922;

    // 0x141f37be5: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3054;

    // 0x141f37c12: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x141f37c44: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6ee5ce2a06f5a909;

    // 0x141f37c7d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3317;

    // 0x141f37cf3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3344;

    // 0x141f37d47: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f37d79: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3628;

    // 0x141f37db6: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v3708;

    // 0x141f37e02: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3770;

    // 0x141f37e0a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3789;

    // 0x141f37e16: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t470;
    *(uint8_t*)0x7fff001fedde = t471;
    *(uint8_t*)0x7fff001feddd = t472;
    *(uint8_t*)0x7fff001feddc = t473;
    *(uint8_t*)0x7fff001feddb = t474;
    *(uint8_t*)0x7fff001fedda = t475;
    *(uint8_t*)0x7fff001fedd9 = t476;
    *(uint64_t*)0x7fff001fedd8 = v3802;

    // 0x141f37e1f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t477;
    *(uint8_t*)0x7fff001fed66 = t478;
    *(uint8_t*)0x7fff001fed65 = t479;
    *(uint8_t*)0x7fff001fed64 = t480;
    *(uint8_t*)0x7fff001fed63 = t481;
    *(uint8_t*)0x7fff001fed62 = t482;
    *(uint8_t*)0x7fff001fed61 = t483;
    *(uint64_t*)0x7fff001fed60 = v3815;

    // 0x141f37e2e: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3828;

    // 0x141f37e3d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t484;
    *(uint8_t*)0x7fff001fed56 = t485;
    *(uint8_t*)0x7fff001fed55 = t486;
    *(uint8_t*)0x7fff001fed54 = t487;
    *(uint8_t*)0x7fff001fed53 = t488;
    *(uint8_t*)0x7fff001fed52 = t489;
    *(uint8_t*)0x7fff001fed51 = t490;
    *(uint64_t*)0x7fff001fed50 = v3841;

    // 0x141f37e4c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t491;
    *(uint8_t*)0x7fff001fed3e = t492;
    *(uint8_t*)0x7fff001fed3d = t493;
    *(uint8_t*)0x7fff001fed3c = t494;
    *(uint8_t*)0x7fff001fed3b = t495;
    *(uint8_t*)0x7fff001fed3a = t496;
    *(uint8_t*)0x7fff001fed39 = t497;
    *(uint64_t*)0x7fff001fed38 = v3854;

    // 0x141f37e5b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t498;
    *(uint8_t*)0x7fff001fed6e = t499;
    *(uint8_t*)0x7fff001fed6d = t500;
    *(uint8_t*)0x7fff001fed6c = t501;
    *(uint8_t*)0x7fff001fed6b = t502;
    *(uint8_t*)0x7fff001fed6a = t503;
    *(uint8_t*)0x7fff001fed69 = t504;
    *(uint64_t*)0x7fff001fed68 = v3867;

    // 0x141f37e6a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t505;
    *(uint8_t*)0x7fff001fed46 = t506;
    *(uint8_t*)0x7fff001fed45 = t507;
    *(uint8_t*)0x7fff001fed44 = t508;
    *(uint8_t*)0x7fff001fed43 = t509;
    *(uint8_t*)0x7fff001fed42 = t510;
    *(uint8_t*)0x7fff001fed41 = t511;
    *(uint64_t*)0x7fff001fed40 = v3880;

    // 0x141f37e9c: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141f37ef5: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4026;

    // 0x141f37eff: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4041;

    // 0x141f37f09: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t512;
    *(uint8_t*)0x7fff001fed7e = t513;
    *(uint8_t*)0x7fff001fed7d = t514;
    *(uint8_t*)0x7fff001fed7c = t515;
    *(uint8_t*)0x7fff001fed7b = t516;
    *(uint8_t*)0x7fff001fed7a = t517;
    *(uint8_t*)0x7fff001fed79 = t518;
    *(uint64_t*)0x7fff001fed78 = v4060;

    // 0x141f37f25: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4102;

    // 0x141f37f6a: mov dword ptr [rbp - 0x64], edx
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141f37fb5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8d8f32fccf5213c1;

    // 0x141f37fbb: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141f37fc3: mov dword ptr [rbp - 0x6c], ecx
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x141f37fc9: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3897;

    // 0x141f3804b: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141f380c9: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4621;

    // 0x141f38172: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4812;

    // 0x141f38181: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4841;

    // 0x141f381fa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4983;

    // 0x141f3827e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5142;

    // 0x141f3829e: mov dword ptr [rbp - 0x5c], eax
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x141f382d0: mov qword ptr [r15 + rcx], r13
    *(uint64_t*)0x7fff001fed90 = v4715;

    // 0x141f383ab: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5513;

    // 0x141f383d0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5571;

    // 0x141f3847f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5569;

    // 0x141f3849a: test r10, r10
    *(bytes<0>*)<sym> = v5342;

    // 0x141f384a7: cmp qword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = v4621;

    // 0x141f384ec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t519;
    *(uint8_t*)0x7fff001fedde = t520;
    *(uint8_t*)0x7fff001feddd = t521;
    *(uint8_t*)0x7fff001feddc = t522;
    *(uint8_t*)0x7fff001feddb = t523;
    *(uint8_t*)0x7fff001fedda = t524;
    *(uint8_t*)0x7fff001fedd9 = t525;
    *(uint64_t*)0x7fff001fedd8 = v5959;

    // 0x141f384fc: mov eax, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x141f384ff: and eax, edx
    *(bytes<0>*)<sym> = t527;

    // 0x141f38501: add eax, eax
    *(bytes<0>*)<sym> = t528;

    // 0x141f38503: lea r15d, [r9 + rdx]
    *(bytes<0>*)<sym> = t529;

    // 0x141f3850c: and r15d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x141f3850f: neg eax
    *(bytes<0>*)<sym> = t531;

    // 0x141f38511: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t532;

    // 0x141f38515: add edi, 0x1582418
    *(bytes<0>*)<sym> = t533;

    // 0x141f3851b: and edi, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x141f3852b: and r10d, 0xc5dcb2
    *(bytes<0>*)<sym> = t535;

    // 0x141f38535: cmp r15d, edx
    *(bytes<0>*)<sym> = t536;

    // 0x141f3853f: cmp edi, r15d
    *(bytes<0>*)<sym> = t537;

    // 0x141f38546: add ecx, r14d
    *(bytes<0>*)<sym> = t538;

    // 0x141f3854f: lea r12d, [rcx + r15]
    *(bytes<0>*)<sym> = t539;

    // 0x141f38556: and edx, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x141f38558: sub r12d, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x141f3855b: sub r12d, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x141f3855e: and ebx, r12d
    *(bytes<0>*)<sym> = t543;

    // 0x141f38573: and r9d, 0xa0f
    *(bytes<0>*)<sym> = t544;

    // 0x141f3857c: cmp edx, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x141f38585: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t546;

    // 0x141f3858f: and r12d, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x141f38592: or r12d, eax
    *(bytes<0>*)<sym> = t548;

    // 0x141f38597: cmp ebx, edx
    *(bytes<0>*)<sym> = t549;

    // 0x141f385a4: mov qword ptr [r14], rcx
    *(uint64_t*)0x7fff001fee40 = v6258;

    // 0x141f385a7: mov qword ptr [r14 + 8], r8
    *(uint64_t*)0x7fff001fee48 = v5805;

    // 0x141f385af: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t550;
    *(uint8_t*)0x7fff001fee76 = t551;
    *(uint8_t*)0x7fff001fee75 = t552;
    *(uint8_t*)0x7fff001fee74 = t553;
    *(uint8_t*)0x7fff001fee73 = t554;
    *(uint8_t*)0x7fff001fee72 = t555;
    *(uint8_t*)0x7fff001fee71 = t556;
    *(uint64_t*)0x7fff001fee70 = v6282;

    // 0x141f385b8: or r10d, r11d
    *(bytes<0>*)<sym> = t557;

    // 0x141f385be: and ecx, r11d
    *(bytes<0>*)<sym> = t558;

    // 0x141f385c1: or ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141f385c3: add ecx, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x141f385c6: add r12d, r13d
    *(bytes<0>*)<sym> = t561;

    // 0x141f385c9: sub r12d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x141f385d9: add r12d, 0x507
    *(bytes<0>*)<sym> = t563;

    // 0x141f385f8: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t564;
    *(uint8_t*)0x7fff001fef2e = t565;
    *(uint8_t*)0x7fff001fef2d = t566;
    *(uint8_t*)0x7fff001fef2c = t567;
    *(uint8_t*)0x7fff001fef2b = t568;
    *(uint8_t*)0x7fff001fef2a = t569;
    *(uint8_t*)0x7fff001fef29 = t570;
    *(uint64_t*)0x7fff001fef28 = v6403;

    // 0x141f386d4: mov qword ptr [r14 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6666;

    // 0x141f386f3: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v6701;

    // 0x141f38782: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6832;

    // 0x141f387cc: mov qword ptr [r14 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6917;

    // 0x142540ce4: push rbp
    *(uint8_t*)0x7fff001fee37 = t578;
    *(uint8_t*)0x7fff001fee36 = t579;
    *(uint8_t*)0x7fff001fee35 = t580;
    *(uint8_t*)0x7fff001fee34 = t581;
    *(uint8_t*)0x7fff001fee33 = t582;
    *(uint8_t*)0x7fff001fee32 = t583;
    *(uint8_t*)0x7fff001fee31 = t584;
    *(uint64_t*)0x7fff001fee30 = v7052;

    // 0x142540cff: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v7081;

    // 0x142540d18: cmp r10, rax
    *(bytes<0>*)<sym> = 0x277be32a1435bc59;

    // 0x142540d2d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x277be32a1435bc5a;

    // 0x142540d37: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7129;

    // 0x142540d73: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfd30b21fed75bdbb;

    // 0x142540d87: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfd30b21fed75bdbc;

    // 0x142540db8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7261;

    // 0x142540dc8: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xd38101d7d62dde86;

    // 0x142540dce: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7297;

    // 0x142540e02: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7220;

    // 0x142540e27: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7328;

    // 0x142540f04: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v7042;

    // 0x142540f41: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t585;
    *(uint8_t*)0x7fff001fee0e = t586;
    *(uint8_t*)0x7fff001fee0d = t587;
    *(uint8_t*)0x7fff001fee0c = t588;
    *(uint8_t*)0x7fff001fee0b = t589;
    *(uint8_t*)0x7fff001fee0a = t590;
    *(uint8_t*)0x7fff001fee09 = t591;
    *(uint64_t*)0x7fff001fee08 = v7735;

    // 0x142540f8e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t592;
    *(uint8_t*)0x7fff001fed2e = t593;
    *(uint8_t*)0x7fff001fed2d = t594;
    *(uint8_t*)0x7fff001fed2c = t595;
    *(uint8_t*)0x7fff001fed2b = t596;
    *(uint8_t*)0x7fff001fed2a = t597;
    *(uint8_t*)0x7fff001fed29 = t598;
    *(uint64_t*)0x7fff001fed28 = v7611;

    // 0x14254100e: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x55;
    *(uint8_t*)0x7fff001fedc6 = 0x93;
    *(uint8_t*)0x7fff001fedc5 = 0x27;
    *(uint8_t*)0x7fff001fedc4 = 0x5b;
    *(uint8_t*)0x7fff001fedc3 = 0x11;
    *(uint8_t*)0x7fff001fedc2 = 0x1a;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v7979;

    // 0x142541016: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0xcf;
    *(uint8_t*)0x7fff001fed86 = 0x16;
    *(uint8_t*)0x7fff001fed85 = 0xdf;
    *(uint8_t*)0x7fff001fed84 = 0xe1;
    *(uint8_t*)0x7fff001fed83 = 0xbf;
    *(uint8_t*)0x7fff001fed82 = 0x69;
    *(uint8_t*)0x7fff001fed81 = 0xbb;
    *(uint64_t*)0x7fff001fed80 = v7992;

    // 0x142541021: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t599;
    *(uint8_t*)0x7fff001fed6e = t600;
    *(uint8_t*)0x7fff001fed6d = t601;
    *(uint8_t*)0x7fff001fed6c = t602;
    *(uint8_t*)0x7fff001fed6b = t603;
    *(uint8_t*)0x7fff001fed6a = t604;
    *(uint8_t*)0x7fff001fed69 = t605;
    *(uint64_t*)0x7fff001fed68 = v8005;

    // 0x14254102c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t606;
    *(uint8_t*)0x7fff001fed96 = t607;
    *(uint8_t*)0x7fff001fed95 = t608;
    *(uint8_t*)0x7fff001fed94 = t609;
    *(uint8_t*)0x7fff001fed93 = t610;
    *(uint8_t*)0x7fff001fed92 = t611;
    *(uint8_t*)0x7fff001fed91 = t612;
    *(uint64_t*)0x7fff001fed90 = v8018;

    // 0x14254103a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = t613;
    *(uint8_t*)0x7fff001fed5e = t614;
    *(uint8_t*)0x7fff001fed5d = t615;
    *(uint8_t*)0x7fff001fed5c = t616;
    *(uint8_t*)0x7fff001fed5b = t617;
    *(uint8_t*)0x7fff001fed5a = t618;
    *(uint8_t*)0x7fff001fed59 = t619;
    *(uint64_t*)0x7fff001fed58 = v8031;

    // 0x142541048: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v8044;

    // 0x142541053: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t620;
    *(uint8_t*)0x7fff001fedde = t621;
    *(uint8_t*)0x7fff001feddd = t622;
    *(uint8_t*)0x7fff001feddc = t623;
    *(uint8_t*)0x7fff001feddb = t624;
    *(uint8_t*)0x7fff001fedda = t625;
    *(uint8_t*)0x7fff001fedd9 = t626;
    *(uint64_t*)0x7fff001fedd8 = v8057;

    // 0x14254105e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t627;
    *(uint8_t*)0x7fff001fed36 = t628;
    *(uint8_t*)0x7fff001fed35 = t629;
    *(uint8_t*)0x7fff001fed34 = t630;
    *(uint8_t*)0x7fff001fed33 = t631;
    *(uint8_t*)0x7fff001fed32 = t632;
    *(uint8_t*)0x7fff001fed31 = t633;
    *(uint64_t*)0x7fff001fed30 = v8070;

    // 0x14254106c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x7e;
    *(uint8_t*)0x7fff001fed66 = 0xc4;
    *(uint8_t*)0x7fff001fed65 = 0xa0;
    *(uint8_t*)0x7fff001fed64 = 0xfe;
    *(uint8_t*)0x7fff001fed63 = 0xc4;
    *(uint8_t*)0x7fff001fed62 = 0x72;
    *(uint8_t*)0x7fff001fed61 = 0x51;
    *(uint64_t*)0x7fff001fed60 = v8083;

    // 0x142541073: mov qword ptr [rdi + r13], r9
    *(uint64_t*)0x7fff001ff068 = v7381;

    // 0x14254108d: cmp rax, rcx
    *(bytes<0>*)<sym> = t634;

    // 0x14254109e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8144;

    // 0x1425410b3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8159;

    // 0x1425410c8: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8174;

    // 0x142541105: and edx, r14d
    *(bytes<0>*)<sym> = t635;

    // 0x1425411bc: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x7f;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xdf;
    *(uint8_t*)0x7fff001fed73 = 0xaf;
    *(uint8_t*)0x7fff001fed72 = 0x9b;
    *(uint8_t*)0x7fff001fed71 = 0xf7;
    *(uint64_t*)0x7fff001fed70 = v8436;

    // 0x1425411d6: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8320;

    // 0x142541212: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x2a;
    *(uint8_t*)0x7fff001fed7e = 0x5c;
    *(uint8_t*)0x7fff001fed7d = 0x8d;
    *(uint8_t*)0x7fff001fed7c = 0x5b;
    *(uint8_t*)0x7fff001fed7b = 0x5a;
    *(uint8_t*)0x7fff001fed7a = 0xf;
    *(uint8_t*)0x7fff001fed79 = 0xa5;
    *(uint64_t*)0x7fff001fed78 = v8538;

    // 0x14254122a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8562;

    // 0x14254125d: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x1a;
    *(uint8_t*)0x7fff001fed56 = 0x39;
    *(uint8_t*)0x7fff001fed55 = 0x4;
    *(uint8_t*)0x7fff001fed54 = 0x7e;
    *(uint8_t*)0x7fff001fed53 = 0x6;
    *(uint8_t*)0x7fff001fed52 = 0x7f;
    *(uint8_t*)0x7fff001fed51 = 0xe4;
    *(uint64_t*)0x7fff001fed50 = v8633;

    // 0x142541323: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa3;
    *(uint8_t*)0x7fff001feda6 = 0x37;
    *(uint8_t*)0x7fff001feda5 = 0xfd;
    *(uint8_t*)0x7fff001feda4 = 0x89;
    *(uint8_t*)0x7fff001feda3 = 0xd2;
    *(uint8_t*)0x7fff001feda2 = 0x64;
    *(uint8_t*)0x7fff001feda1 = 0x37;
    *(uint64_t*)0x7fff001feda0 = v8850;

    // 0x142541341: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x6;
    *(uint8_t*)0x7fff001fed9e = 0xd1;
    *(uint8_t*)0x7fff001fed9d = 0xa;
    *(uint8_t*)0x7fff001fed9c = 0xfd;
    *(uint8_t*)0x7fff001fed9b = 0xf3;
    *(uint8_t*)0x7fff001fed9a = 0x2d;
    *(uint8_t*)0x7fff001fed99 = 0xb;
    *(uint64_t*)0x7fff001fed98 = v8890;

    // 0x142541362: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8929;

    // 0x1425413b4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x35;
    *(uint8_t*)0x7fff001fedae = 0x2f;
    *(uint8_t*)0x7fff001fedad = 0xf4;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0x73;
    *(uint8_t*)0x7fff001fedaa = 0xc2;
    *(uint8_t*)0x7fff001feda9 = 0x4a;
    *(uint64_t*)0x7fff001feda8 = v9031;

    // 0x1425413ec: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9093;

    // 0x1425413fa: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x73;
    *(uint8_t*)0x7fff001fed8e = 0x3a;
    *(uint8_t*)0x7fff001fed8d = 0x31;
    *(uint8_t*)0x7fff001fed8c = 0x24;
    *(uint8_t*)0x7fff001fed8b = 0x47;
    *(uint8_t*)0x7fff001fed8a = 0x4b;
    *(uint8_t*)0x7fff001fed89 = 0x51;
    *(uint64_t*)0x7fff001fed88 = v9124;

    // 0x1425414e3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9392;

    // 0x14254152f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6b2d987dd4dfb2ae;

    // 0x14254159d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t636;
    *(uint8_t*)0x7fff001fee26 = t637;
    *(uint8_t*)0x7fff001fee25 = t638;
    *(uint8_t*)0x7fff001fee24 = t639;
    *(uint8_t*)0x7fff001fee23 = t640;
    *(uint8_t*)0x7fff001fee22 = t641;
    *(uint8_t*)0x7fff001fee21 = t642;
    *(uint64_t*)0x7fff001fee20 = v9641;

    // 0x1425415a8: mov edx, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x1425415aa: and edx, 0xadbd89be
    *(bytes<0>*)<sym> = t644;

    // 0x1425415cb: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v9695;

    // 0x142541603: and r11d, 0x2a173f97
    *(bytes<0>*)<sym> = t645;

    // 0x14254160a: cmp r9, r8
    *(bytes<0>*)<sym> = t646;

    // 0x14254160d: adc edi, 0
    *(bytes<0>*)<sym> = t647;

    // 0x142541613: cmp r9, rax
    *(bytes<0>*)<sym> = t648;

    // 0x142541616: sbb edi, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x142541619: add edi, 0x550b9fcb
    *(bytes<0>*)<sym> = t650;

    // 0x1425416a5: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9639;

    // 0x14254172f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v10171;

    // 0x14254176b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t651;
    *(uint8_t*)0x7fff001fee46 = t652;
    *(uint8_t*)0x7fff001fee45 = t653;
    *(uint8_t*)0x7fff001fee44 = t654;
    *(uint8_t*)0x7fff001fee43 = t655;
    *(uint8_t*)0x7fff001fee42 = t656;
    *(uint8_t*)0x7fff001fee41 = t657;
    *(uint64_t*)0x7fff001fee40 = v10239;

    // 0x14254176f: mov qword ptr [r12 + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v10004;

    // 0x142541774: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t658;
    *(uint8_t*)0x7fff001fee76 = t659;
    *(uint8_t*)0x7fff001fee75 = t660;
    *(uint8_t*)0x7fff001fee74 = t661;
    *(uint8_t*)0x7fff001fee73 = t662;
    *(uint8_t*)0x7fff001fee72 = t663;
    *(uint8_t*)0x7fff001fee71 = t664;
    *(uint64_t*)0x7fff001fee70 = v10203;

    // 0x142541779: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t665;
    *(uint8_t*)0x7fff001fee96 = t666;
    *(uint8_t*)0x7fff001fee95 = t667;
    *(uint8_t*)0x7fff001fee94 = t668;
    *(uint8_t*)0x7fff001fee93 = t669;
    *(uint8_t*)0x7fff001fee92 = t670;
    *(uint8_t*)0x7fff001fee91 = t671;
    *(uint64_t*)0x7fff001fee90 = v10153;

    // 0x142541816: mov qword ptr [r12 + 0x88], r13
    *(uint64_t*)0x7fff001feec8 = v10430;

    // 0x142541835: mov qword ptr [r12 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v10471;

    // 0x142541852: mov qword ptr [r12 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v10506;

    // 0x142541884: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10563;

    // 0x14254188c: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t672;
    *(uint8_t*)0x7fff001fefb6 = t673;
    *(uint8_t*)0x7fff001fefb5 = t674;
    *(uint8_t*)0x7fff001fefb4 = t675;
    *(uint8_t*)0x7fff001fefb3 = t676;
    *(uint8_t*)0x7fff001fefb2 = t677;
    *(uint8_t*)0x7fff001fefb1 = t678;
    *(uint64_t*)0x7fff001fefb0 = v10541;

    // 0x1425418db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10661;

    // 0x1425418fe: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10691;

    // 0x142541936: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10744;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10907;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t679;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2644;
    *(uint8_t*)0x7fff001ff076 = v2645;
    *(uint8_t*)0x7fff001ff075 = v2646;
    *(uint8_t*)0x7fff001ff074 = v2647;
    *(uint8_t*)0x7fff001ff073 = v2648;
    *(uint8_t*)0x7fff001ff072 = v2649;
    *(uint8_t*)0x7fff001ff071 = v2650;
    *(uint8_t*)0x7fff001ff070 = v2651;
    *(uint8_t*)0x7fff001ff06f = v10583;
    *(uint8_t*)0x7fff001ff06e = v10584;
    *(uint8_t*)0x7fff001ff06d = v10585;
    *(uint8_t*)0x7fff001ff06c = v10586;
    *(uint8_t*)0x7fff001ff06b = v10587;
    *(uint8_t*)0x7fff001ff06a = v10588;
    *(uint8_t*)0x7fff001ff069 = v10589;
    *(uint128_t*)0x7fff001ff068 = v10993;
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
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t680;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2535;
    *(uint8_t*)0x7fff001ff026 = v2536;
    *(uint8_t*)0x7fff001ff025 = v2537;
    *(uint8_t*)0x7fff001ff024 = v2538;
    *(uint8_t*)0x7fff001ff023 = v2539;
    *(uint8_t*)0x7fff001ff022 = v2540;
    *(uint8_t*)0x7fff001ff021 = v2541;
    *(uint8_t*)0x7fff001ff020 = v2542;
    *(uint8_t*)0x7fff001ff01f = v2524;
    *(uint8_t*)0x7fff001ff01e = v2525;
    *(uint8_t*)0x7fff001ff01d = v2526;
    *(uint8_t*)0x7fff001ff01c = v2527;
    *(uint8_t*)0x7fff001ff01b = v2528;
    *(uint8_t*)0x7fff001ff01a = v2529;
    *(uint8_t*)0x7fff001ff019 = v2530;
    *(uint128_t*)0x7fff001ff018 = v11144;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t681;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2494;
    *(uint8_t*)0x7fff001ff006 = v2495;
    *(uint8_t*)0x7fff001ff005 = v2496;
    *(uint8_t*)0x7fff001ff004 = v2497;
    *(uint8_t*)0x7fff001ff003 = v2498;
    *(uint8_t*)0x7fff001ff002 = v2499;
    *(uint8_t*)0x7fff001ff001 = v2500;
    *(uint8_t*)0x7fff001ff000 = v2501;
    *(uint8_t*)0x7fff001fefff = v2483;
    *(uint8_t*)0x7fff001feffe = v2484;
    *(uint8_t*)0x7fff001feffd = v2485;
    *(uint8_t*)0x7fff001feffc = v2486;
    *(uint8_t*)0x7fff001feffb = v2487;
    *(uint8_t*)0x7fff001feffa = v2488;
    *(uint8_t*)0x7fff001feff9 = v2489;
    *(uint128_t*)0x7fff001feff8 = v11205;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t682;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2472;
    *(uint8_t*)0x7fff001feff6 = v2473;
    *(uint8_t*)0x7fff001feff5 = v2474;
    *(uint8_t*)0x7fff001feff4 = v2475;
    *(uint8_t*)0x7fff001feff3 = v2476;
    *(uint8_t*)0x7fff001feff2 = v2477;
    *(uint8_t*)0x7fff001feff1 = v2478;
    *(uint8_t*)0x7fff001feff0 = v2479;
    *(uint8_t*)0x7fff001fefef = v10480;
    *(uint8_t*)0x7fff001fefee = v10481;
    *(uint8_t*)0x7fff001fefed = v10482;
    *(uint8_t*)0x7fff001fefec = v10483;
    *(uint8_t*)0x7fff001fefeb = v10484;
    *(uint8_t*)0x7fff001fefea = v10485;
    *(uint8_t*)0x7fff001fefe9 = v10486;
    *(uint128_t*)0x7fff001fefe8 = v11236;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t683;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v6412;
    *(uint8_t*)0x7fff001fefe6 = v6413;
    *(uint8_t*)0x7fff001fefe5 = v6414;
    *(uint8_t*)0x7fff001fefe4 = v6415;
    *(uint8_t*)0x7fff001fefe3 = v6416;
    *(uint8_t*)0x7fff001fefe2 = v6417;
    *(uint8_t*)0x7fff001fefe1 = v6418;
    *(uint8_t*)0x7fff001fefdf = v2431;
    *(uint8_t*)0x7fff001fefde = v2432;
    *(uint8_t*)0x7fff001fefdd = v2433;
    *(uint8_t*)0x7fff001fefdc = v2434;
    *(uint8_t*)0x7fff001fefdb = v2435;
    *(uint8_t*)0x7fff001fefda = v2436;
    *(uint8_t*)0x7fff001fefd9 = v2437;
    *(uint128_t*)0x7fff001fefd8 = v11267;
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
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x3d;
    *(uint128_t*)0x7fff001fefb8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef88 = 0x2;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t684;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2184;
    *(uint8_t*)0x7fff001fef56 = v2185;
    *(uint8_t*)0x7fff001fef55 = v2186;
    *(uint8_t*)0x7fff001fef54 = v2187;
    *(uint8_t*)0x7fff001fef53 = v2188;
    *(uint8_t*)0x7fff001fef52 = v2189;
    *(uint8_t*)0x7fff001fef51 = v2190;
    *(uint8_t*)0x7fff001fef4f = v10275;
    *(uint8_t*)0x7fff001fef4e = v10276;
    *(uint8_t*)0x7fff001fef4d = v10277;
    *(uint8_t*)0x7fff001fef4c = v10278;
    *(uint8_t*)0x7fff001fef4b = v10279;
    *(uint8_t*)0x7fff001fef4a = v10280;
    *(uint8_t*)0x7fff001fef49 = v10281;
    *(uint128_t*)0x7fff001fef48 = v11538;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x60;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x4;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t685;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2143;
    *(uint8_t*)0x7fff001fef36 = v2144;
    *(uint8_t*)0x7fff001fef35 = v2145;
    *(uint8_t*)0x7fff001fef34 = v2146;
    *(uint8_t*)0x7fff001fef33 = v2147;
    *(uint8_t*)0x7fff001fef32 = v2148;
    *(uint8_t*)0x7fff001fef31 = v2149;
    *(uint8_t*)0x7fff001fef2f = v10264;
    *(uint8_t*)0x7fff001fef2e = v10265;
    *(uint8_t*)0x7fff001fef2d = v10266;
    *(uint8_t*)0x7fff001fef2c = v10267;
    *(uint8_t*)0x7fff001fef2b = v10268;
    *(uint8_t*)0x7fff001fef2a = v10269;
    *(uint8_t*)0x7fff001fef29 = v10270;
    *(uint128_t*)0x7fff001fef28 = v11599;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t686;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v10253;
    *(uint8_t*)0x7fff001fef06 = v10254;
    *(uint8_t*)0x7fff001fef05 = v10255;
    *(uint8_t*)0x7fff001fef04 = v10256;
    *(uint8_t*)0x7fff001fef03 = v10257;
    *(uint8_t*)0x7fff001fef02 = v10258;
    *(uint8_t*)0x7fff001fef01 = v10259;
    *(uint8_t*)0x7fff001feeff = v10242;
    *(uint8_t*)0x7fff001feefe = v10243;
    *(uint8_t*)0x7fff001feefd = v10244;
    *(uint8_t*)0x7fff001feefc = v10245;
    *(uint8_t*)0x7fff001feefb = v10246;
    *(uint8_t*)0x7fff001feefa = v10247;
    *(uint8_t*)0x7fff001feef9 = v10248;
    *(uint128_t*)0x7fff001feef8 = v11690;

    // 0x141bc3646: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeff = t687;
    *(uint8_t*)0x7fff001feefe = t688;
    *(uint8_t*)0x7fff001feefd = t689;
    *(uint8_t*)0x7fff001feefc = t690;
    *(uint8_t*)0x7fff001feefb = t691;
    *(uint8_t*)0x7fff001feefa = t692;
    *(uint8_t*)0x7fff001feef9 = t693;
    *(uint64_t*)0x7fff001feef8 = v11745;

    // 0x141bc3657: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff09f = t694;
    *(uint8_t*)0x7fff001ff09e = t695;
    *(uint8_t*)0x7fff001ff09d = t696;
    *(uint8_t*)0x7fff001ff09c = t697;
    *(uint8_t*)0x7fff001ff09b = t698;
    *(uint8_t*)0x7fff001ff09a = t699;
    *(uint8_t*)0x7fff001ff099 = t700;
    *(uint64_t*)0x7fff001ff098 = v11766;

    // 0x142540ce4: push rbp
    *(uint8_t*)0x7fff001feee7 = t701;
    *(uint8_t*)0x7fff001feee6 = t702;
    *(uint8_t*)0x7fff001feee5 = t703;
    *(uint8_t*)0x7fff001feee4 = t704;
    *(uint8_t*)0x7fff001feee3 = t705;
    *(uint8_t*)0x7fff001feee2 = t706;
    *(uint8_t*)0x7fff001feee1 = t707;
    *(uint64_t*)0x7fff001feee0 = v10903;

    // 0x142540cff: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v11829;

    // 0x142540d18: cmp r10, rax
    *(bytes<0>*)<sym> = t708;

    // 0x142540d1e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001feedf = t709;
    *(uint8_t*)0x7fff001feedf = t709;

    // 0x142540d2d: cmp r10, rax
    *(bytes<0>*)<sym> = t710;

    // 0x142540d37: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001feeb0 = v11877;

    // 0x142540d73: cmp r10, rax
    *(bytes<0>*)<sym> = t711;

    // 0x142540d87: cmp r10, rax
    *(bytes<0>*)<sym> = t712;

    // 0x142540db8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001feecf = t713;
    *(uint8_t*)0x7fff001feece = t714;
    *(uint8_t*)0x7fff001feecd = t715;
    *(uint8_t*)0x7fff001feecc = t716;
    *(uint8_t*)0x7fff001feecb = t717;
    *(uint8_t*)0x7fff001feeca = t718;
    *(uint8_t*)0x7fff001feec9 = t719;
    *(uint64_t*)0x7fff001feec8 = v12009;

    // 0x142540dc8: cmp r10, rsi
    *(bytes<0>*)<sym> = t720;

    // 0x142540dce: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001feed0 = v12045;

    // 0x142540e02: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001feec0 = v11968;

    // 0x142540e27: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001feeaf = t721;
    *(uint8_t*)0x7fff001feeae = t722;
    *(uint8_t*)0x7fff001feead = t723;
    *(uint8_t*)0x7fff001feeac = t724;
    *(uint8_t*)0x7fff001feeab = t725;
    *(uint8_t*)0x7fff001feeaa = t726;
    *(uint8_t*)0x7fff001feea9 = t727;
    *(uint64_t*)0x7fff001feea8 = v12076;

    // 0x142540e44: movzx r8d, bl
    *(bytes<0>*)<sym> = t728;
    *(bytes<0>*)<sym> = t729;

    // 0x142540f04: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xee;
    *(uint64_t*)0x7fff001fee78 = v11722;

    // 0x142540f41: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001feeb8 = v12485;

    // 0x142540f8e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12361;

    // 0x14254100e: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fee77 = t730;
    *(uint8_t*)0x7fff001fee76 = t731;
    *(uint8_t*)0x7fff001fee75 = t732;
    *(uint8_t*)0x7fff001fee74 = t733;
    *(uint8_t*)0x7fff001fee73 = t734;
    *(uint8_t*)0x7fff001fee72 = t735;
    *(uint8_t*)0x7fff001fee71 = t736;
    *(uint64_t*)0x7fff001fee70 = v12729;

    // 0x142541016: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v12742;

    // 0x142541021: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fee1f = t737;
    *(uint8_t*)0x7fff001fee1e = t738;
    *(uint8_t*)0x7fff001fee1d = t739;
    *(uint8_t*)0x7fff001fee1c = t740;
    *(uint8_t*)0x7fff001fee1b = t741;
    *(uint8_t*)0x7fff001fee1a = t742;
    *(uint8_t*)0x7fff001fee19 = t743;
    *(uint64_t*)0x7fff001fee18 = v12755;

    // 0x14254102c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fee47 = t744;
    *(uint8_t*)0x7fff001fee46 = t745;
    *(uint8_t*)0x7fff001fee45 = t746;
    *(uint8_t*)0x7fff001fee44 = t747;
    *(uint8_t*)0x7fff001fee43 = t748;
    *(uint8_t*)0x7fff001fee42 = t749;
    *(uint8_t*)0x7fff001fee41 = t750;
    *(uint64_t*)0x7fff001fee40 = v12768;

    // 0x14254103a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12781;

    // 0x142541048: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12794;

    // 0x142541053: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v12807;

    // 0x14254105e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fede7 = t751;
    *(uint8_t*)0x7fff001fede6 = t752;
    *(uint8_t*)0x7fff001fede5 = t753;
    *(uint8_t*)0x7fff001fede4 = t754;
    *(uint8_t*)0x7fff001fede3 = t755;
    *(uint8_t*)0x7fff001fede2 = t756;
    *(uint8_t*)0x7fff001fede1 = t757;
    *(uint64_t*)0x7fff001fede0 = v12820;

    // 0x14254106c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12833;

    // 0x142541073: mov qword ptr [rdi + r13], r9
    *(uint8_t*)0x7fff001fedcf = t758;
    *(uint8_t*)0x7fff001fedce = t759;
    *(uint8_t*)0x7fff001fedcd = t760;
    *(uint8_t*)0x7fff001fedcc = t761;
    *(uint8_t*)0x7fff001fedcb = t762;
    *(uint8_t*)0x7fff001fedca = t763;
    *(uint8_t*)0x7fff001fedc9 = t764;
    *(uint64_t*)0x7fff001fedc8 = v12129;

    // 0x14254108d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x67b51ceb0785ad46;

    // 0x14254109e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fedf7 = t765;
    *(uint8_t*)0x7fff001fedf6 = t766;
    *(uint8_t*)0x7fff001fedf5 = t767;
    *(uint8_t*)0x7fff001fedf4 = t768;
    *(uint8_t*)0x7fff001fedf3 = t769;
    *(uint8_t*)0x7fff001fedf2 = t770;
    *(uint8_t*)0x7fff001fedf1 = t771;
    *(uint64_t*)0x7fff001fedf0 = v12894;

    // 0x1425410b3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fedef = t772;
    *(uint8_t*)0x7fff001fedee = t773;
    *(uint8_t*)0x7fff001feded = t774;
    *(uint8_t*)0x7fff001fedec = t775;
    *(uint8_t*)0x7fff001fedeb = t776;
    *(uint8_t*)0x7fff001fedea = t777;
    *(uint8_t*)0x7fff001fede9 = t778;
    *(uint64_t*)0x7fff001fede8 = v12909;

    // 0x1425410c8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee87 = t779;
    *(uint8_t*)0x7fff001fee86 = t780;
    *(uint8_t*)0x7fff001fee85 = t781;
    *(uint8_t*)0x7fff001fee84 = t782;
    *(uint8_t*)0x7fff001fee83 = t783;
    *(uint8_t*)0x7fff001fee82 = t784;
    *(uint8_t*)0x7fff001fee81 = t785;
    *(uint64_t*)0x7fff001fee80 = v12924;

    // 0x142541193: mov ebx, eax
    *(bytes<0>*)<sym> = t786;

    // 0x14254119b: mov r12d, eax
    *(bytes<0>*)<sym> = t786;

    // 0x1425411a5: and r12d, ebx
    *(bytes<0>*)<sym> = t787;

    // 0x1425411bc: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fee27 = t788;
    *(uint8_t*)0x7fff001fee26 = t789;
    *(uint8_t*)0x7fff001fee25 = t790;
    *(uint8_t*)0x7fff001fee24 = t791;
    *(uint8_t*)0x7fff001fee23 = t792;
    *(uint8_t*)0x7fff001fee22 = t793;
    *(uint8_t*)0x7fff001fee21 = t794;
    *(uint64_t*)0x7fff001fee20 = v13188;

    // 0x1425411d6: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fedff = t795;
    *(uint8_t*)0x7fff001fedfe = t796;
    *(uint8_t*)0x7fff001fedfd = t797;
    *(uint8_t*)0x7fff001fedfc = t798;
    *(uint8_t*)0x7fff001fedfb = t799;
    *(uint8_t*)0x7fff001fedfa = t800;
    *(uint8_t*)0x7fff001fedf9 = t801;
    *(uint64_t*)0x7fff001fedf8 = v13069;

    // 0x142541212: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fee2f = t802;
    *(uint8_t*)0x7fff001fee2e = t803;
    *(uint8_t*)0x7fff001fee2d = t804;
    *(uint8_t*)0x7fff001fee2c = t805;
    *(uint8_t*)0x7fff001fee2b = t806;
    *(uint8_t*)0x7fff001fee2a = t807;
    *(uint8_t*)0x7fff001fee29 = t808;
    *(uint64_t*)0x7fff001fee28 = v13290;

    // 0x142541221: movzx eax, sil
    *(bytes<0>*)<sym> = t809;
    *(bytes<0>*)<sym> = t810;

    // 0x142541225: and ecx, eax
    *(bytes<0>*)<sym> = t811;

    // 0x14254122a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001feeb7 = t812;
    *(uint8_t*)0x7fff001feeb6 = t813;
    *(uint8_t*)0x7fff001feeb5 = t814;
    *(uint8_t*)0x7fff001feeb4 = t815;
    *(uint8_t*)0x7fff001feeb3 = t816;
    *(uint8_t*)0x7fff001feeb2 = t817;
    *(uint8_t*)0x7fff001feeb1 = t818;
    *(uint64_t*)0x7fff001feeb0 = v13317;

    // 0x14254125d: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fee07 = t819;
    *(uint8_t*)0x7fff001fee06 = t820;
    *(uint8_t*)0x7fff001fee05 = t821;
    *(uint8_t*)0x7fff001fee04 = t822;
    *(uint8_t*)0x7fff001fee03 = t823;
    *(uint8_t*)0x7fff001fee02 = t824;
    *(uint8_t*)0x7fff001fee01 = t825;
    *(uint64_t*)0x7fff001fee00 = v13388;

    // 0x142541323: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee57 = 0xa3;
    *(uint8_t*)0x7fff001fee56 = 0x37;
    *(uint8_t*)0x7fff001fee55 = 0xfd;
    *(uint8_t*)0x7fff001fee54 = 0x89;
    *(uint8_t*)0x7fff001fee53 = 0xd2;
    *(uint8_t*)0x7fff001fee52 = 0x64;
    *(uint8_t*)0x7fff001fee51 = 0x37;
    *(uint64_t*)0x7fff001fee50 = v13605;

    // 0x142541341: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee4f = 0x6;
    *(uint8_t*)0x7fff001fee4e = 0xd1;
    *(uint8_t*)0x7fff001fee4d = 0xa;
    *(uint8_t*)0x7fff001fee4c = 0xfd;
    *(uint8_t*)0x7fff001fee4b = 0xf3;
    *(uint8_t*)0x7fff001fee4a = 0x2d;
    *(uint8_t*)0x7fff001fee49 = 0xb;
    *(uint64_t*)0x7fff001fee48 = v13645;

    // 0x142541348: mov eax, r14d
    *(bytes<0>*)<sym> = t826;

    // 0x14254135f: movzx eax, al
    *(bytes<0>*)<sym> = t827;
    *(bytes<0>*)<sym> = t828;

    // 0x142541362: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001feebf = t829;
    *(uint8_t*)0x7fff001feebe = t830;
    *(uint8_t*)0x7fff001feebd = t831;
    *(uint8_t*)0x7fff001feebc = t832;
    *(uint8_t*)0x7fff001feebb = t833;
    *(uint8_t*)0x7fff001feeba = t834;
    *(uint8_t*)0x7fff001feeb9 = t835;
    *(uint64_t*)0x7fff001feeb8 = v13687;

    // 0x1425413b4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee5f = 0x35;
    *(uint8_t*)0x7fff001fee5e = 0x2f;
    *(uint8_t*)0x7fff001fee5d = 0xf4;
    *(uint8_t*)0x7fff001fee5c = 0x29;
    *(uint8_t*)0x7fff001fee5b = 0x73;
    *(uint8_t*)0x7fff001fee5a = 0xc2;
    *(uint8_t*)0x7fff001fee59 = 0x4a;
    *(uint64_t*)0x7fff001fee58 = v13789;

    // 0x1425413ec: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v13851;

    // 0x1425413fa: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fee3f = 0x73;
    *(uint8_t*)0x7fff001fee3e = 0x3a;
    *(uint8_t*)0x7fff001fee3d = 0x31;
    *(uint8_t*)0x7fff001fee3c = 0x24;
    *(uint8_t*)0x7fff001fee3b = 0x47;
    *(uint8_t*)0x7fff001fee3a = 0x4b;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = v13882;

    // 0x1425414c2: mov ecx, r14d
    *(bytes<0>*)<sym> = t826;

    // 0x1425414e0: movzx ecx, cl
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x1425414e3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feec7 = t838;
    *(uint8_t*)0x7fff001feec6 = t839;
    *(uint8_t*)0x7fff001feec5 = t840;
    *(uint8_t*)0x7fff001feec4 = t841;
    *(uint8_t*)0x7fff001feec3 = t842;
    *(uint8_t*)0x7fff001feec2 = t843;
    *(uint8_t*)0x7fff001feec1 = t844;
    *(uint64_t*)0x7fff001feec0 = v14153;

    // 0x14254152f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6b2d987dd4dfb2ae;

    // 0x14254159d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001feed7 = t845;
    *(uint8_t*)0x7fff001feed6 = t846;
    *(uint8_t*)0x7fff001feed5 = t847;
    *(uint8_t*)0x7fff001feed4 = t848;
    *(uint8_t*)0x7fff001feed3 = t849;
    *(uint8_t*)0x7fff001feed2 = t850;
    *(uint8_t*)0x7fff001feed1 = t851;
    *(uint64_t*)0x7fff001feed0 = v14402;

    // 0x1425415a8: mov edx, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x1425415aa: and edx, 0xadbd89be
    *(bytes<0>*)<sym> = t853;

    // 0x1425415cb: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fee9f = t854;
    *(uint8_t*)0x7fff001fee9e = t855;
    *(uint8_t*)0x7fff001fee9d = t856;
    *(uint8_t*)0x7fff001fee9c = t857;
    *(uint8_t*)0x7fff001fee9b = t858;
    *(uint8_t*)0x7fff001fee9a = t859;
    *(uint8_t*)0x7fff001fee99 = t860;
    *(uint64_t*)0x7fff001fee98 = v14456;

    // 0x142541603: and r11d, 0x2a173f97
    *(bytes<0>*)<sym> = t861;

    // 0x14254160a: cmp r9, r8
    *(bytes<0>*)<sym> = t862;

    // 0x14254160d: adc edi, 0
    *(bytes<0>*)<sym> = t863;

    // 0x142541613: cmp r9, rax
    *(bytes<0>*)<sym> = t864;

    // 0x142541616: sbb edi, r11d
    *(bytes<0>*)<sym> = t865;

    // 0x142541619: add edi, 0x550b9fcb
    *(bytes<0>*)<sym> = t866;

    // 0x1425416a5: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v14400;

    // 0x1425416d3: mov esi, r12d
    *(bytes<0>*)<sym> = t867;

    // 0x142541728: movzx esi, r8b
    *(bytes<0>*)<sym> = t868;
    *(bytes<0>*)<sym> = t869;

    // 0x14254172f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001feea7 = t870;
    *(uint8_t*)0x7fff001feea6 = t871;
    *(uint8_t*)0x7fff001feea5 = t872;
    *(uint8_t*)0x7fff001feea4 = t873;
    *(uint8_t*)0x7fff001feea3 = t874;
    *(uint8_t*)0x7fff001feea2 = t875;
    *(uint8_t*)0x7fff001feea1 = t876;
    *(uint64_t*)0x7fff001feea0 = v14935;

    // 0x14254176b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeff = t877;
    *(uint8_t*)0x7fff001feefe = t878;
    *(uint8_t*)0x7fff001feefd = t879;
    *(uint8_t*)0x7fff001feefc = t880;
    *(uint8_t*)0x7fff001feefb = t881;
    *(uint8_t*)0x7fff001feefa = t882;
    *(uint8_t*)0x7fff001feef9 = t883;
    *(uint64_t*)0x7fff001feef8 = v15003;

    // 0x14254176f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fef07 = t884;
    *(uint8_t*)0x7fff001fef06 = t885;
    *(uint8_t*)0x7fff001fef05 = t886;
    *(uint8_t*)0x7fff001fef04 = t887;
    *(uint8_t*)0x7fff001fef03 = t888;
    *(uint8_t*)0x7fff001fef02 = t889;
    *(uint8_t*)0x7fff001fef01 = t890;
    *(uint64_t*)0x7fff001fef00 = v14765;

    // 0x142541774: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fef2f = t891;
    *(uint8_t*)0x7fff001fef2e = t892;
    *(uint8_t*)0x7fff001fef2d = t893;
    *(uint8_t*)0x7fff001fef2c = t894;
    *(uint8_t*)0x7fff001fef2b = t895;
    *(uint8_t*)0x7fff001fef2a = t896;
    *(uint8_t*)0x7fff001fef29 = t897;
    *(uint64_t*)0x7fff001fef28 = v14967;

    // 0x142541779: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fef4f = t898;
    *(uint8_t*)0x7fff001fef4e = t899;
    *(uint8_t*)0x7fff001fef4d = t900;
    *(uint8_t*)0x7fff001fef4c = t901;
    *(uint8_t*)0x7fff001fef4b = t902;
    *(uint8_t*)0x7fff001fef4a = t903;
    *(uint8_t*)0x7fff001fef49 = t904;
    *(uint64_t*)0x7fff001fef48 = v14915;

    // 0x142541808: movzx edx, dl
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x142541816: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001fef87 = t907;
    *(uint8_t*)0x7fff001fef86 = t908;
    *(uint8_t*)0x7fff001fef85 = t909;
    *(uint8_t*)0x7fff001fef84 = t910;
    *(uint8_t*)0x7fff001fef83 = t911;
    *(uint8_t*)0x7fff001fef82 = t912;
    *(uint8_t*)0x7fff001fef81 = t913;
    *(uint64_t*)0x7fff001fef80 = v15196;

    // 0x142541835: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fefef = t914;
    *(uint8_t*)0x7fff001fefee = t915;
    *(uint8_t*)0x7fff001fefed = t916;
    *(uint8_t*)0x7fff001fefec = t917;
    *(uint8_t*)0x7fff001fefeb = t918;
    *(uint8_t*)0x7fff001fefea = t919;
    *(uint8_t*)0x7fff001fefe9 = t920;
    *(uint64_t*)0x7fff001fefe8 = v15237;

    // 0x142541852: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001ff04f = t921;
    *(uint8_t*)0x7fff001ff04e = t922;
    *(uint8_t*)0x7fff001ff04d = t923;
    *(uint8_t*)0x7fff001ff04c = t924;
    *(uint8_t*)0x7fff001ff04b = t925;
    *(uint8_t*)0x7fff001ff04a = t926;
    *(uint8_t*)0x7fff001ff049 = t927;
    *(uint64_t*)0x7fff001ff048 = v15272;

    // 0x142541884: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001ff057 = t928;
    *(uint8_t*)0x7fff001ff056 = t929;
    *(uint8_t*)0x7fff001ff055 = t930;
    *(uint8_t*)0x7fff001ff054 = t931;
    *(uint8_t*)0x7fff001ff053 = t932;
    *(uint8_t*)0x7fff001ff052 = t933;
    *(uint8_t*)0x7fff001ff051 = t934;
    *(uint64_t*)0x7fff001ff050 = v15329;

    // 0x14254188c: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff06f = t935;
    *(uint8_t*)0x7fff001ff06e = t936;
    *(uint8_t*)0x7fff001ff06d = t937;
    *(uint8_t*)0x7fff001ff06c = t938;
    *(uint8_t*)0x7fff001ff06b = t939;
    *(uint8_t*)0x7fff001ff06a = t940;
    *(uint8_t*)0x7fff001ff069 = t941;
    *(uint64_t*)0x7fff001ff068 = v15307;

    // 0x1425418db: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff097 = t942;
    *(uint8_t*)0x7fff001ff096 = t943;
    *(uint8_t*)0x7fff001ff095 = t944;
    *(uint8_t*)0x7fff001ff094 = t945;
    *(uint8_t*)0x7fff001ff093 = t946;
    *(uint8_t*)0x7fff001ff092 = t947;
    *(uint8_t*)0x7fff001ff091 = t948;
    *(uint64_t*)0x7fff001ff090 = v15427;

    // 0x1425418fe: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff09f = t949;
    *(uint8_t*)0x7fff001ff09e = t950;
    *(uint8_t*)0x7fff001ff09d = t951;
    *(uint8_t*)0x7fff001ff09c = t952;
    *(uint8_t*)0x7fff001ff09b = t953;
    *(uint8_t*)0x7fff001ff09a = t954;
    *(uint8_t*)0x7fff001ff099 = t955;
    *(uint64_t*)0x7fff001ff098 = v15457;

    // 0x142541936: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff0a7 = t956;
    *(uint8_t*)0x7fff001ff0a6 = t957;
    *(uint8_t*)0x7fff001ff0a5 = t958;
    *(uint8_t*)0x7fff001ff0a4 = t959;
    *(uint8_t*)0x7fff001ff0a3 = t960;
    *(uint8_t*)0x7fff001ff0a2 = t961;
    *(uint8_t*)0x7fff001ff0a1 = t962;
    *(uint64_t*)0x7fff001ff0a0 = v15510;

    // 0x14045be11: call 0x14038d18e
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x40;
    *(uint8_t*)0x7fff001feef2 = 0x45;
    *(uint8_t*)0x7fff001feef1 = 0xbe;
    *(uint64_t*)0x7fff001feef0 = 0x14045be16;
```
