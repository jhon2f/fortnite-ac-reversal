# Devirtualized pseudocode — chain driver_14043f99b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043f99b` |
| seed | `0xcebdacf2d320c281` |
| insns_emulated | `4000` |
| expected_insns | `1154` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1417d7a47` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3543 |
| raw mem_writes | 3376 |
| stmts after lifting | 6919 |
| constant-only writes before fold | 4625 |
| constant-only writes after fold  | 4625 |
| byte-stores coalesced | 347 |
| stmts killed by DCE | 3772 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xc6096a40ae4d3199
   rdx = 0x1
   r12 = 0x7fff001fee40
   r13 = 0x378
   rsp = 0x7fff001fec88
   rip = 0x1417d7a49
```

## CSE common sub-expressions

```
    t1 = (v3501 + v3527)
    t2 = (v3578 * v3421)
    t3 = (v3595 & v3565)
    t4 = (v3580 >> 0x26)
    t5 = zext<?>(v3639)
    t6 = (v3640 << 0x26)
    t7 = (v3597 - v3655)
    t8 = (v3657 + v3648)
    t9 = (v3920 - v3486)
   t10 = (v4672 - v3922)
   t11 = (v4693 - v4668)
   t12 = (v4668 + v3922)
   t13 = (v4950 + v4942)
   t14 = (v4942 + v4685)
   t15 = (v4960 - v4980)
   t16 = (v4992 + v4970)
   t17 = (v4996 + v4994)
   t18 = (v5263 - v5082)
   t19 = (v5275 + v5265)
   t20 = (v5290 + v5282)
   t21 = (v5302 + v5265)
   t22 = (v5309 - v5317)
   t23 = (v5329 + v5321)
   t24 = (v5317 + v5082)
   t25 = (v5374 & v5363)
   t26 = zext<?>(v5412)
   t27 = (v5413 << 0x26)
   t28 = (v5382 - v5221)
   t29 = (v5439 + v5432)
   t30 = (v5916 ^ v5912)
   t31 = (v5918 * v5912)
   t32 = (v5929 >> 0x3c)
   t33 = (v5938 >> 0x20)
   t34 = (v5940 >> (zext<64>(extract<7:0>(v5931)) & 0x3f))
   t35 = (v5947 ^ v5925)
   t36 = (v5962 * v5912)
   t37 = (v5975 ^ v5973)
   t38 = (v5977 * v5973)
   t39 = (v5988 >> 0x3c)
   t40 = (v5997 >> 0x20)
   t41 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
   t42 = (v6006 ^ v5984)
   t43 = (v6013 * v5973)
   t44 = (v5969 ^ v6020)
   t45 = (v6031 ^ v6024)
   t46 = (v6042 ^ v6040)
   t47 = (v6044 * v6040)
   t48 = (v6055 >> 0x3c)
   t49 = (v6064 >> 0x20)
   t50 = (v6066 >> (zext<64>(extract<7:0>(v6057)) & 0x3f))
   t51 = (v6073 ^ v6051)
   t52 = (v6080 * v6040)
   t53 = (v6087 ^ v6020)
   t54 = (v6098 ^ v6091)
   t55 = (v6100 | v6033)
   t56 = concat(0x0, ((v6146 == 1) ? 0x1 : 0x0))
   t57 = (v6152 ^ v6150)
   t58 = (v6154 * v6150)
   t59 = (v6165 >> 0x3c)
   t60 = (v6174 >> 0x20)
   t61 = (v6176 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
   t62 = (v6183 ^ v6161)
   t63 = (v6190 * v6150)
   t64 = (v6204 ^ v6020)
   t65 = concat(0x0, ((v6230 == 1) ? 0x1 : 0x0))
   t66 = (v5914 ^ v6238)
   t67 = (v6240 * v6238)
   t68 = (v6251 >> 0x3c)
   t69 = (v6260 >> 0x20)
   t70 = (v6262 >> (zext<64>(extract<7:0>(v6253)) & 0x3f))
   t71 = (v6269 ^ v6247)
   t72 = (v6294 * v6238)
   t73 = (v6301 ^ v6020)
   t74 = (v6305 - v5954)
   t75 = (v6328 + v6320)
   t76 = (v6384 * v3421)
   t77 = (v6392 ^ v6390)
   t78 = (v6396 * v6390)
   t79 = (v6407 >> 0x3c)
   t80 = (v6416 >> 0x20)
   t81 = (v6418 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
   t82 = (v6425 ^ v6403)
   t83 = (v6441 ^ v6439)
   t84 = (v6443 * v6439)
   t85 = (v6454 >> 0x3c)
   t86 = (v6463 >> 0x20)
   t87 = (v6465 >> (zext<64>(extract<7:0>(v6456)) & 0x3f))
   t88 = (v6432 * v6390)
   t89 = (v6472 ^ v6450)
   t90 = (v6483 * v6439)
   t91 = (v6490 ^ v6479)
   t92 = (v6503 ^ v6501)
   t93 = (v6505 * v6501)
   t94 = (v6516 >> 0x3c)
   t95 = (v6525 >> 0x20)
   t96 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
   t97 = (v6541 ^ v6494)
   t98 = (v6534 ^ v6512)
   t99 = (v6550 * v6501)
  t100 = (v6557 ^ v6479)
  t101 = (v6568 ^ v6561)
  t102 = (v6570 | v6543)
  t103 = (v6586 ^ v6584)
  t104 = (v6601 * v6584)
  t105 = (v6612 >> 0x3c)
  t106 = (v6621 >> 0x20)
  t107 = (v6623 >> (zext<64>(extract<7:0>(v6614)) & 0x3f))
  t108 = (v6630 ^ v6608)
  t109 = (v6637 * v6584)
  t110 = (v6644 ^ v6479)
  t111 = (v6655 ^ v6648)
  t112 = (v6657 | v6577)
  t113 = concat(0x0, ((v6708 == 1) ? 0x1 : 0x0))
  t114 = (v6714 ^ v6712)
  t115 = (v6716 * v6712)
  t116 = (v6727 >> 0x3c)
  t117 = (v6736 >> 0x20)
  t118 = (v6738 >> (zext<64>(extract<7:0>(v6729)) & 0x3f))
  t119 = (v6745 ^ v6723)
  t120 = (v6763 * v6712)
  t121 = (v6770 ^ v6479)
  t122 = (v6792 - v5954)
  t123 = (v6826 + v6818)
  t124 = (v7325 - v7327)
  t125 = (v7329 + v7337)
  t126 = (v7373 - v7367)
  t127 = (v7329 - v7395)
  t128 = (v7337 + v7405)
  t129 = (v7439 + v7435)
  t130 = (v7345 + v7449)
  t131 = (v7459 - v7367)
  t132 = (v7686 ^ v7688)
  t133 = (v7690 * v7688)
  t134 = (v7701 >> 0x3c)
  t135 = (v7710 >> 0x20)
  t136 = (v7712 >> (zext<64>(extract<7:0>(v7703)) & 0x3f))
  t137 = (v7684 ^ v7732)
  t138 = (v7734 * v7732)
  t139 = (v7745 >> 0x3c)
  t140 = (v7754 >> 0x20)
  t141 = (v7756 >> (zext<64>(extract<7:0>(v7747)) & 0x3f))
  t142 = (v7719 ^ v7697)
  t143 = (v7770 * v7688)
  t144 = (v7763 ^ v7741)
  t145 = (v7781 * v7732)
  t146 = (v7788 ^ v7777)
  t147 = (v7799 ^ v7792)
  t148 = (v7808 * v7801)
  t149 = (v7814 + v7810)
  t150 = (v7850 + v7842)
  t151 = (v7938 * v7918)
  t152 = (v8038 * v8040)
  t153 = (v8356 - v8235)
  t154 = (v8376 + v8374)
  t155 = (v9656 - v9609)
  t156 = (v9677 - v9636)
  t157 = (v9739 + v9679)
  t158 = (v9609 - v9983)
  t159 = (v9636 + v9993)
  t160 = (v10227 + v10219)
  t161 = (v10229 + v10246)
  t162 = (v10275 ^ v10273)
  t163 = (v10279 * v10273)
  t164 = (v10290 >> 0x3c)
  t165 = (v10299 >> 0x20)
  t166 = (v10301 >> (zext<64>(extract<7:0>(v10292)) & 0x3f))
  t167 = (v10308 ^ v10286)
  t168 = (v10326 ^ v10324)
  t169 = (v10328 * v10324)
  t170 = (v10339 >> 0x3c)
  t171 = (v10348 >> 0x20)
  t172 = (v10350 >> (zext<64>(extract<7:0>(v10341)) & 0x3f))
  t173 = (v10322 * v10273)
  t174 = (v10357 ^ v10335)
  t175 = (v10368 * v10324)
  t176 = (v10375 ^ v10364)
  t177 = (v10388 ^ v10386)
  t178 = (v10401 * v10386)
  t179 = (v10412 >> 0x3c)
  t180 = (v10421 >> 0x20)
  t181 = (v10423 >> (zext<64>(extract<7:0>(v10414)) & 0x3f))
  t182 = (v10437 ^ v10379)
  t183 = (v10430 ^ v10408)
  t184 = (v10446 * v10386)
  t185 = (v10453 ^ v10364)
  t186 = (v10475 ^ v10457)
  t187 = (v10477 | v10439)
  t188 = concat(0x0, ((v10511 == 1) ? 0x1 : 0x0))
  t189 = (v10517 ^ v10515)
  t190 = (v10519 * v10515)
  t191 = (v10530 >> 0x3c)
  t192 = (v10539 >> 0x20)
  t193 = (v10541 >> (zext<64>(extract<7:0>(v10532)) & 0x3f))
  t194 = (v10548 ^ v10526)
  t195 = (v10555 * v10515)
  t196 = (v10562 ^ v10364)
  t197 = concat(0x0, ((v10581 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v10587)
  t199 = (v10682 * v10595)
  t200 = (v10684 + v9192)
  t201 = (v12828 & v12824)
  t202 = (v12837 + v12826)
  t203 = (v12839 & v12824)
  t204 = (v12854 >> 0x24)
  t205 = zext<?>(v12871)
  t206 = (v12872 << 0x24)
  t207 = (v12880 | v12847)
  t208 = (v12894 - v12887)
  t209 = (v12887 - v12904)
  t210 = (v12914 + v12906)
  t211 = (v14111 - v14104)
  t212 = (v14121 + v14113)
  t213 = (v14104 + v9985)
  t214 = (v15325 + v15317)
  t215 = (v15327 + v15358)
  t216 = (v18639 * v10807)
  t217 = (v18645 & v18647)
  t218 = (v18656 - v18494)
  t219 = (v18658 & v18647)
  t220 = (v18711 >> 0x28)
  t221 = zext<?>(v18728)
  t222 = zext<?>(v18745)
  t223 = zext<?>(v18756)
  t224 = zext<?>(v18764)
  t225 = (v18641 >> 0x3f)
  t226 = zext<?>(v18779)
  t227 = concat(extract<63:8>(v18780), (extract<7:0>(v18772) ^ extract<7:0>(v18764)))
  t228 = concat(extract<63:8>(v18780), ((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)))
  t229 = concat(extract<63:8>(v18780), (((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764)))
  t230 = (v18746 << 0x28)
  t231 = (v18803 | v18666)
  t232 = (v18819 ^ v18817)
  t233 = (v18821 * v18817)
  t234 = (v18832 >> 0x3c)
  t235 = (v18841 >> 0x20)
  t236 = (v18843 >> (zext<64>(extract<7:0>(v18834)) & 0x3f))
  t237 = (v18859 ^ v18857)
  t238 = (v18861 * v18857)
  t239 = (v18872 >> 0x3c)
  t240 = (v18881 >> 0x20)
  t241 = (v18883 >> (zext<64>(extract<7:0>(v18874)) & 0x3f))
  t242 = (v18850 ^ v18828)
  t243 = (v18897 * v18817)
  t244 = (v18890 ^ v18868)
  t245 = (v18908 * v18857)
  t246 = (v18915 ^ v18904)
  t247 = (v18926 ^ v18919)
  t248 = (v18937 ^ v18935)
  t249 = (v18939 * v18935)
  t250 = (v18950 >> 0x3c)
  t251 = (v18959 >> 0x20)
  t252 = (v18961 >> (zext<64>(extract<7:0>(v18952)) & 0x3f))
  t253 = (v18968 ^ v18946)
  t254 = (v18975 * v18935)
  t255 = (v18982 ^ v18904)
  t256 = (v18993 ^ v18986)
  t257 = (v18995 | v18928)
  t258 = (v18810 ^ v19009)
  t259 = (v19011 * v19009)
  t260 = (v19022 >> 0x3c)
  t261 = (v19031 >> 0x20)
  t262 = (v19033 >> (zext<64>(extract<7:0>(v19024)) & 0x3f))
  t263 = (v19040 ^ v19018)
  t264 = (v19047 * v19009)
  t265 = (v19054 ^ v18904)
  t266 = (v19065 ^ v19058)
  t267 = (v19067 | v19002)
  t268 = concat(extract<63:8>(v18780), ~((((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764))))
  t269 = concat(extract<63:8>(v19074), ((v19079 == 0) ? 0x1 : 0x0))
  t270 = concat(extract<63:8>(v19074), (((v19079 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764)))))
  t271 = zext<?>(v19092)
  t272 = concat(extract<63:8>(v19093), (extract<7:0>(v18772) ^ (((v19079 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764))))))
  t273 = concat(extract<63:8>(v19093), ((extract<7:0>(v18772) ^ (((v19079 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764))))) & extract<7:0>(v18772)))
  t274 = concat(extract<63:8>(v19093), (((extract<7:0>(v18772) ^ (((v19079 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764))))) & extract<7:0>(v18772)) ^ (((v19079 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764))))))
  t275 = zext<?>(v19127)
  t276 = (v19130 * v19128)
  t277 = (v19160 - v19132)
  t278 = (v19195 ^ v19193)
  t279 = (v19197 * v19193)
  t280 = (v19208 >> 0x3c)
  t281 = (v19217 >> 0x20)
  t282 = (v19219 >> (zext<64>(extract<7:0>(v19210)) & 0x3f))
  t283 = (v19235 + v19176)
  t284 = (v19226 ^ v19204)
  t285 = (v19262 * v19193)
  t286 = (v19269 ^ v10364)
  t287 = (v19291 + v19273)
  t288 = (v19293 * v10588)
  t289 = (v19331 - v19301)
  t290 = (v19612 - v19385)
  t291 = concat(extract<63:8>(v19622), 0x0)
  t292 = (v19733 - v19385)
  t293 = (v19756 + v19748)
  t294 = (v19770 ^ v19766)
  t295 = (v19772 * v19766)
  t296 = (v19783 >> 0x3c)
  t297 = (v19792 >> 0x20)
  t298 = (v19794 >> (zext<64>(extract<7:0>(v19785)) & 0x3f))
  t299 = (v19810 ^ v19808)
  t300 = (v19814 * v19808)
  t301 = (v19825 >> 0x3c)
  t302 = (v19834 >> 0x20)
  t303 = (v19836 >> (zext<64>(extract<7:0>(v19827)) & 0x3f))
  t304 = (v19801 ^ v19779)
  t305 = (v19850 * v19766)
  t306 = (v19843 ^ v19821)
  t307 = (v19861 * v19808)
  t308 = (v19868 ^ v19857)
  t309 = (v19879 ^ v19872)
  t310 = (v19890 ^ v19888)
  t311 = (v19892 * v19888)
  t312 = (v19903 >> 0x3c)
  t313 = (v19912 >> 0x20)
  t314 = (v19914 >> (zext<64>(extract<7:0>(v19905)) & 0x3f))
  t315 = (v19921 ^ v19899)
  t316 = (v19928 * v19888)
  t317 = (v19935 ^ v19857)
  t318 = (v19946 ^ v19939)
  t319 = (v19948 | v19881)
  t320 = (v19962 ^ v19964)
  t321 = (v19966 * v19964)
  t322 = (v19977 >> 0x3c)
  t323 = (v19986 >> 0x20)
  t324 = (v19988 >> (zext<64>(extract<7:0>(v19979)) & 0x3f))
  t325 = (v19995 ^ v19973)
  t326 = (v20002 * v19964)
  t327 = (v20009 ^ v19857)
  t328 = (v20020 ^ v20013)
  t329 = (v20065 - v20057)
  t330 = (v20022 | v19955)
  t331 = concat(0x33ac728898214f, ((v20086 == 1) ? 0x1 : 0x0))
  t332 = concat(extract<63:8>(v19857), 0x0)
  t333 = (v20159 - v20057)
  t334 = (v20193 + v20185)
  t335 = concat(extract<63:8>(v19857), ((v20086 == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v20211)
  t337 = (v19385 + v10768)
  t338 = concat(extract<63:8>(v20849), ~(v19126))
  t339 = concat(0x0, (0x1 | ~(v19126)))
  t340 = zext<?>(v20863)
  t341 = -(v20880)
  t342 = (v20918 + v20928)
  t343 = (v20922 + v20928)
  t344 = (v20960 * v20880)
  t345 = (0x2598b + (v21603 + v21605))
  t346 = (v21830 * v21832)
  t347 = (v21863 - v21601)
  t348 = (v21873 + v21601)
  t349 = (v21896 + v19273)
  t350 = (v21898 * v21906)
  t351 = (v21912 - v21908)
  t352 = (v21936 - v21928)
  t353 = (v21954 - v21952)
  t354 = (v21978 - v21970)
  t355 = (v21988 + v21980)
  t356 = (v21928 + v10768)
  t357 = (v22054 + v22046)
  t358 = (v22083 * v21906)
  t359 = (v22089 + v22085)
  t360 = (v21603 + v22103)
  t361 = (v22131 + v22123)
  t362 = (v22153 + v22145)
  t363 = (v22199 + v22191)
  t364 = (v22201 + v21607)
  t365 = concat(0x0, ((v22269 == 1) ? 0x1 : 0x0))
  t366 = concat(0x0, (((~(v22299) & ~(v22303)) == 1) ? 0x1 : 0x0))
  t367 = (v22320 ^ v22256)
  t368 = (v22346 + v22322)
  t369 = (v22362 + v22354)
  t370 = (v22364 * v22307)
  t371 = concat(0x0, (((~(v22401) & ~(v22405)) == 1) ? 0x1 : 0x0))
  t372 = (v22422 ^ v22256)
  t373 = (v22424 + v22442)
  t374 = (v22469 + v22461)
  t375 = zext<?>(v22513)
  t376 = zext<?>(v22516)
  t377 = zext<?>(v22531)
  t378 = zext<?>(v22534)
  t379 = zext<?>(v22543)
  t380 = zext<?>(v22553)
  t381 = zext<?>(v22556)
  t382 = zext<?>(v22565)
  t383 = (v22573 >> 0x18)
  t384 = (v22593 >> 0x18)
  t385 = zext<?>(v22613)
  t386 = zext<?>(v22616)
  t387 = concat(0x0, ((v22645 == 0) ? 0x1 : 0x0))
  t388 = concat(0x0, (((~(v22658) & ~(v22662)) == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v22666)
  t390 = zext<?>(v22677)
  t391 = zext<?>(v22699)
  t392 = (v22700 << 0x18)
  t393 = (v22566 | v22710)
  t394 = zext<?>(v22724)
  t395 = (v22732 >> 0x30)
  t396 = (v22490 >> 0x30)
  t397 = zext<?>(v22761)
  t398 = zext<?>(v22764)
  t399 = zext<?>(v22773)
  t400 = concat(0x0, (((~(v22790) & ~(v22794)) == 1) ? 0x1 : 0x0))
  t401 = concat(0x0, ((v22810 == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v22814)
  t403 = zext<?>(v22822)
  t404 = concat(0x0, ((v22849 == 0) ? 0x1 : 0x0))
  t405 = concat(0x0, ((v22849 == 1) ? 0x1 : 0x0))
  t406 = zext<?>(v22855)
  t407 = zext<?>(v22863)
  t408 = zext<?>(v22871)
  t409 = zext<?>(v22880)
  t410 = zext<?>(v22889)
  t411 = (v22890 << 0x30)
  t412 = (v22907 & v22905)
  t413 = (v22909 | v22898)
  t414 = (v22925 ^ v22923)
  t415 = (v22929 * v22923)
  t416 = (v22940 >> 0x3c)
  t417 = (v22949 >> 0x20)
  t418 = (v22951 >> (zext<64>(extract<7:0>(v22942)) & 0x3f))
  t419 = (v22958 ^ v22936)
  t420 = (v22965 * v22923)
  t421 = (v22978 ^ v22976)
  t422 = (v22980 * v22976)
  t423 = (v22991 >> 0x3c)
  t424 = (v23000 >> 0x20)
  t425 = (v23002 >> (zext<64>(extract<7:0>(v22993)) & 0x3f))
  t426 = (v23009 ^ v22987)
  t427 = (v23016 * v22976)
  t428 = (v23023 ^ v22972)
  t429 = concat(0x0, ((v23056 == 0) ? 0x1 : 0x0))
  t430 = concat(0x0, ((v23056 == 1) ? 0x1 : 0x0))
  t431 = (v23075 ^ v23073)
  t432 = (v23088 * v23073)
  t433 = (v23099 >> 0x3c)
  t434 = (v23108 >> 0x20)
  t435 = (v23110 >> (zext<64>(extract<7:0>(v23101)) & 0x3f))
  t436 = (v23117 ^ v23095)
  t437 = (v23124 * v23073)
  t438 = (v23131 ^ v22972)
  t439 = concat(0x0, ((v23164 == 0) ? 0x1 : 0x0))
  t440 = concat(0x0, ((v23164 == 1) ? 0x1 : 0x0))
  t441 = zext<?>(v23181)
  t442 = (v23198 ^ v23196)
  t443 = (v23200 * v23196)
  t444 = (v23211 >> 0x3c)
  t445 = (v23220 >> 0x20)
  t446 = (v23222 >> (zext<64>(extract<7:0>(v23213)) & 0x3f))
  t447 = (v23229 ^ v23207)
  t448 = (v23236 * v23196)
  t449 = (v23243 ^ v22972)
  t450 = concat(0x0, ((v23276 == 0) ? 0x1 : 0x0))
  t451 = concat(0x0, ((v23276 == 1) ? 0x1 : 0x0))
  t452 = (v23304 ^ v22256)
  t453 = (v23306 + v23313)
  t454 = (v23323 + v23315)
  t455 = zext<?>(v23584)
  t456 = (v23603 * v23585)
  t457 = (v23605 + v23609)
  t458 = (v23611 * v22407)
  t459 = (v23905 ^ v23907)
  t460 = (v23909 + v23313)
  t461 = (v23924 + v23916)
  t462 = extract<63:56>(v2048)
  t463 = extract<55:48>(v2048)
  t464 = extract<47:40>(v2048)
  t465 = extract<39:32>(v2048)
  t466 = extract<31:24>(v2048)
  t467 = extract<23:16>(v2048)
  t468 = extract<15:8>(v2048)
  t469 = extract<63:56>(v2050)
  t470 = extract<55:48>(v2050)
  t471 = extract<47:40>(v2050)
  t472 = extract<39:32>(v2050)
  t473 = extract<31:24>(v2050)
  t474 = extract<23:16>(v2050)
  t475 = extract<15:8>(v2050)
  t476 = extract<63:56>(v2054)
  t477 = extract<55:48>(v2054)
  t478 = extract<47:40>(v2054)
  t479 = extract<39:32>(v2054)
  t480 = extract<31:24>(v2054)
  t481 = extract<23:16>(v2054)
  t482 = extract<15:8>(v2054)
  t483 = extract<63:56>(v2058)
  t484 = extract<55:48>(v2058)
  t485 = extract<47:40>(v2058)
  t486 = extract<39:32>(v2058)
  t487 = extract<31:24>(v2058)
  t488 = extract<23:16>(v2058)
  t489 = extract<15:8>(v2058)
  t490 = extract<63:56>(v2056)
  t491 = extract<55:48>(v2056)
  t492 = extract<47:40>(v2056)
  t493 = extract<39:32>(v2056)
  t494 = extract<31:24>(v2056)
  t495 = extract<23:16>(v2056)
  t496 = extract<15:8>(v2056)
  t497 = extract<63:56>(v2051)
  t498 = extract<55:48>(v2051)
  t499 = extract<47:40>(v2051)
  t500 = extract<39:32>(v2051)
  t501 = extract<31:24>(v2051)
  t502 = extract<23:16>(v2051)
  t503 = extract<15:8>(v2051)
  t504 = extract<63:56>(v2053)
  t505 = extract<55:48>(v2053)
  t506 = extract<47:40>(v2053)
  t507 = extract<39:32>(v2053)
  t508 = extract<31:24>(v2053)
  t509 = extract<23:16>(v2053)
  t510 = extract<15:8>(v2053)
  t511 = extract<63:56>(v2055)
  t512 = extract<55:48>(v2055)
  t513 = extract<47:40>(v2055)
  t514 = extract<39:32>(v2055)
  t515 = extract<31:24>(v2055)
  t516 = extract<23:16>(v2055)
  t517 = extract<15:8>(v2055)
  t518 = extract<63:56>(v2057)
  t519 = extract<55:48>(v2057)
  t520 = extract<47:40>(v2057)
  t521 = extract<39:32>(v2057)
  t522 = extract<31:24>(v2057)
  t523 = extract<23:16>(v2057)
  t524 = extract<15:8>(v2057)
  t525 = extract<63:56>(v2403)
  t526 = extract<55:48>(v2403)
  t527 = extract<47:40>(v2403)
  t528 = extract<39:32>(v2403)
  t529 = extract<31:24>(v2403)
  t530 = extract<23:16>(v2403)
  t531 = extract<15:8>(v2403)
  t532 = extract<63:56>(v2059)
  t533 = extract<55:48>(v2059)
  t534 = extract<47:40>(v2059)
  t535 = extract<39:32>(v2059)
  t536 = extract<31:24>(v2059)
  t537 = extract<23:16>(v2059)
  t538 = extract<15:8>(v2059)
  t539 = extract<63:56>(v2049)
  t540 = extract<55:48>(v2049)
  t541 = extract<47:40>(v2049)
  t542 = extract<39:32>(v2049)
  t543 = extract<31:24>(v2049)
  t544 = extract<23:16>(v2049)
  t545 = extract<15:8>(v2049)
  t546 = extract<63:56>(v3421)
  t547 = extract<55:48>(v3421)
  t548 = extract<47:40>(v3421)
  t549 = extract<39:32>(v3421)
  t550 = extract<31:24>(v3421)
  t551 = extract<23:16>(v3421)
  t552 = extract<15:8>(v3421)
  t553 = extract<63:56>(v3460)
  t554 = extract<55:48>(v3460)
  t555 = extract<47:40>(v3460)
  t556 = extract<39:32>(v3460)
  t557 = extract<31:24>(v3460)
  t558 = extract<23:16>(v3460)
  t559 = extract<15:8>(v3460)
  t560 = extract<63:56>(v3473)
  t561 = extract<55:48>(v3473)
  t562 = extract<47:40>(v3473)
  t563 = extract<39:32>(v3473)
  t564 = extract<31:24>(v3473)
  t565 = extract<23:16>(v3473)
  t566 = extract<15:8>(v3473)
  t567 = extract<63:56>(v3488)
  t568 = extract<55:48>(v3488)
  t569 = extract<47:40>(v3488)
  t570 = extract<39:32>(v3488)
  t571 = extract<31:24>(v3488)
  t572 = extract<23:16>(v3488)
  t573 = extract<15:8>(v3488)
  t574 = extract<63:56>(v3546)
  t575 = extract<55:48>(v3546)
  t576 = extract<47:40>(v3546)
  t577 = extract<39:32>(v3546)
  t578 = extract<31:24>(v3546)
  t579 = extract<23:16>(v3546)
  t580 = extract<15:8>(v3546)
  t581 = extract<63:56>(v3580)
  t582 = extract<55:48>(v3580)
  t583 = extract<47:40>(v3580)
  t584 = extract<39:32>(v3580)
  t585 = extract<31:24>(v3580)
  t586 = extract<23:16>(v3580)
  t587 = extract<15:8>(v3580)
  t588 = extract<63:56>(v3613)
  t589 = extract<55:48>(v3613)
  t590 = extract<47:40>(v3613)
  t591 = extract<39:32>(v3613)
  t592 = extract<31:24>(v3613)
  t593 = extract<23:16>(v3613)
  t594 = extract<15:8>(v3613)
  t595 = (extract<31:0>(v3613) + zext<?>(v3633))
  t596 = extract<63:56>(v3924)
  t597 = extract<55:48>(v3924)
  t598 = extract<47:40>(v3924)
  t599 = extract<39:32>(v3924)
  t600 = extract<31:24>(v3924)
  t601 = extract<23:16>(v3924)
  t602 = extract<15:8>(v3924)
  t603 = extract<63:56>(v3922)
  t604 = extract<55:48>(v3922)
  t605 = extract<47:40>(v3922)
  t606 = extract<39:32>(v3922)
  t607 = extract<31:24>(v3922)
  t608 = extract<23:16>(v3922)
  t609 = extract<15:8>(v3922)
  t610 = extract<63:56>(v4994)
  t611 = extract<55:48>(v4994)
  t612 = extract<47:40>(v4994)
  t613 = extract<39:32>(v4994)
  t614 = extract<31:24>(v4994)
  t615 = extract<23:16>(v4994)
  t616 = extract<15:8>(v4994)
  t617 = (extract<31:0>(v3613) + zext<?>(v5406))
  t618 = extract<63:56>(v5351)
  t619 = extract<55:48>(v5351)
  t620 = extract<47:40>(v5351)
  t621 = extract<39:32>(v5351)
  t622 = extract<31:24>(v5351)
  t623 = extract<23:16>(v5351)
  t624 = extract<15:8>(v5351)
  t625 = (v6208 - v6215)
  t626 = extract<63:56>(v6394)
  t627 = extract<55:48>(v6394)
  t628 = extract<47:40>(v6394)
  t629 = extract<39:32>(v6394)
  t630 = extract<31:24>(v6394)
  t631 = extract<23:16>(v6394)
  t632 = extract<15:8>(v6394)
  t633 = extract<63:56>(v6774)
  t634 = extract<55:48>(v6774)
  t635 = extract<47:40>(v6774)
  t636 = extract<39:32>(v6774)
  t637 = extract<31:24>(v6774)
  t638 = extract<23:16>(v6774)
  t639 = extract<15:8>(v6774)
  t640 = extract<63:56>((v3488 - v8040))
  t641 = extract<55:48>((v3488 - v8040))
  t642 = extract<47:40>((v3488 - v8040))
  t643 = extract<39:32>((v3488 - v8040))
  t644 = extract<31:24>((v3488 - v8040))
  t645 = extract<23:16>((v3488 - v8040))
  t646 = extract<15:8>((v3488 - v8040))
  t647 = (v3488 - v8040)
  t648 = extract<63:56>(v7973)
  t649 = extract<55:48>(v7973)
  t650 = extract<47:40>(v7973)
  t651 = extract<39:32>(v7973)
  t652 = extract<31:24>(v7973)
  t653 = extract<23:16>(v7973)
  t654 = extract<15:8>(v7973)
  t655 = extract<63:56>(v8050)
  t656 = extract<55:48>(v8050)
  t657 = extract<47:40>(v8050)
  t658 = extract<39:32>(v8050)
  t659 = extract<31:24>(v8050)
  t660 = extract<23:16>(v8050)
  t661 = extract<15:8>(v8050)
  t662 = extract<63:56>(v8337)
  t663 = extract<55:48>(v8337)
  t664 = extract<47:40>(v8337)
  t665 = extract<39:32>(v8337)
  t666 = extract<31:24>(v8337)
  t667 = extract<23:16>(v8337)
  t668 = extract<15:8>(v8337)
  t669 = extract<63:56>(v8681)
  t670 = extract<55:48>(v8681)
  t671 = extract<47:40>(v8681)
  t672 = extract<39:32>(v8681)
  t673 = extract<31:24>(v8681)
  t674 = extract<23:16>(v8681)
  t675 = extract<15:8>(v8681)
  t676 = extract<63:56>(v8657)
  t677 = extract<55:48>(v8657)
  t678 = extract<47:40>(v8657)
  t679 = extract<39:32>(v8657)
  t680 = extract<31:24>(v8657)
  t681 = extract<23:16>(v8657)
  t682 = extract<15:8>(v8657)
  t683 = extract<63:56>(v8665)
  t684 = extract<55:48>(v8665)
  t685 = extract<47:40>(v8665)
  t686 = extract<39:32>(v8665)
  t687 = extract<31:24>(v8665)
  t688 = extract<23:16>(v8665)
  t689 = extract<15:8>(v8665)
  t690 = extract<63:56>(v8697)
  t691 = extract<55:48>(v8697)
  t692 = extract<47:40>(v8697)
  t693 = extract<39:32>(v8697)
  t694 = extract<31:24>(v8697)
  t695 = extract<23:16>(v8697)
  t696 = extract<15:8>(v8697)
  t697 = extract<63:56>(v8695)
  t698 = extract<55:48>(v8695)
  t699 = extract<47:40>(v8695)
  t700 = extract<39:32>(v8695)
  t701 = extract<31:24>(v8695)
  t702 = extract<23:16>(v8695)
  t703 = extract<15:8>(v8695)
  t704 = extract<63:56>(v8854)
  t705 = extract<55:48>(v8854)
  t706 = extract<47:40>(v8854)
  t707 = extract<39:32>(v8854)
  t708 = extract<31:24>(v8854)
  t709 = extract<23:16>(v8854)
  t710 = extract<15:8>(v8854)
  t711 = extract<63:56>(v8851)
  t712 = extract<55:48>(v8851)
  t713 = extract<47:40>(v8851)
  t714 = extract<39:32>(v8851)
  t715 = extract<31:24>(v8851)
  t716 = extract<23:16>(v8851)
  t717 = extract<15:8>(v8851)
  t718 = extract<63:56>(v8845)
  t719 = extract<55:48>(v8845)
  t720 = extract<47:40>(v8845)
  t721 = extract<39:32>(v8845)
  t722 = extract<31:24>(v8845)
  t723 = extract<23:16>(v8845)
  t724 = extract<15:8>(v8845)
  t725 = extract<63:56>(v8675)
  t726 = extract<55:48>(v8675)
  t727 = extract<47:40>(v8675)
  t728 = extract<39:32>(v8675)
  t729 = extract<31:24>(v8675)
  t730 = extract<23:16>(v8675)
  t731 = extract<15:8>(v8675)
  t732 = extract<63:56>(v8679)
  t733 = extract<55:48>(v8679)
  t734 = extract<47:40>(v8679)
  t735 = extract<39:32>(v8679)
  t736 = extract<31:24>(v8679)
  t737 = extract<23:16>(v8679)
  t738 = extract<15:8>(v8679)
  t739 = extract<63:56>(v8857)
  t740 = extract<55:48>(v8857)
  t741 = extract<47:40>(v8857)
  t742 = extract<39:32>(v8857)
  t743 = extract<31:24>(v8857)
  t744 = extract<23:16>(v8857)
  t745 = extract<15:8>(v8857)
  t746 = extract<63:56>(v8687)
  t747 = extract<55:48>(v8687)
  t748 = extract<47:40>(v8687)
  t749 = extract<39:32>(v8687)
  t750 = extract<31:24>(v8687)
  t751 = extract<23:16>(v8687)
  t752 = extract<15:8>(v8687)
  t753 = extract<63:56>(v9205)
  t754 = extract<55:48>(v9205)
  t755 = extract<47:40>(v9205)
  t756 = extract<39:32>(v9205)
  t757 = extract<31:24>(v9205)
  t758 = extract<23:16>(v9205)
  t759 = extract<15:8>(v9205)
  t760 = extract<63:56>(v8848)
  t761 = extract<55:48>(v8848)
  t762 = extract<47:40>(v8848)
  t763 = extract<39:32>(v8848)
  t764 = extract<31:24>(v8848)
  t765 = extract<23:16>(v8848)
  t766 = extract<15:8>(v8848)
  t767 = extract<63:56>(v8701)
  t768 = extract<55:48>(v8701)
  t769 = extract<47:40>(v8701)
  t770 = extract<39:32>(v8701)
  t771 = extract<31:24>(v8701)
  t772 = extract<23:16>(v8701)
  t773 = extract<15:8>(v8701)
  t774 = extract<63:56>(v9658)
  t775 = extract<55:48>(v9658)
  t776 = extract<47:40>(v9658)
  t777 = extract<39:32>(v9658)
  t778 = extract<31:24>(v9658)
  t779 = extract<23:16>(v9658)
  t780 = extract<15:8>(v9658)
  t781 = extract<63:56>(v9985)
  t782 = extract<55:48>(v9985)
  t783 = extract<47:40>(v9985)
  t784 = extract<39:32>(v9985)
  t785 = extract<31:24>(v9985)
  t786 = extract<23:16>(v9985)
  t787 = extract<15:8>(v9985)
  t788 = extract<63:56>(v10277)
  t789 = extract<55:48>(v10277)
  t790 = extract<47:40>(v10277)
  t791 = extract<39:32>(v10277)
  t792 = extract<31:24>(v10277)
  t793 = extract<23:16>(v10277)
  t794 = extract<15:8>(v10277)
  t795 = extract<63:56>(v10364)
  t796 = extract<55:48>(v10364)
  t797 = extract<47:40>(v10364)
  t798 = extract<39:32>(v10364)
  t799 = extract<31:24>(v10364)
  t800 = extract<23:16>(v10364)
  t801 = extract<15:8>(v10364)
  t802 = (v10566 - v10573)
  t803 = (extract<31:0>(v10585) & extract<31:0>(v10513))
  t804 = extract<63:56>(v10588)
  t805 = extract<55:48>(v10588)
  t806 = extract<47:40>(v10588)
  t807 = extract<39:32>(v10588)
  t808 = extract<31:24>(v10587)
  t809 = extract<23:16>(v10587)
  t810 = extract<15:8>(v10587)
  t811 = extract<63:56>(v10688)
  t812 = extract<55:48>(v10688)
  t813 = extract<47:40>(v10688)
  t814 = extract<39:32>(v10688)
  t815 = extract<31:24>(v10688)
  t816 = extract<23:16>(v10688)
  t817 = extract<15:8>(v10688)
  t818 = extract<63:56>(v10807)
  t819 = extract<55:48>(v10807)
  t820 = extract<47:40>(v10807)
  t821 = extract<39:32>(v10807)
  t822 = extract<31:24>(v10807)
  t823 = extract<23:16>(v10807)
  t824 = extract<15:8>(v10807)
  t825 = extract<63:56>(v10846)
  t826 = extract<55:48>(v10846)
  t827 = extract<47:40>(v10846)
  t828 = extract<39:32>(v10846)
  t829 = extract<31:24>(v10846)
  t830 = extract<23:16>(v10846)
  t831 = extract<15:8>(v10846)
  t832 = extract<63:56>(v10859)
  t833 = extract<55:48>(v10859)
  t834 = extract<47:40>(v10859)
  t835 = extract<39:32>(v10859)
  t836 = extract<31:24>(v10859)
  t837 = extract<23:16>(v10859)
  t838 = extract<15:8>(v10859)
  t839 = (v12847 - v12830)
  t840 = (extract<31:0>(v12856) + zext<?>(v12865))
  t841 = (v18666 - v18649)
  t842 = (extract<31:0>(v18713) + zext<?>(v18722))
  t843 = (v18728 + 0xffffffff)
  t844 = (v18745 >> 0x17)
  t845 = (v18756 & 0x1)
  t846 = extract<31:0>(v18772)
  t847 = (((extract<7:0>(v18772) ^ (((v19079 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764))))) & extract<7:0>(v18772)) ^ (((v19079 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v18772) ^ extract<7:0>(v18764)) & extract<7:0>(v18772)) ^ extract<7:0>(v18764)))))
  t848 = zext<?>(v19126)
  t849 = extract<63:56>(v19128)
  t850 = extract<55:48>(v19128)
  t851 = extract<47:40>(v19128)
  t852 = extract<39:32>(v19128)
  t853 = extract<31:24>(v19127)
  t854 = extract<23:16>(v19127)
  t855 = extract<15:8>(v19127)
  t856 = extract<63:56>(v19178)
  t857 = extract<55:48>(v19178)
  t858 = extract<47:40>(v19178)
  t859 = extract<39:32>(v19178)
  t860 = extract<31:24>(v19178)
  t861 = extract<23:16>(v19178)
  t862 = extract<15:8>(v19178)
  t863 = extract<63:56>(v19243)
  t864 = extract<55:48>(v19243)
  t865 = extract<47:40>(v19243)
  t866 = extract<39:32>(v19243)
  t867 = extract<31:24>(v19243)
  t868 = extract<23:16>(v19243)
  t869 = extract<15:8>(v19243)
  t870 = extract<63:56>(v19273)
  t871 = extract<55:48>(v19273)
  t872 = extract<47:40>(v19273)
  t873 = extract<39:32>(v19273)
  t874 = extract<31:24>(v19273)
  t875 = extract<23:16>(v19273)
  t876 = extract<15:8>(v19273)
  t877 = ((v20086 == 1) ? 0x1 : 0x0)
  t878 = zext<?>(v20210)
  t879 = extract<63:56>(v20326)
  t880 = extract<55:48>(v20326)
  t881 = extract<47:40>(v20326)
  t882 = extract<39:32>(v20326)
  t883 = extract<31:24>(v20326)
  t884 = extract<23:16>(v20326)
  t885 = extract<15:8>(v20326)
  t886 = (0x1 | ~(v19126))
  t887 = zext<?>(v20862)
  t888 = extract<63:56>(v21607)
  t889 = extract<55:48>(v21607)
  t890 = extract<47:40>(v21607)
  t891 = extract<39:32>(v21607)
  t892 = extract<31:24>(v21607)
  t893 = extract<23:16>(v21607)
  t894 = extract<15:8>(v21607)
  t895 = extract<63:56>(v21032)
  t896 = extract<55:48>(v21032)
  t897 = extract<47:40>(v21032)
  t898 = extract<39:32>(v21032)
  t899 = extract<31:24>(v21032)
  t900 = extract<23:16>(v21032)
  t901 = extract<15:8>(v21032)
  t902 = extract<63:56>(v21844)
  t903 = extract<55:48>(v21844)
  t904 = extract<47:40>(v21844)
  t905 = extract<39:32>(v21844)
  t906 = extract<31:24>(v21844)
  t907 = extract<23:16>(v21844)
  t908 = extract<15:8>(v21844)
  t909 = extract<63:56>(v21877)
  t910 = extract<55:48>(v21877)
  t911 = extract<47:40>(v21877)
  t912 = extract<39:32>(v21877)
  t913 = extract<31:24>(v21877)
  t914 = extract<23:16>(v21877)
  t915 = extract<15:8>(v21877)
  t916 = extract<63:56>(v22064)
  t917 = extract<55:48>(v22064)
  t918 = extract<47:40>(v22064)
  t919 = extract<39:32>(v22064)
  t920 = extract<31:24>(v22064)
  t921 = extract<23:16>(v22064)
  t922 = extract<15:8>(v22064)
  t923 = extract<63:56>(v22227)
  t924 = extract<55:48>(v22227)
  t925 = extract<47:40>(v22227)
  t926 = extract<39:32>(v22227)
  t927 = extract<31:24>(v22227)
  t928 = extract<23:16>(v22227)
  t929 = extract<15:8>(v22227)
  t930 = (v22256 - v22258)
  t931 = (v22256 - v22288)
  t932 = (v22256 - v22376)
  t933 = (v22256 - v22390)
  t934 = extract<63:56>(v22256)
  t935 = extract<55:48>(v22256)
  t936 = extract<47:40>(v22256)
  t937 = extract<39:32>(v22256)
  t938 = extract<31:24>(v22256)
  t939 = extract<23:16>(v22256)
  t940 = extract<15:8>(v22256)
  t941 = extract<63:56>(v22471)
  t942 = extract<55:48>(v22471)
  t943 = extract<47:40>(v22471)
  t944 = extract<39:32>(v22471)
  t945 = extract<31:24>(v22471)
  t946 = extract<23:16>(v22471)
  t947 = extract<15:8>(v22471)
  t948 = extract<31:0>(v22490)
  t949 = (v22513 & 0xffffff)
  t950 = extract<31:24>(v22516)
  t951 = extract<23:16>(v22516)
  t952 = extract<15:8>(v22516)
  t953 = -(v22531)
  t954 = (v22534 & 0xffffff)
  t955 = extract<31:0>(v22551)
  t956 = (v22553 - extract<31:0>(v22490))
  t957 = (v22556 & 0xffffff)
  t958 = extract<63:56>(v22551)
  t959 = extract<55:48>(v22551)
  t960 = extract<47:40>(v22551)
  t961 = extract<39:32>(v22551)
  t962 = extract<31:24>(v22551)
  t963 = extract<23:16>(v22551)
  t964 = extract<15:8>(v22551)
  t965 = extract<63:56>(v22490)
  t966 = extract<55:48>(v22490)
  t967 = extract<47:40>(v22490)
  t968 = extract<39:32>(v22490)
  t969 = extract<31:24>(v22490)
  t970 = extract<23:16>(v22490)
  t971 = extract<15:8>(v22490)
  t972 = extract<31:0>(v22606)
  t973 = (v22613 & 0xffffff)
  t974 = extract<31:24>(v22616)
  t975 = extract<23:16>(v22616)
  t976 = extract<15:8>(v22616)
  t977 = extract<7:0>(v22616)
  t978 = (v22543 - v22565)
  t979 = (extract<31:0>(v22586) + extract<31:0>(v22664))
  t980 = (v22666 - extract<31:0>(v22606))
  t981 = extract<63:56>(v22606)
  t982 = extract<55:48>(v22606)
  t983 = extract<47:40>(v22606)
  t984 = extract<39:32>(v22606)
  t985 = extract<31:24>(v22606)
  t986 = extract<23:16>(v22606)
  t987 = extract<15:8>(v22606)
  t988 = (v22677 - extract<31:0>(v22647))
  t989 = (v22699 & 0xffffff)
  t990 = extract<63:56>(v22741)
  t991 = extract<55:48>(v22741)
  t992 = extract<47:40>(v22741)
  t993 = extract<39:32>(v22741)
  t994 = extract<31:24>(v22741)
  t995 = extract<23:16>(v22741)
  t996 = extract<15:8>(v22741)
  t997 = extract<31:0>((v22686 + v22647))
  t998 = -(v22761)
  t999 = (v22764 & 0xffffff)
  t1000 = (v22773 - v22724)
  t1001 = (v22666 & 0xffffff)
  t1002 = (extract<31:0>(v22812) & extract<31:0>(v22664))
  t1003 = (v22814 | extract<31:0>(v22796))
  t1004 = (extract<31:0>(v22853) & extract<31:0>(v22647))
  t1005 = (v22855 | extract<31:0>(v22851))
  t1006 = (v22822 + extract<31:0>(v22734))
  t1007 = (v22863 + extract<31:0>(v22748))
  t1008 = (v22871 - v22880)
  t1009 = (v23027 - v23034)
  t1010 = extract<63:56>(v22927)
  t1011 = extract<55:48>(v22927)
  t1012 = extract<47:40>(v22927)
  t1013 = extract<39:32>(v22927)
  t1014 = extract<31:24>(v22927)
  t1015 = extract<23:16>(v22927)
  t1016 = extract<15:8>(v22927)
  t1017 = (v23135 - v23142)
  t1018 = (extract<31:0>(v23071) & extract<31:0>(v23179))
  t1019 = extract<31:24>(v23181)
  t1020 = extract<23:16>(v23181)
  t1021 = extract<15:8>(v23181)
  t1022 = extract<7:0>(v23181)
  t1023 = (v23247 - v23254)
  t1024 = extract<63:56>(v23344)
  t1025 = extract<55:48>(v23344)
  t1026 = extract<47:40>(v23344)
  t1027 = extract<39:32>(v23344)
  t1028 = extract<31:24>(v23344)
  t1029 = extract<23:16>(v23344)
  t1030 = extract<15:8>(v23344)
  t1031 = extract<63:56>(v23383)
  t1032 = extract<55:48>(v23383)
  t1033 = extract<47:40>(v23383)
  t1034 = extract<39:32>(v23383)
  t1035 = extract<31:24>(v23383)
  t1036 = extract<23:16>(v23383)
  t1037 = extract<15:8>(v23383)
  t1038 = extract<63:56>(v23422)
  t1039 = extract<55:48>(v23422)
  t1040 = extract<47:40>(v23422)
  t1041 = extract<39:32>(v23422)
  t1042 = extract<31:24>(v23422)
  t1043 = extract<23:16>(v23422)
  t1044 = extract<15:8>(v23422)
  t1045 = extract<63:56>(v23461)
  t1046 = extract<55:48>(v23461)
  t1047 = extract<47:40>(v23461)
  t1048 = extract<39:32>(v23461)
  t1049 = extract<31:24>(v23461)
  t1050 = extract<23:16>(v23461)
  t1051 = extract<15:8>(v23461)
  t1052 = (v23181 & extract<31:0>(v23291))
  t1053 = extract<63:56>(v23585)
  t1054 = extract<55:48>(v23585)
  t1055 = extract<47:40>(v23585)
  t1056 = extract<39:32>(v23585)
  t1057 = extract<31:24>(v23584)
  t1058 = extract<23:16>(v23584)
  t1059 = extract<15:8>(v23584)
  t1060 = extract<63:56>(v23619)
  t1061 = extract<55:48>(v23619)
  t1062 = extract<47:40>(v23619)
  t1063 = extract<39:32>(v23619)
  t1064 = extract<31:24>(v23619)
  t1065 = extract<23:16>(v23619)
  t1066 = extract<15:8>(v23619)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141df45fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414793a4: mov rbp, rsp
    rbp = v2770;

    // 0x1414793ae: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1414793b6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1414793c5: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1414793f1: mov rdi, rcx
    rdi = v2820;

    // 0x1414793f4: mov r10, rcx
    r10 = v2820;

    // 0x1414793f7: xor rdi, rsi
    rdi = v2822;

    // 0x1414793fe: mov rcx, rdi
    rcx = v2835;

    // 0x141479405: mov r8, rdi
    r8 = v2835;

    // 0x141479419: mov r9, r8
    r9 = v2879;

    // 0x141479426: mov rdi, r10
    rdi = v2826;

    // 0x141479429: mov r14, r10
    r14 = v2826;

    // 0x14147942c: xor rdi, rsi
    rdi = v2885;

    // 0x141479433: mov rcx, rdi
    rcx = v2898;

    // 0x14147943a: mov r8, rdi
    r8 = v2898;

    // 0x14147944e: mov r10, r9
    r10 = v2883;

    // 0x14147945e: mov r9, rcx
    r9 = v2949;

    // 0x141479472: mov rsi, r14
    rsi = v2889;

    // 0x141479479: xor rsi, rdi
    rsi = v2969;

    // 0x141479480: mov rcx, rsi
    rcx = v2991;

    // 0x141479487: mov r8, rsi
    r8 = v2991;

    // 0x1414794a9: mov r15, r10
    r15 = v2945;

    // 0x1414794c6: or rcx, r9
    rcx = v2956;

    // 0x1414794d7: mov r9, r14
    r9 = v2889;

    // 0x1414794da: xor r9, r8
    r9 = v3099;

    // 0x1414794e1: mov rcx, r9
    rcx = v3110;

    // 0x1414794e8: mov r10, r9
    r10 = v3110;

    // 0x14147951a: imul rsi, rcx
    rsi = v3031;

    // 0x14147951e: mov r15, rcx
    r15 = v3181;

    // 0x141479541: mov r14, r11
    r14 = v2807;

    // 0x14147957a: mov r8, r13
    r8 = v2792;

    // 0x14147959e: sub r8, rax
    r8 = v3333;

    // 0x1414795c5: add rsi, rax
    rsi = v3388;

    // 0x1414795cc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414795d7: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1414795ec: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1414795fb: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14147960a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141479619: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x141479621: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141479630: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141479664: add r9, rax
    r9 = t1;

    // 0x141479678: mov r9, rdi
    r9 = v3503;

    // 0x14147967b: mov rdx, rdi
    rdx = v3503;

    // 0x14147968b: imul rdi, r8
    rdi = t2;

    // 0x141479693: lea rax, [r9 + rdi]
    rax = v3580;

    // 0x141479697: and rax, rsi
    rax = t3;

    // 0x14147969a: mov rsi, r9
    rsi = v3567;

    // 0x1414796a1: shr rdi, 0x26
    rdi = t4;

    // 0x1414796af: adc esi, edi
    rsi = t5;

    // 0x1414796b1: shl rsi, 0x26
    rsi = t6;

    // 0x1414796b9: sub rax, rdi
    rax = t7;

    // 0x1414796bc: add rax, rsi
    rax = t8;

    // 0x1414796d6: sub rsi, r9
    rsi = v3682;

    // 0x14147970f: imul rdx, r15
    rdx = v3711;

    // 0x141479713: mov rcx, rdi
    rcx = v3655;

    // 0x141479716: sub rcx, r9
    rcx = v3784;

    // 0x141479720: sub rsi, r9
    rsi = v3761;

    // 0x141479726: add rdx, r9
    rdx = v3780;

    // 0x14147972d: add rdx, rcx
    rdx = v3829;

    // 0x141479730: sub rsi, rcx
    rsi = v3821;

    // 0x14147977b: mov rbx, r11
    rbx = v3486;

    // 0x14147977e: sub rcx, r11
    rcx = t9;

    // 0x141479781: mov r11, rcx
    r11 = v3924;

    // 0x141479799: mov rcx, rdx
    rcx = v3899;

    // 0x1414797a8: mov r8, rdx
    r8 = v3899;

    // 0x1414797ab: mov r9, rdx
    r9 = v3899;

    // 0x1414797bf: mov rdx, rax
    rdx = v3945;

    // 0x1414797dd: mov r8, r9
    r8 = v3984;

    // 0x141479828: mov rdx, r12
    rdx = v4173;

    // 0x141479832: mov rcx, rdx
    rcx = v4191;

    // 0x141479839: mov rsi, rdx
    rsi = v4191;

    // 0x141479846: mov r8, rsi
    r8 = v4220;

    // 0x141479853: mov rsi, r12
    rsi = v4173;

    // 0x14147985d: mov rcx, rsi
    rcx = v4240;

    // 0x141479864: mov rdi, rsi
    rdi = v4240;

    // 0x14147989c: mov rsi, r12
    rsi = v4173;

    // 0x1414798a6: mov rcx, rsi
    rcx = v4331;

    // 0x1414798ad: mov rdi, rsi
    rdi = v4331;

    // 0x1414798c4: mov r9, r8
    r9 = v4269;

    // 0x1414798f1: mov rdi, r12
    rdi = v4173;

    // 0x1414798fb: mov rcx, rdi
    rcx = v4448;

    // 0x141479902: mov r8, rdi
    r8 = v4448;

    // 0x14147992e: or r14, rdx
    r14 = v4522;

    // 0x14147993e: mov rsi, r12
    rsi = v4173;

    // 0x141479948: mov rcx, rsi
    rcx = v4549;

    // 0x14147994f: mov rdx, rsi
    rdx = v4549;

    // 0x141479963: mov r8, r12
    r8 = v4173;

    // 0x14147996d: mov rcx, r8
    rcx = v4589;

    // 0x141479974: mov r10, r8
    r10 = v4589;

    // 0x1414799a9: mov r9, r14
    r9 = v4531;

    // 0x1414799ac: imul r9, r11
    r9 = v3932;

    // 0x1414799bb: sub r15, rbx
    r15 = t10;

    // 0x1414799be: mov r10, r15
    r10 = v4685;

    // 0x1414799c1: sub r10, r9
    r10 = t11;

    // 0x1414799c4: add r9, rbx
    r9 = t12;

    // 0x1414799d1: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2792;

    // 0x1414799df: mov rsi, r11
    rsi = v4724;

    // 0x1414799e6: mov rcx, rdx
    rcx = v4658;

    // 0x141479a08: mov rcx, r11
    rcx = v4724;

    // 0x141479a51: mov r13, qword ptr [rbp - 0x28]
    r13 = v3225;

    // 0x141479a65: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3924;

    // 0x141479a69: add rsi, rdx
    rsi = t13;

    // 0x141479a6c: add rdx, r15
    rdx = t14;

    // 0x141479a7c: mov rcx, rsi
    rcx = v4952;

    // 0x141479a7f: imul rcx, r14
    rcx = v4978;

    // 0x141479a83: sub rdx, rcx
    rdx = t15;

    // 0x141479a86: mov r9, rcx
    r9 = v4980;

    // 0x141479a89: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3922;

    // 0x141479a90: add r9, rax
    r9 = t16;

    // 0x141479a93: add r9, rdi
    r9 = t17;

    // 0x141479a96: mov r8, qword ptr [rbp - 0x20]
    r8 = v3227;

    // 0x141479a9e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3567;

    // 0x141479ab0: mov rcx, rdx
    rcx = v5031;

    // 0x141479ab3: sub rcx, rsi
    rcx = v5033;

    // 0x141479ab6: imul rcx, r14
    rcx = v5035;

    // 0x141479aba: mov r9, qword ptr [rbp - 0x70]
    r9 = v3786;

    // 0x141479ac1: add rcx, rsi
    rcx = v5043;

    // 0x141479ac8: mov r14, r8
    r14 = v5012;

    // 0x141479acf: mov r9, rdi
    r9 = v4994;

    // 0x141479ad5: mov rdi, rdx
    rdi = v5031;

    // 0x141479ad8: mov r8, qword ptr [rbp - 0x80]
    r8 = v3361;

    // 0x141479ae1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4504;

    // 0x141479aec: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4422;

    // 0x141479af6: mov rdx, r8
    rdx = v5096;

    // 0x141479afd: add rdi, rdx
    rdi = v5092;

    // 0x141479b03: sub rax, rdx
    rax = v5156;

    // 0x141479b06: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3192;

    // 0x141479b0d: imul rax, r15
    rax = v5164;

    // 0x141479b11: add rdx, rax
    rdx = v5174;

    // 0x141479b38: mov rcx, rbx
    rcx = v5221;

    // 0x141479b49: add rdx, rsi
    rdx = v5233;

    // 0x141479b4c: sub rcx, rsi
    rcx = v5235;

    // 0x141479b4f: mov rax, qword ptr [rbp - 0xd8]
    rax = v3447;

    // 0x141479b56: sub rax, r9
    rax = t18;

    // 0x141479b66: add rsi, rax
    rsi = t19;

    // 0x141479b73: add rdi, rsi
    rdi = t20;

    // 0x141479b83: add rsi, rax
    rsi = t21;

    // 0x141479b86: imul rdi, r15
    rdi = v5292;

    // 0x141479b8a: sub rsi, rdi
    rsi = t22;

    // 0x141479b97: add rax, rsi
    rax = t23;

    // 0x141479b9a: add rdi, r9
    rdi = t24;

    // 0x141479ba1: add rax, rdi
    rax = v5339;

    // 0x141479ba4: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3899;

    // 0x141479bab: mov rsi, r9
    rsi = v5359;

    // 0x141479bbb: mov r10, qword ptr [rbp - 0x10]
    r10 = v3580;

    // 0x141479bbf: add r10, r9
    r10 = v5372;

    // 0x141479bc2: and r10, rdi
    r10 = t25;

    // 0x141479bc5: mov r11, qword ptr [rbp - 0x18]
    r11 = v3287;

    // 0x141479bcd: mov rdi, r9
    rdi = v5359;

    // 0x141479bd7: adc edi, dword ptr [rbp - 0x98]
    rdi = t26;

    // 0x141479be1: shl rdi, 0x26
    rdi = t27;

    // 0x141479be5: sub r10, rbx
    r10 = t28;

    // 0x141479be8: add r10, rdi
    r10 = t29;

    // 0x141479beb: mov rdx, r13
    rdx = v4931;

    // 0x141479c18: mov rsi, r13
    rsi = v4931;

    // 0x141479c2a: mov r8, rcx
    r8 = v5514;

    // 0x141479c34: mov r9, qword ptr [rbp - 0x88]
    r9 = v3882;

    // 0x141479c67: mov r8, r9
    r8 = v5544;

    // 0x141479cb4: mov rcx, r12
    rcx = v5758;

    // 0x141479cbb: mov rsi, r12
    rsi = v5758;

    // 0x141479cc8: mov r9, rsi
    r9 = v5787;

    // 0x141479cd5: mov r8, qword ptr [rbp - 0x38]
    r8 = v2889;

    // 0x141479cd9: xor r8, rsi
    r8 = v5796;

    // 0x141479ce0: mov rcx, r8
    rcx = v5807;

    // 0x141479ce7: mov rdi, r8
    rdi = v5807;

    // 0x141479cee: shr rdi, cl
    rdi = v5822;

    // 0x141479d1d: sub rdi, rdx
    rdi = v5869;

    // 0x141479d2d: imul r9, r15
    r9 = v5900;

    // 0x141479d3b: mov r11, qword ptr [rbp - 0x90]
    r11 = v3473;

    // 0x141479d42: mov r8, r11
    r8 = v5914;

    // 0x141479d45: xor r8, rdi
    r8 = t30;

    // 0x141479d48: imul r8, rdi
    r8 = t31;

    // 0x141479d4c: mov rcx, r8
    rcx = v5925;

    // 0x141479d4f: shr rcx, 0x3c
    rcx = t32;

    // 0x141479d53: mov rsi, r8
    rsi = v5925;

    // 0x141479d56: shr rsi, 0x20
    rsi = t33;

    // 0x141479d5a: shr rsi, cl
    rsi = t34;

    // 0x141479d5d: add r9, rdx
    r9 = v5908;

    // 0x141479d60: xor rsi, r8
    rsi = t35;

    // 0x141479d63: imul rsi, rdi
    rsi = t36;

    // 0x141479d71: mov r8, r11
    r8 = v5914;

    // 0x141479d74: xor r8, rdi
    r8 = t37;

    // 0x141479d77: imul r8, rdi
    r8 = t38;

    // 0x141479d7b: mov rcx, r8
    rcx = v5984;

    // 0x141479d7e: shr rcx, 0x3c
    rcx = t39;

    // 0x141479d82: mov rdx, r8
    rdx = v5984;

    // 0x141479d85: shr rdx, 0x20
    rdx = t40;

    // 0x141479d89: shr rdx, cl
    rdx = t41;

    // 0x141479d8c: xor rdx, r8
    rdx = t42;

    // 0x141479d8f: imul rdx, rdi
    rdx = t43;

    // 0x141479d93: xor rsi, rdx
    rsi = t44;

    // 0x141479da0: xor r10, rsi
    r10 = t45;

    // 0x141479dad: mov rdi, r11
    rdi = v5914;

    // 0x141479db0: xor rdi, rsi
    rdi = t46;

    // 0x141479db3: imul rdi, rsi
    rdi = t47;

    // 0x141479db7: mov rcx, rdi
    rcx = v6051;

    // 0x141479dba: shr rcx, 0x3c
    rcx = t48;

    // 0x141479dbe: mov r8, rdi
    r8 = v6051;

    // 0x141479dc1: shr r8, 0x20
    r8 = t49;

    // 0x141479dc5: shr r8, cl
    r8 = t50;

    // 0x141479dc8: xor r8, rdi
    r8 = t51;

    // 0x141479dcb: imul r8, rsi
    r8 = t52;

    // 0x141479dcf: xor r8, rdx
    r8 = t53;

    // 0x141479ddc: xor rcx, r8
    rcx = t54;

    // 0x141479dfa: or rcx, r10
    rcx = t55;

    // 0x141479dfd: sete bl
    rbx = t56;

    // 0x141479e0a: mov rsi, r11
    rsi = v5914;

    // 0x141479e0d: xor rsi, rdi
    rsi = t57;

    // 0x141479e10: imul rsi, rdi
    rsi = t58;

    // 0x141479e14: mov rcx, rsi
    rcx = v6161;

    // 0x141479e17: shr rcx, 0x3c
    rcx = t59;

    // 0x141479e1b: mov r8, rsi
    r8 = v6161;

    // 0x141479e1e: shr r8, 0x20
    r8 = t60;

    // 0x141479e22: shr r8, cl
    r8 = t61;

    // 0x141479e25: xor r8, rsi
    r8 = t62;

    // 0x141479e2b: imul r8, rdi
    r8 = t63;

    // 0x141479e2f: xor r8, rdx
    r8 = t64;

    // 0x141479e41: sete sil
    rsi = t65;

    // 0x141479e45: mov rbx, rsi
    rbx = v6232;

    // 0x141479e56: xor r11, r8
    r11 = t66;

    // 0x141479e59: imul r11, r8
    r11 = t67;

    // 0x141479e5d: mov rcx, r11
    rcx = v6247;

    // 0x141479e60: shr rcx, 0x3c
    rcx = t68;

    // 0x141479e64: mov r10, r11
    r10 = v6247;

    // 0x141479e67: shr r10, 0x20
    r10 = t69;

    // 0x141479e6b: shr r10, cl
    r10 = t70;

    // 0x141479e74: xor r10, r11
    r10 = t71;

    // 0x141479e77: imul r10, r8
    r10 = t72;

    // 0x141479e7b: xor r10, rdx
    r10 = t73;

    // 0x141479e7e: sub r10, r9
    r10 = t74;

    // 0x141479e81: sub r10, r12
    r10 = v6312;

    // 0x141479e8e: add rsi, r10
    rsi = t75;

    // 0x141479ea1: add rcx, r9
    rcx = v5954;

    // 0x141479ebb: imul rcx, qword ptr [rbp - 0x48]
    rcx = t76;

    // 0x141479eca: mov rbx, rcx
    rbx = v6386;

    // 0x141479ecd: mov rdx, rcx
    rdx = v6386;

    // 0x141479ed0: xor rbx, r10
    rbx = t77;

    // 0x141479ed3: imul rbx, r10
    rbx = t78;

    // 0x141479ed7: mov rcx, rbx
    rcx = v6403;

    // 0x141479eda: shr rcx, 0x3c
    rcx = t79;

    // 0x141479ede: mov r13, rbx
    r13 = v6403;

    // 0x141479ee1: shr r13, 0x20
    r13 = t80;

    // 0x141479ee5: shr r13, cl
    r13 = t81;

    // 0x141479ee8: xor r13, rbx
    r13 = t82;

    // 0x141479ef5: mov r15, rdx
    r15 = v6394;

    // 0x141479ef8: xor r15, r14
    r15 = t83;

    // 0x141479efb: imul r15, r14
    r15 = t84;

    // 0x141479eff: mov rcx, r15
    rcx = v6450;

    // 0x141479f02: shr rcx, 0x3c
    rcx = t85;

    // 0x141479f06: mov rbx, r15
    rbx = v6450;

    // 0x141479f09: shr rbx, 0x20
    rbx = t86;

    // 0x141479f0d: shr rbx, cl
    rbx = t87;

    // 0x141479f10: imul r13, r10
    r13 = t88;

    // 0x141479f14: xor rbx, r15
    rbx = t89;

    // 0x141479f17: imul rbx, r14
    rbx = t90;

    // 0x141479f1b: xor rbx, r13
    rbx = t91;

    // 0x141479f28: mov r14, rdx
    r14 = v6394;

    // 0x141479f2b: xor r14, r10
    r14 = t92;

    // 0x141479f2e: imul r14, r10
    r14 = t93;

    // 0x141479f32: mov rcx, r14
    rcx = v6512;

    // 0x141479f35: shr rcx, 0x3c
    rcx = t94;

    // 0x141479f39: mov r15, r14
    r15 = v6512;

    // 0x141479f3c: shr r15, 0x20
    r15 = t95;

    // 0x141479f40: shr r15, cl
    r15 = t96;

    // 0x141479f4d: xor rcx, rbx
    rcx = t97;

    // 0x141479f50: xor r15, r14
    r15 = t98;

    // 0x141479f53: imul r15, r10
    r15 = t99;

    // 0x141479f57: xor r15, r13
    r15 = t100;

    // 0x141479f64: xor r10, r15
    r10 = t101;

    // 0x141479f67: or r10, rcx
    r10 = t102;

    // 0x141479f74: mov r14, rdx
    r14 = v6394;

    // 0x141479f77: mov r11, rdx
    r11 = v6394;

    // 0x141479f7e: xor r14, rbx
    r14 = t103;

    // 0x141479f81: imul r14, rbx
    r14 = t104;

    // 0x141479f85: mov rcx, r14
    rcx = v6608;

    // 0x141479f88: shr rcx, 0x3c
    rcx = t105;

    // 0x141479f8c: mov r15, r14
    r15 = v6608;

    // 0x141479f8f: shr r15, 0x20
    r15 = t106;

    // 0x141479f93: shr r15, cl
    r15 = t107;

    // 0x141479f96: xor r15, r14
    r15 = t108;

    // 0x141479f99: imul r15, rbx
    r15 = t109;

    // 0x141479f9d: xor r15, r13
    r15 = t110;

    // 0x141479faa: xor rcx, r15
    rcx = t111;

    // 0x141479fad: mov r8, qword ptr [rbp - 0x28]
    r8 = v3225;

    // 0x141479fb5: mov r15, qword ptr [rbp - 0x18]
    r15 = v3287;

    // 0x141479fca: or rcx, r10
    rcx = t112;

    // 0x141479fcd: sete dl
    rdx = t113;

    // 0x141479fda: mov rbx, r11
    rbx = v6588;

    // 0x141479fdd: xor rbx, r10
    rbx = t114;

    // 0x141479fe0: imul rbx, r10
    rbx = t115;

    // 0x141479fe4: mov rcx, rbx
    rcx = v6723;

    // 0x141479fe7: shr rcx, 0x3c
    rcx = t116;

    // 0x141479feb: mov r8, rbx
    r8 = v6723;

    // 0x141479fee: shr r8, 0x20
    r8 = t117;

    // 0x141479ff2: shr r8, cl
    r8 = t118;

    // 0x141479ff9: mov r11, qword ptr [rbp - 0x10]
    r11 = v5673;

    // 0x14147a001: xor r8, rbx
    r8 = t119;

    // 0x14147a004: imul r8, r10
    r8 = t120;

    // 0x14147a008: xor r8, r13
    r8 = t121;

    // 0x14147a012: mov rcx, r8
    rcx = v6774;

    // 0x14147a015: sub rcx, r9
    rcx = t122;

    // 0x14147a018: sub rcx, r12
    rcx = v6794;

    // 0x14147a01b: sub rcx, rsi
    rcx = v6802;

    // 0x14147a01e: sub rcx, rdi
    rcx = v6810;

    // 0x14147a02b: add rax, rcx
    rax = t123;

    // 0x14147a038: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3899;

    // 0x14147a03f: mov r14, r11
    r14 = v6838;

    // 0x14147a042: xor r14, rbx
    r14 = v6836;

    // 0x14147a049: mov rcx, r14
    rcx = v6849;

    // 0x14147a050: mov r10, r14
    r10 = v6849;

    // 0x14147a067: mov r13, r11
    r13 = v6838;

    // 0x14147a06a: xor r13, r12
    r13 = v6885;

    // 0x14147a071: mov rcx, r13
    rcx = v6896;

    // 0x14147a078: mov r14, r13
    r14 = v6896;

    // 0x14147a09a: mov r12, r11
    r12 = v6838;

    // 0x14147a09d: xor r12, rbx
    r12 = v6947;

    // 0x14147a0a4: mov rcx, r12
    rcx = v6958;

    // 0x14147a0ab: mov r13, r12
    r13 = v6958;

    // 0x14147a0d9: mov r8, r15
    r8 = v6670;

    // 0x14147a0fa: mov r12, r11
    r12 = v6838;

    // 0x14147a0fd: xor r12, r10
    r12 = v7063;

    // 0x14147a104: mov rcx, r12
    rcx = v7074;

    // 0x14147a10b: mov r13, r12
    r13 = v7074;

    // 0x14147a13d: mov r13, r11
    r13 = v6838;

    // 0x14147a140: xor r13, r12
    r13 = v7140;

    // 0x14147a147: mov rcx, r13
    rcx = v7151;

    // 0x14147a14e: mov rdx, r13
    rdx = v7151;

    // 0x14147a16c: mov rcx, rdx
    rcx = v7200;

    // 0x14147a172: sub rcx, qword ptr [rbp - 0x60]
    rcx = v7220;

    // 0x14147a176: sub rcx, rsi
    rcx = v7228;

    // 0x14147a179: sub rcx, rdi
    rcx = v7236;

    // 0x14147a17c: sub rcx, rax
    rcx = v7244;

    // 0x14147a193: add r9, qword ptr [rbp - 0x78]
    r9 = v7270;

    // 0x14147a197: add r9, rdi
    r9 = v7278;

    // 0x14147a19a: add r9, rax
    r9 = v7286;

    // 0x14147a1a1: add r9, rdx
    r9 = v7294;

    // 0x14147a1a8: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3421;

    // 0x14147a1ac: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3507;

    // 0x14147a1b3: sub rbx, r12
    rbx = t124;

    // 0x14147a1c0: lea rax, [rbx + rdx]
    rax = t125;

    // 0x14147a1c9: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3527;

    // 0x14147a1d0: mov r10, r11
    r10 = v6838;

    // 0x14147a1d3: add r10, rsi
    r10 = v7345;

    // 0x14147a1d6: sub r10, rax
    r10 = v7349;

    // 0x14147a1d9: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3192;

    // 0x14147a1e0: imul r10, r11
    r10 = v7357;

    // 0x14147a1e4: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3546;

    // 0x14147a1eb: sub rdi, rax
    rdi = v7371;

    // 0x14147a1ee: sub rdi, r10
    rdi = t126;

    // 0x14147a1f1: mov r13, qword ptr [rbp - 0x40]
    r13 = v6109;

    // 0x14147a1f9: lea rcx, [rax + r10]
    rcx = v7367;

    // 0x14147a1fd: sub rbx, rcx
    rbx = t127;

    // 0x14147a200: sub rbx, rdi
    rbx = v7397;

    // 0x14147a203: add rdx, rbx
    rdx = t128;

    // 0x14147a206: mov r9, qword ptr [rbp - 0x38]
    r9 = v6276;

    // 0x14147a20e: sub rbx, rdx
    rbx = v7405;

    // 0x14147a211: mov r14, rbx
    r14 = v7427;

    // 0x14147a214: mov rbx, rdx
    rbx = v7423;

    // 0x14147a221: add rdx, r14
    rdx = t129;

    // 0x14147a224: mov r14, qword ptr [rbp - 0x70]
    r14 = v6394;

    // 0x14147a228: add rsi, r14
    rsi = t130;

    // 0x14147a22b: sub rsi, rax
    rsi = v7451;

    // 0x14147a22e: sub rsi, r10
    rsi = t131;

    // 0x14147a231: mov rax, r12
    rax = v7327;

    // 0x14147a237: sub rsi, rdi
    rsi = v7467;

    // 0x14147a23a: add rax, rdi
    rax = v7477;

    // 0x14147a23d: sub rsi, rbx
    rsi = v7485;

    // 0x14147a240: add rax, rbx
    rax = v7493;

    // 0x14147a243: mov r10, qword ptr [rbp - 0x28]
    r10 = v6679;

    // 0x14147a24b: sub rsi, rdx
    rsi = v7501;

    // 0x14147a24e: add rax, rdx
    rax = v7509;

    // 0x14147a25e: mov rax, r8
    rax = v7182;

    // 0x14147a261: or rax, qword ptr [rbp - 0x10]
    rax = v7025;

    // 0x14147a269: mov r12, rax
    r12 = v7551;

    // 0x14147a270: add rdx, rsi
    rdx = v7558;

    // 0x14147a27d: mov rax, qword ptr [rbp - 0x110]
    rax = v3434;

    // 0x14147a28c: mov r15, r8
    r15 = v7182;

    // 0x14147a28f: add rsi, rax
    rsi = v7585;

    // 0x14147a292: mov rax, qword ptr [rbp - 0xd0]
    rax = v2794;

    // 0x14147a299: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3567;

    // 0x14147a2a0: sub rax, rcx
    rax = v7605;

    // 0x14147a2a3: mov rdi, r11
    rdi = v7365;

    // 0x14147a2a6: or rdi, r13
    rdi = v7617;

    // 0x14147a2a9: or rdi, r9
    rdi = v7619;

    // 0x14147a2b0: add rdi, rcx
    rdi = v7607;

    // 0x14147a2b3: mov rax, qword ptr [rbp - 0x80]
    rax = v5514;

    // 0x14147a2c8: mov rax, qword ptr [rbp - 0xa8]
    rax = v3293;

    // 0x14147a2d3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2792;

    // 0x14147a2da: add rax, r9
    rax = v7663;

    // 0x14147a2e4: mov r8, r14
    r8 = v7449;

    // 0x14147a2e7: mov r12, r14
    r12 = v7449;

    // 0x14147a2f4: xor r12, r11
    r12 = t132;

    // 0x14147a2f7: imul r12, r11
    r12 = t133;

    // 0x14147a2fb: mov rcx, r12
    rcx = v7697;

    // 0x14147a2fe: shr rcx, 0x3c
    rcx = t134;

    // 0x14147a302: mov rax, r12
    rax = v7697;

    // 0x14147a305: shr rax, 0x20
    rax = t135;

    // 0x14147a309: shr rax, cl
    rax = t136;

    // 0x14147a324: xor r8, r13
    r8 = t137;

    // 0x14147a327: imul r8, r13
    r8 = t138;

    // 0x14147a32b: mov rcx, r8
    rcx = v7741;

    // 0x14147a32e: shr rcx, 0x3c
    rcx = t139;

    // 0x14147a332: mov r9, r8
    r9 = v7741;

    // 0x14147a335: shr r9, 0x20
    r9 = t140;

    // 0x14147a339: shr r9, cl
    r9 = t141;

    // 0x14147a33c: xor rax, r12
    rax = t142;

    // 0x14147a33f: imul rax, r11
    rax = t143;

    // 0x14147a343: xor r9, r8
    r9 = t144;

    // 0x14147a346: imul r9, r13
    r9 = t145;

    // 0x14147a34a: xor r9, rax
    r9 = t146;

    // 0x14147a357: xor rax, r9
    rax = t147;

    // 0x14147a364: imul rcx, rax
    rcx = t148;

    // 0x14147a368: sub r14, rdi
    r14 = v7728;

    // 0x14147a36b: add r14, rcx
    r14 = t149;

    // 0x14147a36e: sub rbx, rdi
    rbx = v7653;

    // 0x14147a375: sub r14, rbx
    r14 = v7822;

    // 0x14147a382: add rax, r14
    rax = t150;

    // 0x14147a385: mov r10, qword ptr [rbp - 0x98]
    r10 = v5476;

    // 0x14147a38c: sub r10, rdi
    r10 = v7860;

    // 0x14147a393: sub r10, rbx
    r10 = v7862;

    // 0x14147a396: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7025;

    // 0x14147a39e: add rcx, rax
    rcx = v7882;

    // 0x14147a3a1: sub r10, rax
    r10 = v7872;

    // 0x14147a3a4: mov r8, r15
    r8 = v7595;

    // 0x14147a3ab: add r10, rcx
    r10 = v7886;

    // 0x14147a3ae: mov rax, rdi
    rax = v7880;

    // 0x14147a3b1: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3460;

    // 0x14147a3ca: add rcx, rdi
    rcx = v7918;

    // 0x14147a3d7: imul r9, rdi
    r9 = t151;

    // 0x14147a3e9: add rdi, r9
    rdi = v7940;

    // 0x14147a3f4: add rdi, rcx
    rdi = v7930;

    // 0x14147a3f7: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3159;

    // 0x14147a3fe: or rbx, qword ptr [rbp - 0x130]
    rbx = v2949;

    // 0x14147a41a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7306;

    // 0x14147a439: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3922;

    // 0x14147a440: imul r9, rcx
    r9 = t152;

    // 0x14147a448: add r9, rcx
    r9 = v8040;

    // 0x14147a452: or rbx, qword ptr [rbp - 0x138]
    rbx = v3065;

    // 0x14147a459: mov r8, qword ptr [rbp - 0x118]
    r8 = v2673;

    // 0x14147a46b: mov rax, qword ptr [rbp - 0xa8]
    rax = v7665;

    // 0x14147a491: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3447;

    // 0x14147a498: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5840;

    // 0x14147a4b9: mov r10, qword ptr [rbp - 0x30]
    r10 = v5124;

    // 0x14147a4cb: add rsi, rdi
    rsi = v8195;

    // 0x14147a4ce: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v8197;

    // 0x14147a4ef: add rdx, r13
    rdx = v8165;

    // 0x14147a4ff: mov rax, qword ptr [rbp - 0x28]
    rax = v6679;

    // 0x14147a507: sub rdi, r9
    rdi = v8209;

    // 0x14147a517: mov r11, qword ptr [rbp - 0x38]
    r11 = v6276;

    // 0x14147a51f: sub rdi, r14
    rdi = v8259;

    // 0x14147a529: or rax, r11
    rax = v8277;

    // 0x14147a533: or rax, r11
    rax = v8317;

    // 0x14147a536: or rax, qword ptr [rbp - 0x48]
    rax = v7551;

    // 0x14147a542: add rax, rcx
    rax = v8040;

    // 0x14147a54c: mov rax, qword ptr [rbp - 0x90]
    rax = v6774;

    // 0x14147a553: sub rax, rdx
    rax = t153;

    // 0x14147a556: sub rax, r12
    rax = v8358;

    // 0x14147a559: mov r11, rax
    r11 = v8366;

    // 0x14147a566: add rax, r11
    rax = t154;

    // 0x14147a569: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7025;

    // 0x14147a571: mov r11, qword ptr [rbp - 0x68]
    r11 = v7200;

    // 0x14147a578: sub r11, r12
    r11 = v8394;

    // 0x14147a57b: sub r11, rax
    r11 = v8402;

    // 0x14147a57e: mov rbx, r11
    rbx = v8410;

    // 0x14147a595: add rdx, r12
    rdx = v8430;

    // 0x14147a598: add rdx, rax
    rdx = v8438;

    // 0x14147a5a8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7595;

    // 0x14147a5b0: add rax, r11
    rax = v8456;

    // 0x14147a5ba: mov r12, r8
    r12 = v8082;

    // 0x14147a5cb: sub rdi, r15
    rdi = v8283;

    // 0x14147a5df: sub rdi, rdx
    rdi = v8497;

    // 0x14147a5f3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8019;

    // 0x14147a602: add rsi, rax
    rsi = v8205;

    // 0x14147a605: add rsi, r9
    rsi = v8553;

    // 0x14147a608: add rsi, r14
    rsi = v8561;

    // 0x14147a60b: add rsi, r15
    rsi = v8569;

    // 0x14147a60e: add rsi, rdx
    rsi = v8577;

    // 0x14147a611: add rsi, r8
    rsi = v8585;

    // 0x14147a62b: pop rbp
    rbp = v2057;

    // 0x140478cbe: mov rsp, r12
    rsp = v8489;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7575;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7597;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7908;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7973;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8050;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8337;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v8645;

    // 0x1401b0df3: mov r8, rcx
    r8 = v8645;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8797;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8797;

    // 0x1401b0e08: mov r15, r14
    r15 = v8803;

    // 0x1401b0fb1: pop rbx
    rbx = v8695;

    // 0x1401b0fb2: pop rdi
    rdi = v8697;

    // 0x1401b0fb3: pop rsi
    rsi = v8665;

    // 0x1401b0fb4: pop r14
    r14 = v8657;

    // 0x1401b0fb6: pop r15
    r15 = v8681;

    // 0x14038d0ae: pop rax
    rax = v8793;

    // 0x14038d0c9: pop rax
    rax = v9083;

    // 0x14038d18b: pop rbx
    rbx = v8845;

    // 0x14038d18c: pop rax
    rax = v9130;

    // 0x140eeffe3: mov rax, qword ptr [r12]
    rax = v9479;

    // 0x14126fe83: mov rbp, rsp
    rbp = v9572;

    // 0x14126fe8d: mov r13, r12
    r13 = v9475;

    // 0x14126fe90: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9208;

    // 0x14126fe9f: mov rbx, qword ptr [r12 + 0x120]
    rbx = v8687;

    // 0x14126fea7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v9533;

    // 0x14126fec1: mov r12, rdx
    r12 = v9630;

    // 0x14126fed1: mov rax, rdi
    rax = v9611;

    // 0x14126fedf: sub rdi, rbx
    rdi = t155;

    // 0x14126fee9: mov rdx, rdi
    rdx = v9658;

    // 0x14126feec: sub rdx, r9
    rdx = t156;

    // 0x14126feff: mov r15, rsi
    r15 = v9689;

    // 0x14126ff0c: mov r8, rcx
    r8 = v9693;

    // 0x14126ff0f: mov r10, rcx
    r10 = v9693;

    // 0x14126ff19: mov rcx, r8
    rcx = v9710;

    // 0x14126ff20: mov rsi, r8
    rsi = v9710;

    // 0x14126ff34: add r11, rdx
    r11 = t157;

    // 0x14126ff48: mov r8, r10
    r8 = v9701;

    // 0x14126ff52: mov rcx, r8
    rcx = v9771;

    // 0x14126ff59: mov rdx, r8
    rdx = v9771;

    // 0x14126ff77: mov rdi, r10
    rdi = v9701;

    // 0x14126ff7a: mov r14, r10
    r14 = v9701;

    // 0x14126ff8b: mov r10, rcx
    r10 = v9818;

    // 0x14126ff8e: mov rcx, rdi
    rcx = v9842;

    // 0x14126ff95: mov r8, rdi
    r8 = v9842;

    // 0x14126ffd0: mov r8, r14
    r8 = v9822;

    // 0x14126ffda: mov rcx, r8
    rcx = v9927;

    // 0x14126ffe1: mov r10, r8
    r10 = v9927;

    // 0x141270009: sub rbx, rdx
    rbx = t158;

    // 0x14127000c: mov r14, rbx
    r14 = v9985;

    // 0x141270019: mov r8, r15
    r8 = v9695;

    // 0x14127003d: mov rax, r8
    rax = v10015;

    // 0x14127008c: add r9, r14
    r9 = t159;

    // 0x141270099: add r8, r9
    r8 = t160;

    // 0x1412700a1: imul r11, rax
    r11 = v9741;

    // 0x1412700a5: mov rbx, rax
    rbx = v10244;

    // 0x1412700af: add r8, r11
    r8 = t161;

    // 0x1412700b2: mov rcx, qword ptr [r13 + 0x88]
    rcx = v8851;

    // 0x1412700c3: mov rdx, rcx
    rdx = v10271;

    // 0x1412700c6: mov r10, rcx
    r10 = v10271;

    // 0x1412700c9: xor rdx, rax
    rdx = t162;

    // 0x1412700cc: imul rdx, rax
    rdx = t163;

    // 0x1412700d0: mov rcx, rdx
    rcx = v10286;

    // 0x1412700d3: shr rcx, 0x3c
    rcx = t164;

    // 0x1412700d7: mov rsi, rdx
    rsi = v10286;

    // 0x1412700da: shr rsi, 0x20
    rsi = t165;

    // 0x1412700de: shr rsi, cl
    rsi = t166;

    // 0x1412700e1: xor rsi, rdx
    rsi = t167;

    // 0x1412700e4: mov r9, rsi
    r9 = v10315;

    // 0x1412700f1: mov rdi, r10
    rdi = v10277;

    // 0x1412700f4: xor rdi, rsi
    rdi = t168;

    // 0x1412700f7: imul rdi, rsi
    rdi = t169;

    // 0x1412700fb: mov rcx, rdi
    rcx = v10335;

    // 0x1412700fe: shr rcx, 0x3c
    rcx = t170;

    // 0x141270102: mov rdx, rdi
    rdx = v10335;

    // 0x141270105: shr rdx, 0x20
    rdx = t171;

    // 0x141270109: shr rdx, cl
    rdx = t172;

    // 0x14127010c: imul r9, rax
    r9 = t173;

    // 0x141270110: xor rdx, rdi
    rdx = t174;

    // 0x141270113: imul rdx, rsi
    rdx = t175;

    // 0x141270117: xor rdx, r9
    rdx = t176;

    // 0x141270124: mov rsi, r10
    rsi = v10277;

    // 0x14127012e: xor rsi, rax
    rsi = t177;

    // 0x141270131: imul rsi, rax
    rsi = t178;

    // 0x141270135: mov rcx, rsi
    rcx = v10408;

    // 0x141270138: shr rcx, 0x3c
    rcx = t179;

    // 0x14127013c: mov rdi, rsi
    rdi = v10408;

    // 0x14127013f: shr rdi, 0x20
    rdi = t180;

    // 0x141270143: shr rdi, cl
    rdi = t181;

    // 0x141270150: xor rcx, rdx
    rcx = t182;

    // 0x141270153: xor rdi, rsi
    rdi = t183;

    // 0x141270156: imul rdi, rax
    rdi = t184;

    // 0x14127015a: xor rdi, r9
    rdi = t185;

    // 0x14127016e: xor rdx, rdi
    rdx = t186;

    // 0x14127017b: or rdx, rcx
    rdx = t187;

    // 0x14127017e: sete al
    rax = t188;

    // 0x14127018b: mov rsi, r10
    rsi = v10277;

    // 0x14127018e: xor rsi, rdx
    rsi = t189;

    // 0x141270191: imul rsi, rdx
    rsi = t190;

    // 0x141270195: mov rcx, rsi
    rcx = v10526;

    // 0x141270198: shr rcx, 0x3c
    rcx = t191;

    // 0x14127019c: mov rdi, rsi
    rdi = v10526;

    // 0x14127019f: shr rdi, 0x20
    rdi = t192;

    // 0x1412701a3: shr rdi, cl
    rdi = t193;

    // 0x1412701a6: xor rdi, rsi
    rdi = t194;

    // 0x1412701a9: imul rdi, rdx
    rdi = t195;

    // 0x1412701ad: xor rdi, r9
    rdi = t196;

    // 0x1412701c2: sete cl
    rcx = t197;

    // 0x1412701c5: and ecx, eax
    rcx = t198;

    // 0x1412701c7: mov rdx, rcx
    rdx = v10588;

    // 0x1412701df: mov rdi, qword ptr [r13 + 0xa8]
    rdi = v9117;

    // 0x1412701fe: mov rcx, rsi
    rcx = v10621;

    // 0x14127021f: imul rcx, rdx
    rcx = t199;

    // 0x141270223: add rcx, qword ptr [r13 + 0xc0]
    rcx = t200;

    // 0x14127025a: mov rax, qword ptr [r13]
    rax = v9512;

    // 0x141270265: mov rax, qword ptr [r13 + 8]
    rax = v8812;

    // 0x141270270: mov rax, qword ptr [r13 + 0x30]
    rax = v8797;

    // 0x14127027b: mov rax, qword ptr [r13 + 0xe8]
    rax = v8675;

    // 0x141270289: mov rax, qword ptr [r13 + 0x108]
    rax = v8683;

    // 0x141270297: mov rax, qword ptr [r13 + 0x128]
    rax = v8689;

    // 0x1412702a5: mov rax, qword ptr [r13 + 0x158]
    rax = v8848;

    // 0x1412702b3: mov rax, qword ptr [r13 + 0x170]
    rax = v8701;

    // 0x1412702cd: imul rbx, rsi
    rbx = v10663;

    // 0x14127030b: mov rsi, rdx
    rsi = v10984;

    // 0x141270335: mov r12, rdi
    r12 = v10975;

    // 0x14127034c: mov r15, rsi
    r15 = v10995;

    // 0x141270413: mov rdi, rcx
    rdi = v11409;

    // 0x1412704e0: mov rax, qword ptr [rbp - 0x58]
    rax = v11409;

    // 0x141270510: mov r9, qword ptr [rbp - 0x68]
    r9 = v11514;

    // 0x14127051c: mov r10, qword ptr [rbp - 0x60]
    r10 = v11643;

    // 0x14127053b: mov rsi, rax
    rsi = v11783;

    // 0x1412705ab: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11550;

    // 0x1412705bb: mov rax, qword ptr [rbp - 0x98]
    rax = v11732;

    // 0x1412705ce: mov rdi, qword ptr [rbp - 0x90]
    rdi = v11754;

    // 0x141270645: mov rax, qword ptr [rbp - 0x98]
    rax = v11732;

    // 0x141270697: mov rax, qword ptr [rbp - 0x20]
    rax = v11699;

    // 0x1412706a2: mov r9, rax
    r9 = v12452;

    // 0x14127079c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10859;

    // 0x1412707a3: mov rax, rdx
    rax = v12826;

    // 0x1412707a6: and rax, rcx
    rax = t201;

    // 0x1412707a9: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9701;

    // 0x1412707b0: add rsi, rdx
    rsi = t202;

    // 0x1412707b3: and rsi, rcx
    rsi = t203;

    // 0x1412707b6: mov rcx, rdx
    rcx = v12826;

    // 0x1412707b9: shr rcx, 0x24
    rcx = t204;

    // 0x1412707c0: adc ecx, 0
    rcx = t205;

    // 0x1412707c3: shl rcx, 0x24
    rcx = t206;

    // 0x1412707c7: or rcx, rsi
    rcx = t207;

    // 0x1412707d1: sub rax, rcx
    rax = t208;

    // 0x1412707db: sub rcx, r14
    rcx = t209;

    // 0x1412707de: imul rax, qword ptr [rbp - 0xa0]
    rax = v12896;

    // 0x1412707e6: add rax, rcx
    rax = t210;

    // 0x1412707e9: mov r15, qword ptr [rbp - 0x30]
    r15 = v10897;

    // 0x1412707f1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10057;

    // 0x141270808: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10872;

    // 0x141270816: mov r9, rsi
    r9 = v12964;

    // 0x141270821: mov r13, qword ptr [rbp - 0x38]
    r13 = v9632;

    // 0x141270856: mov rcx, r14
    rcx = v12904;

    // 0x141270861: mov r14, r15
    r14 = v12926;

    // 0x141270864: mov rbx, rcx
    rbx = v13087;

    // 0x14127087b: mov rdi, rsi
    rdi = v13093;

    // 0x1412708a0: mov rsi, rcx
    rsi = v13174;

    // 0x1412708ad: mov r9, rdi
    r9 = v13123;

    // 0x141270920: mov rsi, rbx
    rsi = v13097;

    // 0x14127092f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9611;

    // 0x141270961: mov rax, qword ptr [rbp - 0x80]
    rax = v10709;

    // 0x141270982: mov rbx, qword ptr [rbp - 0x88]
    rbx = v10621;

    // 0x141270989: mov rdx, rbx
    rdx = v13491;

    // 0x1412709c2: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10244;

    // 0x1412709c9: mov rdx, r14
    rdx = v13568;

    // 0x1412709cc: imul rdx, r10
    rdx = v13505;

    // 0x1412709d0: mov rcx, r12
    rcx = v13534;

    // 0x1412709d3: sub rcx, r8
    rcx = v13576;

    // 0x1412709d9: add r8, rsi
    r8 = v13400;

    // 0x141270aeb: mov r11, qword ptr [rbp - 0x28]
    r11 = v9611;

    // 0x141270b2a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10709;

    // 0x141270b38: sub rax, rcx
    rax = v14048;

    // 0x141270b48: imul rdx, r14
    rdx = v13985;

    // 0x141270b56: add rcx, rax
    rcx = v14086;

    // 0x141270b6e: mov rax, qword ptr [rbp - 0xd8]
    rax = v9658;

    // 0x141270b75: sub rax, rdi
    rax = t211;

    // 0x141270b82: add r13, rax
    r13 = t212;

    // 0x141270b8f: mov r8, rcx
    r8 = v14100;

    // 0x141270b92: mov rbx, rcx
    rbx = v14100;

    // 0x141270b9c: mov rcx, r8
    rcx = v14144;

    // 0x141270ba3: mov rax, r8
    rax = v14144;

    // 0x141270bb7: mov r10, rbx
    r10 = v14135;

    // 0x141270bc1: mov rcx, r10
    rcx = v14184;

    // 0x141270bc8: mov r11, r10
    r11 = v14184;

    // 0x141270c05: mov r8, rbx
    r8 = v14135;

    // 0x141270c0f: mov rcx, r8
    rcx = v14278;

    // 0x141270c16: mov r9, r8
    r9 = v14278;

    // 0x141270c49: mov r8, rbx
    r8 = v14135;

    // 0x141270c53: mov rcx, r8
    rcx = v14352;

    // 0x141270c5a: mov r9, r8
    r9 = v14352;

    // 0x141270c8d: mov r11, qword ptr [rbp - 0x58]
    r11 = v13606;

    // 0x141270c91: mov rax, r11
    rax = v14417;

    // 0x141270c9b: mov rcx, rax
    rcx = v14428;

    // 0x141270ca2: mov rdx, rax
    rdx = v14428;

    // 0x141270cb9: mov r10, r11
    r10 = v14417;

    // 0x141270cc3: mov rcx, r10
    rcx = v14475;

    // 0x141270cca: mov rax, r10
    rax = v14475;

    // 0x141270cec: mov r9, r11
    r9 = v14417;

    // 0x141270cf6: mov rcx, r9
    rcx = v14537;

    // 0x141270cfd: mov r10, r9
    r10 = v14537;

    // 0x141270d38: mov r9, r11
    r9 = v14417;

    // 0x141270d42: mov rcx, r9
    rcx = v14620;

    // 0x141270d49: mov r10, r9
    r10 = v14620;

    // 0x141270d79: mov rax, qword ptr [rbp - 0x20]
    rax = v13766;

    // 0x141270dc7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13879;

    // 0x141270e1f: mov r8, rax
    r8 = v14993;

    // 0x141270e22: mov r11, rax
    r11 = v14993;

    // 0x141270e25: xor r8, rdx
    r8 = v14995;

    // 0x141270e2c: mov rcx, r8
    rcx = v15008;

    // 0x141270e33: mov rax, r8
    rax = v15008;

    // 0x141270e47: mov r10, r11
    r10 = v14999;

    // 0x141270e4a: xor r10, r9
    r10 = v15037;

    // 0x141270e51: mov rcx, r10
    rcx = v15048;

    // 0x141270e58: mov rbx, r10
    rbx = v15048;

    // 0x141270e9b: mov r8, r11
    r8 = v14999;

    // 0x141270e9e: xor r8, rdx
    r8 = v15128;

    // 0x141270ea5: mov rcx, r8
    rcx = v15150;

    // 0x141270eac: mov r9, r8
    r9 = v15150;

    // 0x141270eee: mov r9, r11
    r9 = v14999;

    // 0x141270ef1: xor r9, r8
    r9 = v15237;

    // 0x141270ef8: mov rcx, r9
    rcx = v15248;

    // 0x141270eff: mov r10, r9
    r10 = v15248;

    // 0x141270f06: shr r10, cl
    r10 = v15263;

    // 0x141270f2a: add rdi, qword ptr [rbp - 0x50]
    rdi = t213;

    // 0x141270f38: add rsi, rdi
    rsi = t214;

    // 0x141270f45: imul r13, rax
    r13 = v14123;

    // 0x141270f4d: add rsi, r13
    rsi = t215;

    // 0x141270f50: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10663;

    // 0x141270f54: imul rcx, rax
    rcx = v15381;

    // 0x141270f5c: mov rax, qword ptr [rbp - 0x38]
    rax = v9632;

    // 0x141270f73: mov rax, qword ptr [rbp - 0x70]
    rax = v13123;

    // 0x141270f8e: mov rax, qword ptr [rbp - 0x90]
    rax = v13375;

    // 0x141270f97: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13151;

    // 0x141270fa3: mov r8, rax
    r8 = v15488;

    // 0x141270fad: mov rax, qword ptr [rbp - 0xb0]
    rax = v13174;

    // 0x141270fb7: mov r15, qword ptr [rbp - 0xe8]
    r15 = v13258;

    // 0x141270fdc: mov r10, r8
    r10 = v15506;

    // 0x14127100a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v13348;

    // 0x141271018: mov r9, r10
    r9 = v15582;

    // 0x14127104c: mov rsi, r15
    rsi = v15535;

    // 0x141271237: mov rax, qword ptr [rbp - 0x40]
    rax = v16249;

    // 0x14127123b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v16067;

    // 0x1412712fc: mov rax, qword ptr [rbp - 0x40]
    rax = v16249;

    // 0x14127130f: mov rbx, rax
    rbx = v16831;

    // 0x14127133f: mov rax, qword ptr [rbp - 0x48]
    rax = v16216;

    // 0x14127134a: mov rdx, rax
    rdx = v16917;

    // 0x141271431: mov r13, r9
    r13 = v17278;

    // 0x141271450: mov rax, r15
    rax = v17289;

    // 0x141271456: mov rdx, qword ptr [rbp - 0x158]
    rdx = v14135;

    // 0x14127145d: lea rsi, [rdx + r15]
    rsi = v17304;

    // 0x141271464: mov rcx, rdx
    rcx = v17304;

    // 0x14127146b: mov rdi, r15
    rdi = v17289;

    // 0x14127149c: or rcx, rdi
    rcx = v17392;

    // 0x14127149f: mov rax, r8
    rax = v17394;

    // 0x1412714aa: add rsi, r11
    rsi = v17356;

    // 0x1412714cc: or rax, rcx
    rax = v17458;

    // 0x1412714d9: mov r8, rax
    r8 = v17474;

    // 0x1412714dc: xor r8, rdi
    r8 = v17481;

    // 0x1412714e3: mov rcx, r8
    rcx = v17492;

    // 0x1412714ea: mov r9, r8
    r9 = v17492;

    // 0x141271501: xor rax, r9
    rax = v17528;

    // 0x141271508: mov rcx, rax
    rcx = v17537;

    // 0x14127150f: mov r10, rax
    r10 = v17537;

    // 0x14127152e: mov rax, qword ptr [rbp - 0x58]
    rax = v13606;

    // 0x14127155c: mov r10, qword ptr [rbp - 0x20]
    r10 = v13766;

    // 0x1412715d3: imul r12, qword ptr [rbp - 0x50]
    r12 = v17839;

    // 0x1412715db: mov r14, qword ptr [rbp - 0x38]
    r14 = v9632;

    // 0x1412715e3: mov rcx, qword ptr [rbp - 0x160]
    rcx = v13687;

    // 0x1412715f9: mov r8, rcx
    r8 = v17891;

    // 0x14127160b: mov rdx, qword ptr [rbp - 0x150]
    rdx = v15397;

    // 0x141271617: mov r10, qword ptr [rbp - 0x78]
    r10 = v15412;

    // 0x141271682: mov r9, r10
    r9 = v17945;

    // 0x141271723: mov rax, qword ptr [rbp - 0xf0]
    rax = v13505;

    // 0x14127172a: imul rax, qword ptr [rbp - 0x50]
    rax = v18385;

    // 0x141271734: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13534;

    // 0x14127173b: sub rcx, rdx
    rcx = v18395;

    // 0x141271741: add rdx, r10
    rdx = v18136;

    // 0x141271748: mov r9, r14
    r9 = v17867;

    // 0x1412717cf: imul rdi, qword ptr [rbp - 0x138]
    rdi = t216;

    // 0x1412717d7: mov r8, rdi
    r8 = v18641;

    // 0x1412717e4: and r8, rax
    r8 = t217;

    // 0x1412717e7: mov rcx, rdi
    rcx = v18641;

    // 0x1412717ea: sub rcx, r10
    rcx = t218;

    // 0x1412717ed: and rcx, rax
    rcx = t219;

    // 0x1412717f4: mov r13, r9
    r13 = v18432;

    // 0x141271804: mov rax, rdi
    rax = v18641;

    // 0x141271807: shr rax, 0x28
    rax = t220;

    // 0x14127180e: adc eax, 0
    rax = t221;

    // 0x141271815: adc eax, -1
    rax = t222;

    // 0x141271818: mov edx, eax
    rdx = t222;

    // 0x14127181a: shr edx, 0x17
    rdx = t223;

    // 0x14127181d: and edx, 1
    rdx = t224;

    // 0x141271820: shr rdi, 0x3f
    rdi = t225;

    // 0x141271824: mov ebx, edi
    rbx = t226;

    // 0x141271826: xor bl, dl
    rbx = t227;

    // 0x141271828: and bl, dil
    rbx = t228;

    // 0x14127182b: xor bl, dl
    rbx = t229;

    // 0x14127182d: shl rax, 0x28
    rax = t230;

    // 0x141271831: or rax, rcx
    rax = t231;

    // 0x14127183e: mov r9, rax
    r9 = v18810;

    // 0x141271841: xor r9, r8
    r9 = t232;

    // 0x141271844: imul r9, r8
    r9 = t233;

    // 0x141271848: mov rcx, r9
    rcx = v18828;

    // 0x14127184b: shr rcx, 0x3c
    rcx = t234;

    // 0x14127184f: mov rdx, r9
    rdx = v18828;

    // 0x141271852: shr rdx, 0x20
    rdx = t235;

    // 0x141271856: shr rdx, cl
    rdx = t236;

    // 0x141271863: mov rsi, rax
    rsi = v18810;

    // 0x141271866: xor rsi, r11
    rsi = t237;

    // 0x141271869: imul rsi, r11
    rsi = t238;

    // 0x14127186d: mov rcx, rsi
    rcx = v18868;

    // 0x141271870: shr rcx, 0x3c
    rcx = t239;

    // 0x141271874: mov r12, rsi
    r12 = v18868;

    // 0x141271877: shr r12, 0x20
    r12 = t240;

    // 0x14127187b: shr r12, cl
    r12 = t241;

    // 0x14127187e: xor rdx, r9
    rdx = t242;

    // 0x141271881: imul rdx, r8
    rdx = t243;

    // 0x141271885: xor r12, rsi
    r12 = t244;

    // 0x141271888: imul r12, r11
    r12 = t245;

    // 0x14127188c: xor r12, rdx
    r12 = t246;

    // 0x141271899: xor rsi, r12
    rsi = t247;

    // 0x1412718a6: mov r9, rax
    r9 = v18810;

    // 0x1412718a9: xor r9, r8
    r9 = t248;

    // 0x1412718ac: imul r9, r8
    r9 = t249;

    // 0x1412718b0: mov rcx, r9
    rcx = v18946;

    // 0x1412718b3: shr rcx, 0x3c
    rcx = t250;

    // 0x1412718b7: mov r11, r9
    r11 = v18946;

    // 0x1412718ba: shr r11, 0x20
    r11 = t251;

    // 0x1412718be: shr r11, cl
    r11 = t252;

    // 0x1412718c1: xor r11, r9
    r11 = t253;

    // 0x1412718c4: imul r11, r8
    r11 = t254;

    // 0x1412718c8: xor r11, rdx
    r11 = t255;

    // 0x1412718d5: xor r8, r11
    r8 = t256;

    // 0x1412718d8: or r8, rsi
    r8 = t257;

    // 0x1412718e5: xor rax, rsi
    rax = t258;

    // 0x1412718e8: imul rax, rsi
    rax = t259;

    // 0x1412718ec: mov rcx, rax
    rcx = v19018;

    // 0x1412718ef: shr rcx, 0x3c
    rcx = t260;

    // 0x1412718f3: mov r9, rax
    r9 = v19018;

    // 0x1412718f6: shr r9, 0x20
    r9 = t261;

    // 0x1412718fa: shr r9, cl
    r9 = t262;

    // 0x1412718fd: xor r9, rax
    r9 = t263;

    // 0x141271900: imul r9, rsi
    r9 = t264;

    // 0x141271904: xor r9, rdx
    r9 = t265;

    // 0x141271911: xor rax, r9
    rax = t266;

    // 0x141271914: or rax, r8
    rax = t267;

    // 0x141271917: not bl
    rbx = t268;

    // 0x141271919: setne al
    rax = t269;

    // 0x14127191c: and al, bl
    rax = t270;

    // 0x14127191e: mov ecx, edi
    rcx = t271;

    // 0x141271920: xor cl, al
    rcx = t272;

    // 0x141271922: and cl, dil
    rcx = t273;

    // 0x14127192f: xor cl, al
    rcx = t274;

    // 0x141271931: movzx eax, cl
    rax = t275;

    // 0x14127193b: imul rcx, rax
    rcx = t276;

    // 0x14127193f: mov rbx, rax
    rbx = v19128;

    // 0x141271949: mov rax, qword ptr [rbp - 0x98]
    rax = v13421;

    // 0x141271950: or rax, r13
    rax = v19149;

    // 0x141271953: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v10617;

    // 0x14127195d: sub r14, rcx
    r14 = t277;

    // 0x141271960: mov rsi, rcx
    rsi = v19132;

    // 0x141271963: imul r14, rax
    r14 = v19168;

    // 0x141271975: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v10277;

    // 0x14127197c: xor rdx, rax
    rdx = t278;

    // 0x14127197f: imul rdx, rax
    rdx = t279;

    // 0x141271983: mov rcx, rdx
    rcx = v19204;

    // 0x141271986: shr rcx, 0x3c
    rcx = t280;

    // 0x14127198a: mov r8, rdx
    r8 = v19204;

    // 0x14127198d: shr r8, 0x20
    r8 = t281;

    // 0x141271991: shr r8, cl
    r8 = t282;

    // 0x141271994: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v14015;

    // 0x14127199e: add rcx, rsi
    rcx = t283;

    // 0x1412719a8: xor r8, rdx
    r8 = t284;

    // 0x1412719ab: imul r8, rax
    r8 = t285;

    // 0x1412719af: xor r8, qword ptr [rbp - 0xf8]
    r8 = t286;

    // 0x1412719c4: add rdx, r8
    rdx = t287;

    // 0x1412719c7: imul rdx, qword ptr [rbp - 0x140]
    rdx = t288;

    // 0x1412719cf: mov r13, qword ptr [rbp - 0x28]
    r13 = v9611;

    // 0x1412719d6: mov r11, qword ptr [rbp - 0x30]
    r11 = v13451;

    // 0x1412719dd: mov r8, rax
    r8 = v19311;

    // 0x1412719ee: sub r14, rdx
    r14 = t289;

    // 0x1412719fb: mov rdi, r15
    rdi = v17289;

    // 0x1412719fe: xor rdi, rsi
    rdi = v19341;

    // 0x141271a05: mov rcx, rdi
    rcx = v19352;

    // 0x141271a0c: mov rax, rdi
    rax = v19352;

    // 0x141271a1a: add r14, rdx
    r14 = v19301;

    // 0x141271a2e: mov rdi, r15
    rdi = v17289;

    // 0x141271a31: xor rdi, rsi
    rdi = v19404;

    // 0x141271a38: mov rcx, rdi
    rcx = v19415;

    // 0x141271a3f: mov rdx, rdi
    rdx = v19415;

    // 0x141271a5d: mov rdi, r15
    rdi = v17289;

    // 0x141271a60: xor rdi, rsi
    rdi = v19462;

    // 0x141271a67: mov rcx, rdi
    rcx = v19473;

    // 0x141271a6e: mov r8, rdi
    r8 = v19473;

    // 0x141271a75: shr r8, cl
    r8 = v19488;

    // 0x141271aa9: mov rdi, r15
    rdi = v17289;

    // 0x141271aac: xor rdi, rax
    rdi = v19545;

    // 0x141271ab3: mov rcx, rdi
    rcx = v19556;

    // 0x141271aba: mov r8, rdi
    r8 = v19556;

    // 0x141271ae5: sub r9, r14
    r9 = t290;

    // 0x141271ae8: mov ecx, ebx
    rcx = t275;

    // 0x141271aea: mov rdi, r11
    rdi = v19309;

    // 0x141271aed: and cl, dil
    rcx = t291;

    // 0x141271b12: xor r15, rax
    r15 = v19666;

    // 0x141271b19: mov rcx, r15
    rcx = v19675;

    // 0x141271b20: mov rsi, r15
    rsi = v19675;

    // 0x141271b3b: sub rsi, r14
    rsi = t292;

    // 0x141271b3e: sub rsi, r9
    rsi = v19740;

    // 0x141271b4b: add r8, rsi
    r8 = t293;

    // 0x141271b58: mov rbx, qword ptr [rbp - 0x108]
    rbx = v10859;

    // 0x141271b5f: mov rsi, rbx
    rsi = v19768;

    // 0x141271b62: xor rsi, rax
    rsi = t294;

    // 0x141271b65: imul rsi, rax
    rsi = t295;

    // 0x141271b69: mov rcx, rsi
    rcx = v19779;

    // 0x141271b6c: shr rcx, 0x3c
    rcx = t296;

    // 0x141271b70: mov rdx, rsi
    rdx = v19779;

    // 0x141271b73: shr rdx, 0x20
    rdx = t297;

    // 0x141271b77: shr rdx, cl
    rdx = t298;

    // 0x141271b84: mov r11, rbx
    r11 = v19768;

    // 0x141271b87: mov r15, rbx
    r15 = v19768;

    // 0x141271b8a: xor r11, rdi
    r11 = t299;

    // 0x141271b8d: imul r11, rdi
    r11 = t300;

    // 0x141271b91: mov rcx, r11
    rcx = v19821;

    // 0x141271b94: shr rcx, 0x3c
    rcx = t301;

    // 0x141271b98: mov rbx, r11
    rbx = v19821;

    // 0x141271b9b: shr rbx, 0x20
    rbx = t302;

    // 0x141271b9f: shr rbx, cl
    rbx = t303;

    // 0x141271ba2: xor rdx, rsi
    rdx = t304;

    // 0x141271ba5: imul rdx, rax
    rdx = t305;

    // 0x141271ba9: xor rbx, r11
    rbx = t306;

    // 0x141271bac: imul rbx, rdi
    rbx = t307;

    // 0x141271bb0: xor rbx, rdx
    rbx = t308;

    // 0x141271bbd: xor rax, rbx
    rax = t309;

    // 0x141271bca: mov rdi, r15
    rdi = v19812;

    // 0x141271bcd: xor rdi, rsi
    rdi = t310;

    // 0x141271bd0: imul rdi, rsi
    rdi = t311;

    // 0x141271bd4: mov rcx, rdi
    rcx = v19899;

    // 0x141271bd7: shr rcx, 0x3c
    rcx = t312;

    // 0x141271bdb: mov rbx, rdi
    rbx = v19899;

    // 0x141271bde: shr rbx, 0x20
    rbx = t313;

    // 0x141271be2: shr rbx, cl
    rbx = t314;

    // 0x141271be5: xor rbx, rdi
    rbx = t315;

    // 0x141271be8: imul rbx, rsi
    rbx = t316;

    // 0x141271bec: xor rbx, rdx
    rbx = t317;

    // 0x141271bf9: xor r11, rbx
    r11 = t318;

    // 0x141271bfc: or r11, rax
    r11 = t319;

    // 0x141271bff: mov rax, r15
    rax = v19812;

    // 0x141271c0c: xor rax, rdi
    rax = t320;

    // 0x141271c0f: imul rax, rdi
    rax = t321;

    // 0x141271c13: mov rcx, rax
    rcx = v19973;

    // 0x141271c16: shr rcx, 0x3c
    rcx = t322;

    // 0x141271c1a: mov rsi, rax
    rsi = v19973;

    // 0x141271c1d: shr rsi, 0x20
    rsi = t323;

    // 0x141271c21: shr rsi, cl
    rsi = t324;

    // 0x141271c24: xor rsi, rax
    rsi = t325;

    // 0x141271c27: imul rsi, rdi
    rsi = t326;

    // 0x141271c2b: xor rsi, rdx
    rsi = t327;

    // 0x141271c38: xor rax, rsi
    rax = t328;

    // 0x141271c4e: lea r15, [r14 + r9]
    r15 = v19385;

    // 0x141271c52: add r15, r8
    r15 = v20055;

    // 0x141271c5f: sub rsi, r15
    rsi = t329;

    // 0x141271c62: mov rbx, rsi
    rbx = v20067;

    // 0x141271c69: or rax, r11
    rax = t330;

    // 0x141271c6c: sete r13b
    r13 = t331;

    // 0x141271c70: mov rax, qword ptr [rbp - 0x178]
    rax = v15217;

    // 0x141271c85: sete dl
    rdx = t332;

    // 0x141271c92: mov rax, qword ptr [rbp - 0xd8]
    rax = v14999;

    // 0x141271c99: xor rax, rdi
    rax = v20108;

    // 0x141271ca0: mov rcx, rax
    rcx = v20119;

    // 0x141271ca7: mov r11, rax
    r11 = v20119;

    // 0x141271cc3: sub r11, r15
    r11 = t333;

    // 0x141271cc6: sub r11, rbx
    r11 = v20177;

    // 0x141271cd3: add rcx, r11
    rcx = t334;

    // 0x141271cd6: or dl, r13b
    rdx = t335;

    // 0x141271cd9: movzx eax, dl
    rax = t336;

    // 0x141271cdc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9632;

    // 0x141271ce2: mov rdx, rax
    rdx = v20216;

    // 0x141271ce5: mov rax, qword ptr [rbp - 0xa0]
    rax = v10244;

    // 0x141271cef: add r14, qword ptr [rbp - 0x148]
    r14 = t337;

    // 0x141271cf6: add r14, r9
    r14 = v20234;

    // 0x141271cf9: add r14, r8
    r14 = v20242;

    // 0x141271cfc: sub rsi, rbx
    rsi = v20067;

    // 0x141271cff: add r14, rbx
    r14 = v20250;

    // 0x141271d06: mov rdi, rdx
    rdi = v20223;

    // 0x141271d0d: sub rsi, rcx
    rsi = v20258;

    // 0x141271d10: add r14, rcx
    r14 = v20266;

    // 0x141271d1a: mov r8, rax
    r8 = v20307;

    // 0x141271d21: add r14, rsi
    r14 = v20299;

    // 0x141271d39: add rax, qword ptr [rbp - 0x100]
    rax = v20347;

    // 0x141271d40: mov rdx, rax
    rdx = v20351;

    // 0x141271d5b: mov rsi, r8
    rsi = v20313;

    // 0x141271d5e: mov r11, qword ptr [rbp - 0x10]
    r11 = v20042;

    // 0x141271d62: or rsi, r11
    rsi = v20380;

    // 0x141271d69: or rcx, qword ptr [rbp - 0x98]
    rcx = v13421;

    // 0x141271d70: mov r8, qword ptr [rbp - 0x80]
    r8 = v19704;

    // 0x141271d74: or rcx, r8
    rcx = v20400;

    // 0x141271d77: or rcx, rsi
    rcx = v20409;

    // 0x141271d7a: or rcx, rdi
    rcx = v20416;

    // 0x141271d7d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v19633;

    // 0x141271d84: or rcx, rsi
    rcx = v20423;

    // 0x141271d8e: imul rdx, rcx
    rdx = v20359;

    // 0x141271daa: mov rax, qword ptr [rbp - 0x110]
    rax = v10794;

    // 0x141271db1: sub rcx, rax
    rcx = v20475;

    // 0x141271db4: mov r12, qword ptr [rbp - 0x78]
    r12 = v19311;

    // 0x141271dca: add rax, rcx
    rax = v20491;

    // 0x141271dcd: sub rdx, rax
    rdx = v20497;

    // 0x141271dd4: sub r10, rax
    r10 = v18494;

    // 0x141271dd7: sub r10, rdx
    r10 = v20521;

    // 0x141271dde: add r10, rdx
    r10 = v20517;

    // 0x141271de1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10872;

    // 0x141271de8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13123;

    // 0x141271dec: add rsi, rdi
    rsi = v20551;

    // 0x141271def: mov rbx, rsi
    rbx = v20553;

    // 0x141271df2: sub rbx, qword ptr [rbp - 0x1a0]
    rbx = v20561;

    // 0x141271e00: add rax, r10
    rax = v20541;

    // 0x141271e11: mov rsi, rdx
    rsi = v20615;

    // 0x141271e25: or rbx, rsi
    rbx = v20634;

    // 0x141271e28: mov r14, qword ptr [rbp - 0x58]
    r14 = v17943;

    // 0x141271e2c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v17972;

    // 0x141271e39: mov r9, rsi
    r9 = v20661;

    // 0x141271e3c: mov rsi, rdi
    rsi = v20652;

    // 0x141271e50: sub rbx, rax
    rbx = v20683;

    // 0x141271e6f: or rsi, r11
    rsi = v20739;

    // 0x141271e7d: sub rax, rbx
    rax = v20759;

    // 0x141271e80: add rax, rsi
    rax = v20753;

    // 0x141271e95: sub r13, r10
    r13 = v20785;

    // 0x141271e98: sub r13, rcx
    r13 = v20789;

    // 0x141271e9b: sub r13, rbx
    r13 = v20797;

    // 0x141271e9e: mov r10, qword ptr [rbp - 0x30]
    r10 = v20223;

    // 0x141271ea6: add rdi, rax
    rdi = v20815;

    // 0x141271ea9: sub r13, rax
    r13 = v20805;

    // 0x141271eac: mov r11, qword ptr [rbp - 0x38]
    r11 = v20307;

    // 0x141271eb4: add r13, rdi
    r13 = v20819;

    // 0x141271eb7: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v19128;

    // 0x141271ebe: not cl
    rcx = t338;

    // 0x141271ec0: mov rax, qword ptr [rbp - 0x98]
    rax = v13421;

    // 0x141271ec7: or al, cl
    rax = t339;

    // 0x141271ec9: movzx eax, al
    rax = t340;

    // 0x141271ed2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v10807;

    // 0x141271ef9: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v12944;

    // 0x141271f0d: or rax, rsi
    rax = v20907;

    // 0x141271f1a: imul rax, rsi
    rax = v20916;

    // 0x141271f22: mov rsi, r8
    rsi = v20894;

    // 0x141271f25: sub rsi, rcx
    rsi = t341;

    // 0x141271f28: add rax, rsi
    rax = t342;

    // 0x141271f2b: add r14, rsi
    r14 = t343;

    // 0x141271f2e: add rdi, rcx
    rdi = v20880;

    // 0x141271f3b: imul rsi, rcx
    rsi = t344;

    // 0x141271f3f: mov r9, qword ptr [rbp - 0x10]
    r9 = v20042;

    // 0x141271f47: add rdi, rax
    rdi = v20952;

    // 0x141271f4a: mov rcx, rdi
    rcx = v20972;

    // 0x141271f4d: sub r14, rax
    r14 = v20944;

    // 0x141271f50: sub r8, rax
    r8 = v20894;

    // 0x141271f53: add r8, rsi
    r8 = v20962;

    // 0x141271f56: mov rax, r14
    rax = v20982;

    // 0x141271f5d: add rcx, rax
    rcx = v20980;

    // 0x141271f60: sub r8, rax
    r8 = v20998;

    // 0x141271f67: add r8, rcx
    r8 = v21012;

    // 0x141271f74: mov rcx, qword ptr [rbp - 0x198]
    rcx = v13910;

    // 0x141271f7f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v17773;

    // 0x141271f87: mov rax, qword ptr [rbp - 0x1f0]
    rax = v9596;

    // 0x141271fa3: add rax, rcx
    rax = v21054;

    // 0x141271fa6: sub r14, rcx
    r14 = v21070;

    // 0x141271fa9: mov rcx, rsi
    rcx = v21050;

    // 0x141271fb3: add rax, rcx
    rax = v21074;

    // 0x141271fb6: sub r14, rcx
    r14 = v21082;

    // 0x141271fbd: add r14, rax
    r14 = v21104;

    // 0x141271fc0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v20382;

    // 0x141271fc4: or rcx, r10
    rcx = v20813;

    // 0x141271fd5: mov rax, qword ptr [rbp - 0x1d8]
    rax = v10820;

    // 0x141271fe4: add r12, rax
    r12 = v21154;

    // 0x141271fe7: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v10912;

    // 0x141271ff3: mov r15, qword ptr [rbp - 0x1c0]
    r15 = v10975;

    // 0x14127203b: mov rax, qword ptr [rbp - 0x18]
    rax = v18413;

    // 0x14127203f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v18434;

    // 0x14127204f: mov rax, qword ptr [rbp - 0x118]
    rax = v10995;

    // 0x141272074: mov r9, r11
    r9 = v21362;

    // 0x141272081: or rdi, r9
    rdi = v21379;

    // 0x1412720c7: or r10, r9
    r10 = v21498;

    // 0x1412720ca: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v20563;

    // 0x1412720d3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v15582;

    // 0x1412720df: add rax, rax
    rax = v21525;

    // 0x1412720e2: mov r9, rcx
    r9 = v21532;

    // 0x1412720e5: sub r9, rax
    r9 = v21548;

    // 0x1412720f6: mov rax, qword ptr [rbp - 0x1e0]
    rax = v10833;

    // 0x1412720fd: sub r10, rax
    r10 = v21560;

    // 0x141272105: mov r11, rcx
    r11 = v21532;

    // 0x141272118: mov rcx, qword ptr [rbp - 0x50]
    rcx = v19178;

    // 0x14127211c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v19243;

    // 0x141272131: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v20326;

    // 0x141272138: lea rdi, [rbx + rcx + 0x2598b]
    rdi = t345;

    // 0x141272144: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v9594;

    // 0x14127214e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v20454;

    // 0x141272172: mov r14, rcx
    r14 = v21620;

    // 0x141272185: or rdx, r9
    rdx = v21700;

    // 0x141272196: mov rcx, rax
    rcx = v21564;

    // 0x141272199: sub rdx, rax
    rdx = v21739;

    // 0x1412721aa: add rcx, r10
    rcx = v21574;

    // 0x1412721ad: sub rdx, r10
    rdx = v21745;

    // 0x1412721b0: sub rax, r10
    rax = v21755;

    // 0x1412721b3: mov r13, qword ptr [rbp - 0x30]
    r13 = v20223;

    // 0x1412721bb: add rcx, rdx
    rcx = v21785;

    // 0x1412721be: sub rax, rdx
    rax = v21775;

    // 0x1412721c1: mov r12, qword ptr [rbp - 0x38]
    r12 = v20307;

    // 0x1412721c9: add rax, rcx
    rax = v21789;

    // 0x1412721dd: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v10846;

    // 0x1412721e4: imul rax, rcx
    rax = t346;

    // 0x1412721e8: mov r15, qword ptr [rbp - 0x28]
    r15 = v21134;

    // 0x1412721f0: add rax, rcx
    rax = v21832;

    // 0x1412721fa: mov rax, qword ptr [rbp - 0x108]
    rax = v10859;

    // 0x141272201: sub rax, rsi
    rax = t347;

    // 0x141272204: imul rax, qword ptr [rbp - 0xa0]
    rax = v21865;

    // 0x14127220c: add rax, rsi
    rax = t348;

    // 0x141272220: add rcx, qword ptr [rbp - 0x60]
    rcx = t349;

    // 0x141272224: mov r8, qword ptr [rbp - 0x140]
    r8 = v10588;

    // 0x14127222b: imul rcx, r8
    rcx = t350;

    // 0x141272239: sub rax, rcx
    rax = t351;

    // 0x14127223c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v19311;

    // 0x141272244: add rax, rcx
    rax = v21908;

    // 0x141272251: sub rdx, rax
    rdx = t352;

    // 0x141272254: mov r11, qword ptr [rbp - 0x88]
    r11 = v19633;

    // 0x14127225f: lea rsi, [rax + rdx]
    rsi = v21928;

    // 0x14127226d: sub rcx, rsi
    rcx = t353;

    // 0x141272270: mov r9, qword ptr [rbp - 0x10]
    r9 = v20042;

    // 0x141272278: add rsi, r9
    rsi = v21952;

    // 0x14127227b: mov r10, qword ptr [rbp - 0x40]
    r10 = v20159;

    // 0x14127227f: sub r10, rsi
    r10 = t354;

    // 0x14127228c: add rsi, r10
    rsi = t355;

    // 0x141272293: sub rcx, r9
    rcx = v21956;

    // 0x141272296: sub rcx, rsi
    rcx = v22002;

    // 0x14127229d: add rax, qword ptr [rbp - 0x148]
    rax = t356;

    // 0x1412722a4: add rax, rdx
    rax = v22022;

    // 0x1412722a7: add rax, r9
    rax = v22030;

    // 0x1412722aa: add rax, rsi
    rax = v22038;

    // 0x1412722b7: add rdx, rax
    rdx = t357;

    // 0x1412722ba: add rdx, rcx
    rdx = v22056;

    // 0x1412722ce: imul rcx, r8
    rcx = t358;

    // 0x1412722dc: add rax, rcx
    rax = t359;

    // 0x1412722e3: sub rcx, rax
    rcx = v22085;

    // 0x1412722e6: add rbx, rcx
    rbx = t360;

    // 0x1412722ed: sub rcx, rbx
    rcx = v22103;

    // 0x1412722fa: add rdx, rcx
    rdx = t361;

    // 0x141272302: sub rcx, rdx
    rcx = v22123;

    // 0x14127230f: add rsi, rcx
    rsi = t362;

    // 0x141272316: add rax, qword ptr [rbp - 0x1f8]
    rax = v10688;

    // 0x14127231d: add rax, rbx
    rax = v22167;

    // 0x141272320: add rax, rdx
    rax = v22175;

    // 0x141272323: add rax, rsi
    rax = v22183;

    // 0x141272330: add rcx, rax
    rcx = t363;

    // 0x141272333: add rcx, qword ptr [rbp - 0x20]
    rcx = t364;

    // 0x141272337: mov r12, r14
    r12 = v21690;

    // 0x141272341: pop rbp
    rbp = v8687;

    // 0x1417d750f: mov rbp, rsp
    rbp = v22232;

    // 0x1417d7512: sub rsp, 0x1a8
    rsp = 0x7fff001fec88;

    // 0x1417d7519: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v9117;

    // 0x1417d7521: mov r13, qword ptr [r12 + 0x198]
    r13 = v22064;

    // 0x1417d7538: setb cl
    rcx = t365;

    // 0x1417d7551: seta cl
    rcx = t366;

    // 0x1417d7554: mov r9, rcx
    r9 = v22305;

    // 0x1417d7565: xor rax, r13
    rax = t367;

    // 0x1417d756f: mov rcx, rsi
    rcx = v22254;

    // 0x1417d7572: mov rdi, rsi
    rdi = v22254;

    // 0x1417d757f: add rcx, rax
    rcx = t368;

    // 0x1417d758c: add rax, rcx
    rax = t369;

    // 0x1417d758f: imul rax, r9
    rax = t370;

    // 0x1417d75b3: seta sil
    rsi = t371;

    // 0x1417d75cc: xor rcx, r13
    rcx = t372;

    // 0x1417d75da: add rcx, rdi
    rcx = t373;

    // 0x1417d75e7: add rdx, rcx
    rdx = t374;

    // 0x1417d75ee: mov r10, qword ptr [r12 + 0x158]
    r10 = v21844;

    // 0x1417d7602: mov edi, r10d
    rdi = t375;

    // 0x1417d7605: and edi, ecx
    rdi = t376;

    // 0x1417d760a: mov r8d, r10d
    r8 = t377;

    // 0x1417d760d: neg r8d
    r8 = t378;

    // 0x1417d7610: and r8d, ecx
    r8 = t379;

    // 0x1417d7613: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v8679;

    // 0x1417d761b: mov r15d, edx
    r15 = t380;

    // 0x1417d761e: sub r15d, r10d
    r15 = t381;

    // 0x1417d7621: and r15d, ecx
    r15 = t382;

    // 0x1417d7624: mov rdi, rdx
    rdi = v22551;

    // 0x1417d762e: shr rdi, 0x18
    rdi = t383;

    // 0x1417d7632: mov r9, r10
    r9 = v22490;

    // 0x1417d763c: shr r9, 0x18
    r9 = t384;

    // 0x1417d7640: mov ebx, r9d
    rbx = t385;

    // 0x1417d7643: and ebx, ecx
    rbx = t386;

    // 0x1417d7656: setne cl
    rcx = t387;

    // 0x1417d765e: seta bl
    rbx = t388;

    // 0x1417d7661: add edi, ebx
    rdi = t389;

    // 0x1417d7663: mov r8d, edi
    r8 = t389;

    // 0x1417d7666: sub r8d, r9d
    r8 = t390;

    // 0x1417d7669: mov rsi, r9
    rsi = v22606;

    // 0x1417d7673: sub r8d, ecx
    r8 = t391;

    // 0x1417d7676: mov r9d, r8d
    r9 = t391;

    // 0x1417d7679: shl r8, 0x18
    r8 = t392;

    // 0x1417d767d: or r15, r8
    r15 = t393;

    // 0x1417d7680: and r9d, r11d
    r9 = t394;

    // 0x1417d7683: mov r8, rdx
    r8 = v22551;

    // 0x1417d7686: shr r8, 0x30
    r8 = t395;

    // 0x1417d768a: shr r10, 0x30
    r10 = t396;

    // 0x1417d768e: mov rdx, r10
    rdx = v22741;

    // 0x1417d7698: lea r10d, [rsi + rcx]
    r10 = t397;

    // 0x1417d769c: neg r10d
    r10 = t398;

    // 0x1417d769f: and r10d, r11d
    r10 = t399;

    // 0x1417d76a8: seta r11b
    r11 = t400;

    // 0x1417d76b5: sete r9b
    r9 = t401;

    // 0x1417d76b9: and r9d, ebx
    r9 = t402;

    // 0x1417d76bc: or r9d, r11d
    r9 = t403;

    // 0x1417d76c6: setne dil
    rdi = t404;

    // 0x1417d76ca: sete bl
    rbx = t405;

    // 0x1417d76cd: and ebx, ecx
    rbx = t406;

    // 0x1417d76cf: or ebx, edi
    rbx = t407;

    // 0x1417d76d1: add r9d, r8d
    r9 = t408;

    // 0x1417d76d4: add ebx, edx
    rbx = t409;

    // 0x1417d76d6: sub r9d, ebx
    r9 = t410;

    // 0x1417d76d9: shl r9, 0x30
    r9 = t411;

    // 0x1417d76e7: mov rcx, r15
    rcx = v22717;

    // 0x1417d76ea: and rcx, rdx
    rcx = t412;

    // 0x1417d76ed: or rcx, r9
    rcx = t413;

    // 0x1417d76fa: mov r9, rcx
    r9 = v22916;

    // 0x1417d76fd: mov rdx, rcx
    rdx = v22916;

    // 0x1417d7700: xor r9, r8
    r9 = t414;

    // 0x1417d7703: imul r9, r8
    r9 = t415;

    // 0x1417d7707: mov rcx, r9
    rcx = v22936;

    // 0x1417d770a: shr rcx, 0x3c
    rcx = t416;

    // 0x1417d770e: mov r14, r9
    r14 = v22936;

    // 0x1417d7711: shr r14, 0x20
    r14 = t417;

    // 0x1417d7715: shr r14, cl
    r14 = t418;

    // 0x1417d7718: xor r14, r9
    r14 = t419;

    // 0x1417d771b: imul r14, r8
    r14 = t420;

    // 0x1417d7729: mov r9, rdx
    r9 = v22927;

    // 0x1417d772c: xor r9, r8
    r9 = t421;

    // 0x1417d772f: imul r9, r8
    r9 = t422;

    // 0x1417d7733: mov rcx, r9
    rcx = v22987;

    // 0x1417d7736: shr rcx, 0x3c
    rcx = t423;

    // 0x1417d773a: mov r10, r9
    r10 = v22987;

    // 0x1417d773d: shr r10, 0x20
    r10 = t424;

    // 0x1417d7741: shr r10, cl
    r10 = t425;

    // 0x1417d7744: xor r10, r9
    r10 = t426;

    // 0x1417d7747: imul r10, r8
    r10 = t427;

    // 0x1417d774b: xor r10, r14
    r10 = t428;

    // 0x1417d7760: setne sil
    rsi = t429;

    // 0x1417d776b: sete r11b
    r11 = t430;

    // 0x1417d7779: mov r9, rdx
    r9 = v22927;

    // 0x1417d7783: xor r9, r8
    r9 = t431;

    // 0x1417d7786: imul r9, r8
    r9 = t432;

    // 0x1417d778a: mov rcx, r9
    rcx = v23095;

    // 0x1417d778d: shr rcx, 0x3c
    rcx = t433;

    // 0x1417d7791: mov r10, r9
    r10 = v23095;

    // 0x1417d7794: shr r10, 0x20
    r10 = t434;

    // 0x1417d7798: shr r10, cl
    r10 = t435;

    // 0x1417d779b: xor r10, r9
    r10 = t436;

    // 0x1417d779e: imul r10, r8
    r10 = t437;

    // 0x1417d77a2: xor r10, r14
    r10 = t438;

    // 0x1417d77b6: setne sil
    rsi = t439;

    // 0x1417d77c1: sete bl
    rbx = t440;

    // 0x1417d77c4: and r11d, ebx
    r11 = t441;

    // 0x1417d77d5: mov r9, rdx
    r9 = v22927;

    // 0x1417d77d8: xor r9, r8
    r9 = t442;

    // 0x1417d77db: imul r9, r8
    r9 = t443;

    // 0x1417d77df: mov rcx, r9
    rcx = v23207;

    // 0x1417d77e2: shr rcx, 0x3c
    rcx = t444;

    // 0x1417d77e6: mov r10, r9
    r10 = v23207;

    // 0x1417d77e9: shr r10, 0x20
    r10 = t445;

    // 0x1417d77ed: shr r10, cl
    r10 = t446;

    // 0x1417d77f0: xor r10, r9
    r10 = t447;

    // 0x1417d77f3: imul r10, r8
    r10 = t448;

    // 0x1417d77f7: xor r10, r14
    r10 = t449;

    // 0x1417d780b: setne sil
    rsi = t450;

    // 0x1417d7816: sete dl
    rdx = t451;

    // 0x1417d782a: xor rcx, r13
    rcx = t452;

    // 0x1417d782d: mov r13, qword ptr [rbp - 0x18]
    r13 = v22442;

    // 0x1417d7831: add rcx, r13
    rcx = t453;

    // 0x1417d783e: add rsi, rcx
    rsi = t454;

    // 0x1417d7848: mov rcx, qword ptr [r12]
    rcx = v21607;

    // 0x1417d7853: mov rcx, qword ptr [r12 + 8]
    rcx = v21633;

    // 0x1417d785f: mov rcx, qword ptr [r12 + 0x48]
    rcx = v8655;

    // 0x1417d786b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v8851;

    // 0x1417d787a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v9192;

    // 0x1417d7889: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v21124;

    // 0x1417d7895: mov rcx, qword ptr [r12 + 0x100]
    rcx = v8857;

    // 0x1417d78c2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v21877;

    // 0x1417d78e6: mov r9, rax
    r9 = v23476;

    // 0x1417d78e9: mov rdi, rax
    rdi = v23476;

    // 0x1417d78f3: mov rcx, r9
    rcx = v23491;

    // 0x1417d78fa: mov rax, r9
    rax = v23491;

    // 0x1417d790e: mov r15, rdi
    r15 = v23482;

    // 0x1417d7918: mov rcx, r15
    rcx = v23531;

    // 0x1417d791f: mov r10, r15
    r10 = v23531;

    // 0x1417d7926: shr r10, cl
    r10 = v23546;

    // 0x1417d7933: imul r10, rbx
    r10 = 0x2e9fb1ad2b0c6a0b;

    // 0x1417d7937: mov r8d, r11d
    r8 = t441;

    // 0x1417d793a: and r8d, edx
    r8 = t455;

    // 0x1417d7941: mov rcx, qword ptr [rbp - 0x10]
    rcx = v22471;

    // 0x1417d7945: imul rcx, r8
    rcx = t456;

    // 0x1417d7949: mov r11, qword ptr [rbp - 0x20]
    r11 = v22492;

    // 0x1417d794d: add rcx, r11
    rcx = t457;

    // 0x1417d7950: imul rcx, qword ptr [rbp - 0x60]
    rcx = t458;

    // 0x1417d7989: mov r8, rdi
    r8 = v23482;

    // 0x1417d7993: mov rcx, r8
    rcx = v23699;

    // 0x1417d799a: mov r9, r8
    r9 = v23699;

    // 0x1417d79a1: shr r9, cl
    r9 = v23714;

    // 0x1417d79d9: mov r8, rdi
    r8 = v23482;

    // 0x1417d79df: imul r8, rax
    r8 = 0xb7702152afa878c4;

    // 0x1417d79e3: mov rcx, r8
    rcx = v23803;

    // 0x1417d79ea: mov r9, r8
    r9 = v23803;

    // 0x1417d79ff: xor r9, r10
    r9 = 0xd4703e66efb2a0cb;

    // 0x1417d7a13: setne dl
    rdx = 0x1;

    // 0x1417d7a1d: sete bl
    rbx = 0x0;

    // 0x1417d7a2d: mov r15, qword ptr [rbp - 0x68]
    r15 = v22256;

    // 0x1417d7a31: xor rcx, r15
    rcx = t459;

    // 0x1417d7a34: add rcx, r13
    rcx = t460;

    // 0x1417d7a41: add rdi, rcx
    rdi = t461;

    // 0x1417d7a47: and eax, ebx
    rax = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t469;
    *(uint8_t*)0x7fff001fee76 = t470;
    *(uint8_t*)0x7fff001fee75 = t471;
    *(uint8_t*)0x7fff001fee74 = t472;
    *(uint8_t*)0x7fff001fee73 = t473;
    *(uint8_t*)0x7fff001fee72 = t474;
    *(uint8_t*)0x7fff001fee71 = t475;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t476;
    *(uint8_t*)0x7fff001fee96 = t477;
    *(uint8_t*)0x7fff001fee95 = t478;
    *(uint8_t*)0x7fff001fee94 = t479;
    *(uint8_t*)0x7fff001fee93 = t480;
    *(uint8_t*)0x7fff001fee92 = t481;
    *(uint8_t*)0x7fff001fee91 = t482;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t483;
    *(uint8_t*)0x7fff001feece = t484;
    *(uint8_t*)0x7fff001feecd = t485;
    *(uint8_t*)0x7fff001feecc = t486;
    *(uint8_t*)0x7fff001feecb = t487;
    *(uint8_t*)0x7fff001feeca = t488;
    *(uint8_t*)0x7fff001feec9 = t489;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t490;
    *(uint8_t*)0x7fff001fee26 = t491;
    *(uint8_t*)0x7fff001fee25 = t492;
    *(uint8_t*)0x7fff001fee24 = t493;
    *(uint8_t*)0x7fff001fee23 = t494;
    *(uint8_t*)0x7fff001fee22 = t495;
    *(uint8_t*)0x7fff001fee21 = t496;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t497;
    *(uint8_t*)0x7fff001fef2e = t498;
    *(uint8_t*)0x7fff001fef2d = t499;
    *(uint8_t*)0x7fff001fef2c = t500;
    *(uint8_t*)0x7fff001fef2b = t501;
    *(uint8_t*)0x7fff001fef2a = t502;
    *(uint8_t*)0x7fff001fef29 = t503;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t504;
    *(uint8_t*)0x7fff001fef3e = t505;
    *(uint8_t*)0x7fff001fef3d = t506;
    *(uint8_t*)0x7fff001fef3c = t507;
    *(uint8_t*)0x7fff001fef3b = t508;
    *(uint8_t*)0x7fff001fef3a = t509;
    *(uint8_t*)0x7fff001fef39 = t510;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t511;
    *(uint8_t*)0x7fff001fef46 = t512;
    *(uint8_t*)0x7fff001fef45 = t513;
    *(uint8_t*)0x7fff001fef44 = t514;
    *(uint8_t*)0x7fff001fef43 = t515;
    *(uint8_t*)0x7fff001fef42 = t516;
    *(uint8_t*)0x7fff001fef41 = t517;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t518;
    *(uint8_t*)0x7fff001fef66 = t519;
    *(uint8_t*)0x7fff001fef65 = t520;
    *(uint8_t*)0x7fff001fef64 = t521;
    *(uint8_t*)0x7fff001fef63 = t522;
    *(uint8_t*)0x7fff001fef62 = t523;
    *(uint8_t*)0x7fff001fef61 = t524;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t525;
    *(uint8_t*)0x7fff001fef96 = t526;
    *(uint8_t*)0x7fff001fef95 = t527;
    *(uint8_t*)0x7fff001fef94 = t528;
    *(uint8_t*)0x7fff001fef93 = t529;
    *(uint8_t*)0x7fff001fef92 = t530;
    *(uint8_t*)0x7fff001fef91 = t531;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t532;
    *(uint8_t*)0x7fff001fef9e = t533;
    *(uint8_t*)0x7fff001fef9d = t534;
    *(uint8_t*)0x7fff001fef9c = t535;
    *(uint8_t*)0x7fff001fef9b = t536;
    *(uint8_t*)0x7fff001fef9a = t537;
    *(uint8_t*)0x7fff001fef99 = t538;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14043f9b2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141df460d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141df461e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414793a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t518;
    *(uint8_t*)0x7fff001fee36 = t519;
    *(uint8_t*)0x7fff001fee35 = t520;
    *(uint8_t*)0x7fff001fee34 = t521;
    *(uint8_t*)0x7fff001fee33 = t522;
    *(uint8_t*)0x7fff001fee32 = t523;
    *(uint8_t*)0x7fff001fee31 = t524;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414793be: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x141479461: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v2949;

    // 0x141479475: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2889;

    // 0x1414794ac: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2945;

    // 0x1414794bd: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x141479509: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3159;

    // 0x14147952b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5adc900914bc403;

    // 0x14147953e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5adc900914bc404;

    // 0x141479558: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3227;

    // 0x141479569: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x774dd5d081bcf1ba;

    // 0x141479581: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3293;

    // 0x1414795bb: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3361;

    // 0x1414795d0: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3408;

    // 0x1414795dc: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t546;
    *(uint8_t*)0x7fff001fedee = t547;
    *(uint8_t*)0x7fff001feded = t548;
    *(uint8_t*)0x7fff001fedec = t549;
    *(uint8_t*)0x7fff001fedeb = t550;
    *(uint8_t*)0x7fff001fedea = t551;
    *(uint8_t*)0x7fff001fede9 = t552;
    *(uint64_t*)0x7fff001fede8 = v3421;

    // 0x1414795e5: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3434;

    // 0x1414795f4: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3447;

    // 0x141479603: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t553;
    *(uint8_t*)0x7fff001fed16 = t554;
    *(uint8_t*)0x7fff001fed15 = t555;
    *(uint8_t*)0x7fff001fed14 = t556;
    *(uint8_t*)0x7fff001fed13 = t557;
    *(uint8_t*)0x7fff001fed12 = t558;
    *(uint8_t*)0x7fff001fed11 = t559;
    *(uint64_t*)0x7fff001fed10 = v3460;

    // 0x141479612: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t560;
    *(uint8_t*)0x7fff001feda6 = t561;
    *(uint8_t*)0x7fff001feda5 = t562;
    *(uint8_t*)0x7fff001feda4 = t563;
    *(uint8_t*)0x7fff001feda3 = t564;
    *(uint8_t*)0x7fff001feda2 = t565;
    *(uint8_t*)0x7fff001feda1 = t566;
    *(uint64_t*)0x7fff001feda0 = v3473;

    // 0x141479629: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t567;
    *(uint8_t*)0x7fff001fed56 = t568;
    *(uint8_t*)0x7fff001fed55 = t569;
    *(uint8_t*)0x7fff001fed54 = t570;
    *(uint8_t*)0x7fff001fed53 = t571;
    *(uint8_t*)0x7fff001fed52 = t572;
    *(uint8_t*)0x7fff001fed51 = t573;
    *(uint64_t*)0x7fff001fed50 = v3488;

    // 0x141479649: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3507;

    // 0x14147965d: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3527;

    // 0x141479667: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t574;
    *(uint8_t*)0x7fff001fed2e = t575;
    *(uint8_t*)0x7fff001fed2d = t576;
    *(uint8_t*)0x7fff001fed2c = t577;
    *(uint8_t*)0x7fff001fed2b = t578;
    *(uint8_t*)0x7fff001fed2a = t579;
    *(uint8_t*)0x7fff001fed29 = t580;
    *(uint64_t*)0x7fff001fed28 = v3546;

    // 0x14147968f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v3580;

    // 0x1414796a5: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t588;
    *(uint8_t*)0x7fff001fed9e = t589;
    *(uint8_t*)0x7fff001fed9d = t590;
    *(uint8_t*)0x7fff001fed9c = t591;
    *(uint8_t*)0x7fff001fed9b = t592;
    *(uint8_t*)0x7fff001fed9a = t593;
    *(uint8_t*)0x7fff001fed99 = t594;
    *(uint64_t*)0x7fff001fed98 = v3613;

    // 0x1414796ac: cmp rax, rdx
    *(bytes<0>*)<sym> = v3597;

    // 0x1414796af: adc esi, edi
    *(bytes<0>*)<sym> = t595;

    // 0x1414796cf: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v3567;

    // 0x1414796ed: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x141479701: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3225;

    // 0x141479708: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3192;

    // 0x141479719: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3786;

    // 0x141479740: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3287;

    // 0x14147974b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3882;

    // 0x141479784: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t596;
    *(uint8_t*)0x7fff001fedde = t597;
    *(uint8_t*)0x7fff001feddd = t598;
    *(uint8_t*)0x7fff001feddc = t599;
    *(uint8_t*)0x7fff001feddb = t600;
    *(uint8_t*)0x7fff001fedda = t601;
    *(uint8_t*)0x7fff001fedd9 = t602;
    *(uint64_t*)0x7fff001fedd8 = v3924;

    // 0x14147978c: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1414797ae: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3899;

    // 0x1414797c8: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xfe1ff000;

    // 0x1414797f1: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfe3fff81;

    // 0x1414797f9: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1c0007f;

    // 0x14147988b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4300;

    // 0x1414798c7: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4269;

    // 0x1414798d9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4e8c246ba421cf7a;

    // 0x1414798e0: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4422;

    // 0x141479926: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4504;

    // 0x1414799b4: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t603;
    *(uint8_t*)0x7fff001fed6e = t604;
    *(uint8_t*)0x7fff001fed6d = t605;
    *(uint8_t*)0x7fff001fed6c = t606;
    *(uint8_t*)0x7fff001fed6b = t607;
    *(uint8_t*)0x7fff001fed6a = t608;
    *(uint8_t*)0x7fff001fed69 = t609;
    *(uint64_t*)0x7fff001fed68 = v3922;

    // 0x1414799f5: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141479a17: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xffc00080;

    // 0x141479a1f: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x141479a43: mov qword ptr [r10 + r9], rax
    *(uint64_t*)0x7fff001fed40 = v4911;

    // 0x141479aa5: mov qword ptr [rdx + r9], rsi
    *(uint64_t*)0x7fff001fed40 = v5018;

    // 0x141479acb: mov qword ptr [r9 + rcx], rdi
    *(uint8_t*)0x7fff001fed47 = t610;
    *(uint8_t*)0x7fff001fed46 = t611;
    *(uint8_t*)0x7fff001fed45 = t612;
    *(uint8_t*)0x7fff001fed44 = t613;
    *(uint8_t*)0x7fff001fed43 = t614;
    *(uint8_t*)0x7fff001fed42 = t615;
    *(uint8_t*)0x7fff001fed41 = t616;
    *(uint64_t*)0x7fff001fed40 = v4994;

    // 0x141479af2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5124;

    // 0x141479bd4: cmp r10, rsi
    *(bytes<0>*)<sym> = v5382;

    // 0x141479bd7: adc edi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t617;

    // 0x141479bdd: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t618;
    *(uint8_t*)0x7fff001ff00e = t619;
    *(uint8_t*)0x7fff001ff00d = t620;
    *(uint8_t*)0x7fff001ff00c = t621;
    *(uint8_t*)0x7fff001ff00b = t622;
    *(uint8_t*)0x7fff001ff00a = t623;
    *(uint8_t*)0x7fff001ff009 = t624;
    *(uint64_t*)0x7fff001ff008 = v5351;

    // 0x141479c0c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5476;

    // 0x141479c2d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5514;

    // 0x141479c8a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5673;

    // 0x141479c91: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141479c97: cmp edx, edi
    *(bytes<0>*)<sym> = 0x8992f;

    // 0x141479cf9: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v5840;

    // 0x141479de5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6109;

    // 0x141479e3e: cmp r8, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x141479e70: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v6276;

    // 0x141479e99: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6342;

    // 0x141479e9d: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6137;

    // 0x141479f7a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t626;
    *(uint8_t*)0x7fff001fedc6 = t627;
    *(uint8_t*)0x7fff001fedc5 = t628;
    *(uint8_t*)0x7fff001fedc4 = t629;
    *(uint8_t*)0x7fff001fedc3 = t630;
    *(uint8_t*)0x7fff001fedc2 = t631;
    *(uint8_t*)0x7fff001fedc1 = t632;
    *(uint64_t*)0x7fff001fedc0 = v6394;

    // 0x141479fc0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6679;

    // 0x141479ffd: mov dword ptr [r11 + rcx], eax
    *(uint32_t*)0x7fff001fede0 = 0x7f68992f;

    // 0x14147a00b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t633;
    *(uint8_t*)0x7fff001feda6 = t634;
    *(uint8_t*)0x7fff001feda5 = t635;
    *(uint8_t*)0x7fff001feda4 = t636;
    *(uint8_t*)0x7fff001feda3 = t637;
    *(uint8_t*)0x7fff001feda2 = t638;
    *(uint8_t*)0x7fff001feda1 = t639;
    *(uint64_t*)0x7fff001feda0 = v6774;

    // 0x14147a0df: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7025;

    // 0x14147a12c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdc58c76e4b00a7a;

    // 0x14147a168: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7200;

    // 0x14147a1a4: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7306;

    // 0x14147a26c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7551;

    // 0x14147a2dd: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7665;

    // 0x14147a3f0: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v7595;

    // 0x14147a42b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8019;

    // 0x14147a44b: sub qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t640;
    *(uint8_t*)0x7fff001fed56 = t641;
    *(uint8_t*)0x7fff001fed55 = t642;
    *(uint8_t*)0x7fff001fed54 = t643;
    *(uint8_t*)0x7fff001fed53 = t644;
    *(uint8_t*)0x7fff001fed52 = t645;
    *(uint8_t*)0x7fff001fed51 = t646;
    *(uint64_t*)0x7fff001fed50 = t647;

    // 0x14147a460: mov qword ptr [r8], rax
    *(uint64_t*)0x7fff001fee40 = v8011;

    // 0x14147a463: mov qword ptr [r8 + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v7575;

    // 0x14147a467: mov qword ptr [r8 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v7597;

    // 0x14147a472: mov qword ptr [r8 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v8117;

    // 0x14147a479: mov qword ptr [r8 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v7908;

    // 0x14147a480: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t648;
    *(uint8_t*)0x7fff001fef3e = t649;
    *(uint8_t*)0x7fff001fef3d = t650;
    *(uint8_t*)0x7fff001fef3c = t651;
    *(uint8_t*)0x7fff001fef3b = t652;
    *(uint8_t*)0x7fff001fef3a = t653;
    *(uint8_t*)0x7fff001fef39 = t654;
    *(uint64_t*)0x7fff001fef38 = v7973;

    // 0x14147a487: mov qword ptr [r8 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t655;
    *(uint8_t*)0x7fff001fef96 = t656;
    *(uint8_t*)0x7fff001fef95 = t657;
    *(uint8_t*)0x7fff001fef94 = t658;
    *(uint8_t*)0x7fff001fef93 = t659;
    *(uint8_t*)0x7fff001fef92 = t660;
    *(uint8_t*)0x7fff001fef91 = t661;
    *(uint64_t*)0x7fff001fef90 = v8050;

    // 0x14147a545: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t662;
    *(uint8_t*)0x7fff001fefb6 = t663;
    *(uint8_t*)0x7fff001fefb5 = t664;
    *(uint8_t*)0x7fff001fefb4 = t665;
    *(uint8_t*)0x7fff001fefb3 = t666;
    *(uint8_t*)0x7fff001fefb2 = t667;
    *(uint8_t*)0x7fff001fefb1 = t668;
    *(uint64_t*)0x7fff001fefb0 = v8337;

    // 0x14147a5b3: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8470;

    // 0x140478cce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x140478cd2;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t669;
    *(uint8_t*)0x7fff001feff6 = t670;
    *(uint8_t*)0x7fff001feff5 = t671;
    *(uint8_t*)0x7fff001feff4 = t672;
    *(uint8_t*)0x7fff001feff3 = t673;
    *(uint8_t*)0x7fff001feff2 = t674;
    *(uint8_t*)0x7fff001feff1 = t675;
    *(uint64_t*)0x7fff001feff0 = v8681;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t676;
    *(uint8_t*)0x7fff001fefee = t677;
    *(uint8_t*)0x7fff001fefed = t678;
    *(uint8_t*)0x7fff001fefec = t679;
    *(uint8_t*)0x7fff001fefeb = t680;
    *(uint8_t*)0x7fff001fefea = t681;
    *(uint8_t*)0x7fff001fefe9 = t682;
    *(uint64_t*)0x7fff001fefe8 = v8657;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t683;
    *(uint8_t*)0x7fff001fefe6 = t684;
    *(uint8_t*)0x7fff001fefe5 = t685;
    *(uint8_t*)0x7fff001fefe4 = t686;
    *(uint8_t*)0x7fff001fefe3 = t687;
    *(uint8_t*)0x7fff001fefe2 = t688;
    *(uint8_t*)0x7fff001fefe1 = t689;
    *(uint64_t*)0x7fff001fefe0 = v8665;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t690;
    *(uint8_t*)0x7fff001fefde = t691;
    *(uint8_t*)0x7fff001fefdd = t692;
    *(uint8_t*)0x7fff001fefdc = t693;
    *(uint8_t*)0x7fff001fefdb = t694;
    *(uint8_t*)0x7fff001fefda = t695;
    *(uint8_t*)0x7fff001fefd9 = t696;
    *(uint64_t*)0x7fff001fefd8 = v8697;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t697;
    *(uint8_t*)0x7fff001fefd6 = t698;
    *(uint8_t*)0x7fff001fefd5 = t699;
    *(uint8_t*)0x7fff001fefd4 = t700;
    *(uint8_t*)0x7fff001fefd3 = t701;
    *(uint8_t*)0x7fff001fefd2 = t702;
    *(uint8_t*)0x7fff001fefd1 = t703;
    *(uint64_t*)0x7fff001fefd0 = v8695;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v8701;

    // 0x140478cda: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x140478cdf;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v8812;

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
    *(uint64_t*)0x7fff001fee70 = v8797;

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
    *(uint64_t*)0x7fff001fee88 = v8655;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t704;
    *(uint8_t*)0x7fff001fee96 = t705;
    *(uint8_t*)0x7fff001fee95 = t706;
    *(uint8_t*)0x7fff001fee94 = t707;
    *(uint8_t*)0x7fff001fee93 = t708;
    *(uint8_t*)0x7fff001fee92 = t709;
    *(uint8_t*)0x7fff001fee91 = t710;
    *(uint64_t*)0x7fff001fee90 = v8854;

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
    *(uint8_t*)0x7fff001feecf = t711;
    *(uint8_t*)0x7fff001feece = t712;
    *(uint8_t*)0x7fff001feecd = t713;
    *(uint8_t*)0x7fff001feecc = t714;
    *(uint8_t*)0x7fff001feecb = t715;
    *(uint8_t*)0x7fff001feeca = t716;
    *(uint8_t*)0x7fff001feec9 = t717;
    *(uint64_t*)0x7fff001feec8 = v8851;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8793;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9069;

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
    *(uint64_t*)0x7fff001fee30 = v9083;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9117;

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
    *(uint8_t*)0x7fff001fee2d = 0xaf;
    *(uint8_t*)0x7fff001fee2c = 0xd7;
    *(uint8_t*)0x7fff001fee2a = 0x55;
    *(uint8_t*)0x7fff001fee29 = 0x8c;
    *(uint64_t*)0x7fff001fee28 = v9130;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t718;
    *(uint8_t*)0x7fff001fee26 = t719;
    *(uint8_t*)0x7fff001fee25 = t720;
    *(uint8_t*)0x7fff001fee24 = t721;
    *(uint8_t*)0x7fff001fee23 = t722;
    *(uint8_t*)0x7fff001fee22 = t723;
    *(uint8_t*)0x7fff001fee21 = t724;
    *(uint64_t*)0x7fff001fee20 = v8845;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v9192;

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
    *(uint8_t*)0x7fff001fef2f = t725;
    *(uint8_t*)0x7fff001fef2e = t726;
    *(uint8_t*)0x7fff001fef2d = t727;
    *(uint8_t*)0x7fff001fef2c = t728;
    *(uint8_t*)0x7fff001fef2b = t729;
    *(uint8_t*)0x7fff001fef2a = t730;
    *(uint8_t*)0x7fff001fef29 = t731;
    *(uint64_t*)0x7fff001fef28 = v8675;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v9208;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t732;
    *(uint8_t*)0x7fff001fef3e = t733;
    *(uint8_t*)0x7fff001fef3d = t734;
    *(uint8_t*)0x7fff001fef3c = t735;
    *(uint8_t*)0x7fff001fef3b = t736;
    *(uint8_t*)0x7fff001fef3a = t737;
    *(uint8_t*)0x7fff001fef39 = t738;
    *(uint64_t*)0x7fff001fef38 = v8679;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t739;
    *(uint8_t*)0x7fff001fef46 = t740;
    *(uint8_t*)0x7fff001fef45 = t741;
    *(uint8_t*)0x7fff001fef44 = t742;
    *(uint8_t*)0x7fff001fef43 = t743;
    *(uint8_t*)0x7fff001fef42 = t744;
    *(uint8_t*)0x7fff001fef41 = t745;
    *(uint64_t*)0x7fff001fef40 = v8857;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v8683;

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
    *(uint8_t*)0x7fff001fef67 = t746;
    *(uint8_t*)0x7fff001fef66 = t747;
    *(uint8_t*)0x7fff001fef65 = t748;
    *(uint8_t*)0x7fff001fef64 = t749;
    *(uint8_t*)0x7fff001fef63 = t750;
    *(uint8_t*)0x7fff001fef62 = t751;
    *(uint8_t*)0x7fff001fef61 = t752;
    *(uint64_t*)0x7fff001fef60 = v8687;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v8689;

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
    *(uint8_t*)0x7fff001fef97 = t753;
    *(uint8_t*)0x7fff001fef96 = t754;
    *(uint8_t*)0x7fff001fef95 = t755;
    *(uint8_t*)0x7fff001fef94 = t756;
    *(uint8_t*)0x7fff001fef93 = t757;
    *(uint8_t*)0x7fff001fef92 = t758;
    *(uint8_t*)0x7fff001fef91 = t759;
    *(uint64_t*)0x7fff001fef90 = v9205;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t760;
    *(uint8_t*)0x7fff001fef9e = t761;
    *(uint8_t*)0x7fff001fef9d = t762;
    *(uint8_t*)0x7fff001fef9c = t763;
    *(uint8_t*)0x7fff001fef9b = t764;
    *(uint8_t*)0x7fff001fef9a = t765;
    *(uint8_t*)0x7fff001fef99 = t766;
    *(uint64_t*)0x7fff001fef98 = v8848;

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
    *(uint8_t*)0x7fff001fefb7 = t767;
    *(uint8_t*)0x7fff001fefb6 = t768;
    *(uint8_t*)0x7fff001fefb5 = t769;
    *(uint8_t*)0x7fff001fefb4 = t770;
    *(uint8_t*)0x7fff001fefb3 = t771;
    *(uint8_t*)0x7fff001fefb2 = t772;
    *(uint8_t*)0x7fff001fefb1 = t773;
    *(uint64_t*)0x7fff001fefb0 = v8701;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140478ce9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9479;

    // 0x140eefff4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9512;

    // 0x140ef0005: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9533;

    // 0x14126fe82: push rbp
    *(uint8_t*)0x7fff001fee37 = t746;
    *(uint8_t*)0x7fff001fee36 = t747;
    *(uint8_t*)0x7fff001fee35 = t748;
    *(uint8_t*)0x7fff001fee34 = t749;
    *(uint8_t*)0x7fff001fee33 = t750;
    *(uint8_t*)0x7fff001fee32 = t751;
    *(uint8_t*)0x7fff001fee31 = t752;
    *(uint64_t*)0x7fff001fee30 = v8687;

    // 0x14126fe98: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0x51;
    *(uint8_t*)0x7fff001fec45 = 0xaf;
    *(uint8_t*)0x7fff001fec44 = 0xd7;
    *(uint8_t*)0x7fff001fec43 = 0xed;
    *(uint8_t*)0x7fff001fec42 = 0x55;
    *(uint8_t*)0x7fff001fec41 = 0x8c;
    *(uint64_t*)0x7fff001fec40 = v9596;

    // 0x14126febb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x532f6fab9034a7fc;

    // 0x14126fed4: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9611;

    // 0x14126fee2: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t774;
    *(uint8_t*)0x7fff001fed5e = t775;
    *(uint8_t*)0x7fff001fed5d = t776;
    *(uint8_t*)0x7fff001fed5c = t777;
    *(uint8_t*)0x7fff001fed5b = t778;
    *(uint8_t*)0x7fff001fed5a = t779;
    *(uint8_t*)0x7fff001fed59 = t780;
    *(uint64_t*)0x7fff001fed58 = v9658;

    // 0x14126ff7d: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v9701;

    // 0x14127000f: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t781;
    *(uint8_t*)0x7fff001fede6 = t782;
    *(uint8_t*)0x7fff001fede5 = t783;
    *(uint8_t*)0x7fff001fede4 = t784;
    *(uint8_t*)0x7fff001fede3 = t785;
    *(uint8_t*)0x7fff001fede2 = t786;
    *(uint8_t*)0x7fff001fede1 = t787;
    *(uint64_t*)0x7fff001fede0 = v9985;

    // 0x141270046: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v10057;

    // 0x141270050: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141270069: cmp si, di
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x1412700a8: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10244;

    // 0x141270127: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = t788;
    *(uint8_t*)0x7fff001fec7e = t789;
    *(uint8_t*)0x7fff001fec7d = t790;
    *(uint8_t*)0x7fff001fec7c = t791;
    *(uint8_t*)0x7fff001fec7b = t792;
    *(uint8_t*)0x7fff001fec7a = t793;
    *(uint8_t*)0x7fff001fec79 = t794;
    *(uint64_t*)0x7fff001fec78 = v10277;

    // 0x14127015d: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t795;
    *(uint8_t*)0x7fff001fed3e = t796;
    *(uint8_t*)0x7fff001fed3d = t797;
    *(uint8_t*)0x7fff001fed3c = t798;
    *(uint8_t*)0x7fff001fed3b = t799;
    *(uint8_t*)0x7fff001fed3a = t800;
    *(uint8_t*)0x7fff001fed39 = t801;
    *(uint64_t*)0x7fff001fed38 = v10364;

    // 0x141270171: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v9632;

    // 0x1412701ba: cmp rdi, rcx
    *(bytes<0>*)<sym> = t802;

    // 0x1412701c5: and ecx, eax
    *(bytes<0>*)<sym> = t803;

    // 0x1412701ca: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t804;
    *(uint8_t*)0x7fff001fecf6 = t805;
    *(uint8_t*)0x7fff001fecf5 = t806;
    *(uint8_t*)0x7fff001fecf4 = t807;
    *(uint8_t*)0x7fff001fecf3 = t808;
    *(uint8_t*)0x7fff001fecf2 = t809;
    *(uint8_t*)0x7fff001fecf1 = t810;
    *(uint64_t*)0x7fff001fecf0 = v10588;

    // 0x1412701f0: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10621;

    // 0x1412701f7: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xf0;
    *(uint64_t*)0x7fff001fec80 = v10617;

    // 0x141270211: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v10663;

    // 0x14127022a: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t811;
    *(uint8_t*)0x7fff001fec3e = t812;
    *(uint8_t*)0x7fff001fec3d = t813;
    *(uint8_t*)0x7fff001fec3c = t814;
    *(uint8_t*)0x7fff001fec3b = t815;
    *(uint8_t*)0x7fff001fec3a = t816;
    *(uint8_t*)0x7fff001fec39 = t817;
    *(uint64_t*)0x7fff001fec38 = v10688;

    // 0x14127023b: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v10709;

    // 0x14127024f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10738;

    // 0x141270253: mov qword ptr [rbp - 0x1d0], r13
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xee;
    *(uint64_t*)0x7fff001fec60 = v9594;

    // 0x14127025e: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v10768;

    // 0x141270269: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v10781;

    // 0x141270274: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v10794;

    // 0x141270282: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t818;
    *(uint8_t*)0x7fff001fecfe = t819;
    *(uint8_t*)0x7fff001fecfd = t820;
    *(uint8_t*)0x7fff001fecfc = t821;
    *(uint8_t*)0x7fff001fecfb = t822;
    *(uint8_t*)0x7fff001fecfa = t823;
    *(uint8_t*)0x7fff001fecf9 = t824;
    *(uint64_t*)0x7fff001fecf8 = v10807;

    // 0x141270290: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10820;

    // 0x14127029e: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10833;

    // 0x1412702ac: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t825;
    *(uint8_t*)0x7fff001fec4e = t826;
    *(uint8_t*)0x7fff001fec4d = t827;
    *(uint8_t*)0x7fff001fec4c = t828;
    *(uint8_t*)0x7fff001fec4b = t829;
    *(uint8_t*)0x7fff001fec4a = t830;
    *(uint8_t*)0x7fff001fec49 = t831;
    *(uint64_t*)0x7fff001fec48 = v10846;

    // 0x1412702ba: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t832;
    *(uint8_t*)0x7fff001fed2e = t833;
    *(uint8_t*)0x7fff001fed2d = t834;
    *(uint8_t*)0x7fff001fed2c = t835;
    *(uint8_t*)0x7fff001fed2b = t836;
    *(uint8_t*)0x7fff001fed2a = t837;
    *(uint8_t*)0x7fff001fed29 = t838;
    *(uint64_t*)0x7fff001fed28 = v10859;

    // 0x1412702c6: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10872;

    // 0x1412702d8: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v10897;

    // 0x1412702eb: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xee;

    // 0x1412702f0: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141270329: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xf0;
    *(uint64_t*)0x7fff001fec68 = v10912;

    // 0x141270338: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v10975;

    // 0x14127034f: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v10995;

    // 0x14127035b: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141270365: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141270392: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0xfe01;

    // 0x14127039c: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x1412703ab: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412703b6: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141270416: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11409;

    // 0x141270421: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfffffc43;

    // 0x141270447: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v11514;

    // 0x141270461: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11550;

    // 0x141270493: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11643;

    // 0x1412704b7: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v11699;

    // 0x1412704bd: cmp si, ax
    *(bytes<0>*)<sym> = 0xfe4b;

    // 0x1412704c3: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11732;

    // 0x1412704d3: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v11754;

    // 0x1412704e7: test r12d, 0xfff
    *(bytes<0>*)<sym> = 0xc4b;

    // 0x1412704fa: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfffffc4b;

    // 0x141270514: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xfa80;

    // 0x14127055a: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0xf320;

    // 0x141270566: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0xfb91;

    // 0x141270592: cmp word ptr [rbp - 0x20], ax
    *(bytes<0>*)<sym> = 0xfef8;

    // 0x1412705ed: mov dword ptr [rbp - 0x18], r10d
    *(uint32_t*)0x7fff001fee18 = 0xf60;

    // 0x14127062f: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0xd91;

    // 0x14127064e: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x3c;

    // 0x141270663: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xffc4;

    // 0x14127066e: test edx, 0xfff
    *(bytes<0>*)<sym> = 0xfe8;

    // 0x14127067a: cmp cx, r11w
    *(bytes<0>*)<sym> = 0xffe8;

    // 0x1412706ab: cmp word ptr [rbp - 0x90], r15w
    *(bytes<0>*)<sym> = 0xf800;

    // 0x1412706da: cmp dx, r14w
    *(bytes<0>*)<sym> = 0xc40;

    // 0x1412706e6: cmp dx, r15w
    *(bytes<0>*)<sym> = 0xfe31;

    // 0x14127073e: cmp esi, edi
    *(bytes<0>*)<sym> = 0x7bb;

    // 0x141270763: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x7e9;

    // 0x14127076e: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfffff7e9;

    // 0x1412707bd: cmp rsi, rax
    *(bytes<0>*)<sym> = t839;

    // 0x1412707c0: adc ecx, 0
    *(bytes<0>*)<sym> = t840;

    // 0x1412707fe: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12944;

    // 0x141270841: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127084a: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141270883: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v13132;

    // 0x14127088d: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v13151;

    // 0x1412708a3: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v13174;

    // 0x1412708b0: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0xc6;
    *(uint8_t*)0x7fff001fedc2 = 0x12;
    *(uint8_t*)0x7fff001fedc1 = 0x98;
    *(uint64_t*)0x7fff001fedc0 = v13123;

    // 0x1412708be: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412708cc: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412708d4: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13258;

    // 0x1412708e1: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x129;

    // 0x1412708f4: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412708fd: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141270905: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v13348;

    // 0x141270915: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v13375;

    // 0x141270933: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcce314508da82c21;

    // 0x141270939: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13421;

    // 0x14127094d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcce314508da82c22;

    // 0x14127099c: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v13505;

    // 0x1412709b3: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v13534;

    // 0x1412709be: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v13451;

    // 0x141270a26: cmp edi, edx
    *(bytes<0>*)<sym> = 0xffffe04d;

    // 0x141270a34: mov qword ptr [rbp - 0x160], r12
    *(uint64_t*)0x7fff001fecd0 = v13687;

    // 0x141270a61: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v13606;

    // 0x141270a68: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13766;

    // 0x141270a77: mov dword ptr [rbp - 0x12c], esi
    *(uint32_t*)0x7fff001fed04 = 0x129;

    // 0x141270a7d: cmp dx, di
    *(bytes<0>*)<sym> = 0x1;

    // 0x141270a9b: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141270aa2: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0xc6;

    // 0x141270aae: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13879;

    // 0x141270ac2: mov qword ptr [rbp - 0x198], r10
    *(uint64_t*)0x7fff001fec98 = v13910;

    // 0x141270acc: mov dword ptr [rbp - 0x130], r12d
    *(uint32_t*)0x7fff001fed00 = 0xe33ada2b;

    // 0x141270b0f: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v13995;

    // 0x141270b23: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v14015;

    // 0x141270bed: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa9a9d4e9c52a3ab8;

    // 0x141270bfe: mov qword ptr [rbp - 0x158], rbx
    *(uint64_t*)0x7fff001fecd8 = v14135;

    // 0x141270c34: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9cd712d085698af7;

    // 0x141270c3b: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141270c78: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe991a20db2a3b342;

    // 0x141270c7f: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141270d72: cmp dword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = 0x8c6;

    // 0x141270d94: cmp bx, 7
    *(bytes<0>*)<sym> = 0xed7;

    // 0x141270d9b: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0xed7;

    // 0x141270dac: test eax, 0xfff
    *(bytes<0>*)<sym> = 0xed6;

    // 0x141270de0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v14872;

    // 0x141270def: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v14901;

    // 0x141270e00: cmp sil, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141270e06: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141270e80: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v15108;

    // 0x141270e94: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14999;

    // 0x141270ec6: mov qword ptr [rbp - 0x180], rbx
    *(uint64_t*)0x7fff001fecb0 = v15095;

    // 0x141270eda: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v15217;

    // 0x141270f20: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v15297;

    // 0x141270f49: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v15351;

    // 0x141270f64: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v15397;

    // 0x141270f6f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v15412;

    // 0x141270f7f: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141270f84: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141270ff3: cmp ax, r9w
    *(bytes<0>*)<sym> = 0xf73a;

    // 0x141270ffd: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127101b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15582;

    // 0x141271044: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0xfed7;

    // 0x141271051: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x129;

    // 0x141271061: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127106d: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412710db: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0xf2c;

    // 0x1412710f6: cmp di, dx
    *(bytes<0>*)<sym> = 0xe8b;

    // 0x141271108: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xe;
    *(uint32_t*)0x7fff001fed48 = 0xecc;

    // 0x141271121: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16067;

    // 0x141271171: mov dword ptr [rbp - 0x124], r13d
    *(uint32_t*)0x7fff001fed0c = 0xbe;

    // 0x14127118a: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v16216;

    // 0x141271190: cmp di, ax
    *(bytes<0>*)<sym> = 0x822;

    // 0x141271196: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v16249;

    // 0x1412711a4: cmp word ptr [rbp - 0xb8], si
    *(bytes<0>*)<sym> = 0xba;

    // 0x1412711c0: cmp di, word ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0xf180;

    // 0x141271205: cmp r10w, cx
    *(bytes<0>*)<sym> = 0xc80;

    // 0x141271213: cmp r10w, si
    *(bytes<0>*)<sym> = 0xfecc;

    // 0x141271220: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16470;

    // 0x14127125c: cmp word ptr [rbp - 0x48], ax
    *(bytes<0>*)<sym> = 0x174;

    // 0x1412712a9: mov dword ptr [rbp - 0xc0], ebx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x7;
    *(uint32_t*)0x7fff001fed70 = 0x700;

    // 0x1412712dd: mov dword ptr [rbp - 0xb0], r15d
    *(uint32_t*)0x7fff001fed80 = 0x3ff;

    // 0x1412712f5: cmp ax, r13w
    *(bytes<0>*)<sym> = 0xf3be;

    // 0x141271302: test edx, 0xfff
    *(bytes<0>*)<sym> = 0xc42;

    // 0x141271312: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141271319: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x1;

    // 0x14127134f: cmp r14w, word ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141271382: cmp dx, r15w
    *(bytes<0>*)<sym> = 0xf800;

    // 0x14127138a: cmp dx, r11w
    *(bytes<0>*)<sym> = 0xf700;

    // 0x1412713e2: cmp esi, edi
    *(bytes<0>*)<sym> = 0x2b8;

    // 0x141271408: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xfffff6d8;

    // 0x14127140e: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x6d8;

    // 0x141271472: cmp rsi, rax
    *(bytes<0>*)<sym> = v17308;

    // 0x1412714af: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412714b5: cmp r8, rax
    *(bytes<0>*)<sym> = v17394;

    // 0x141271551: cmp word ptr [rbp - 0x68], bx
    *(bytes<0>*)<sym> = 0x41c;

    // 0x141271579: cmp word ptr [rbp - 0x12c], r9w
    *(bytes<0>*)<sym> = 0xf26d;

    // 0x141271584: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0xd93;

    // 0x1412715aa: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v17773;

    // 0x1412715b9: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xffffffffe33ada2b;

    // 0x1412715f6: cmp cl, 0x1f
    *(bytes<0>*)<sym> = 0xf3;

    // 0x1412715ff: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x14127163a: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x39;
    *(uint64_t*)0x7fff001fede8 = v17972;

    // 0x141271660: cmp bl, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x141271668: cmp bl, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x141271692: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v17943;

    // 0x1412716bf: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x2b;

    // 0x1412716cd: cmp bx, ax
    *(bytes<0>*)<sym> = 0x46;

    // 0x1412716e1: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412716eb: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141271744: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v18413;

    // 0x14127174f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18434;

    // 0x14127176a: cmp edx, 1
    *(bytes<0>*)<sym> = 0x1834c;

    // 0x14127178b: cmp cx, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x14127179d: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412717fa: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x3901834d;

    // 0x14127180b: cmp rcx, r8
    *(bytes<0>*)<sym> = t841;

    // 0x14127180e: adc eax, 0
    *(bytes<0>*)<sym> = t842;

    // 0x141271811: cmp r10d, 1
    *(bytes<0>*)<sym> = 0x3901834c;

    // 0x141271815: adc eax, -1
    *(bytes<0>*)<sym> = t843;

    // 0x14127181a: shr edx, 0x17
    *(bytes<0>*)<sym> = t844;

    // 0x14127181d: and edx, 1
    *(bytes<0>*)<sym> = t845;

    // 0x141271824: mov ebx, edi
    *(bytes<0>*)<sym> = t846;

    // 0x14127191e: mov ecx, edi
    *(bytes<0>*)<sym> = t846;

    // 0x141271931: movzx eax, cl
    *(bytes<0>*)<sym> = t847;
    *(bytes<0>*)<sym> = t848;

    // 0x141271942: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t849;
    *(uint8_t*)0x7fff001fed46 = t850;
    *(uint8_t*)0x7fff001fed45 = t851;
    *(uint8_t*)0x7fff001fed44 = t852;
    *(uint8_t*)0x7fff001fed43 = t853;
    *(uint8_t*)0x7fff001fed42 = t854;
    *(uint8_t*)0x7fff001fed41 = t855;
    *(uint64_t*)0x7fff001fed40 = v19128;

    // 0x141271967: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t856;
    *(uint8_t*)0x7fff001fede6 = t857;
    *(uint8_t*)0x7fff001fede5 = t858;
    *(uint8_t*)0x7fff001fede4 = t859;
    *(uint8_t*)0x7fff001fede3 = t860;
    *(uint8_t*)0x7fff001fede2 = t861;
    *(uint8_t*)0x7fff001fede1 = t862;
    *(uint64_t*)0x7fff001fede0 = v19178;

    // 0x1412719a1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t863;
    *(uint8_t*)0x7fff001fed66 = t864;
    *(uint8_t*)0x7fff001fed65 = t865;
    *(uint8_t*)0x7fff001fed64 = t866;
    *(uint8_t*)0x7fff001fed63 = t867;
    *(uint8_t*)0x7fff001fed62 = t868;
    *(uint8_t*)0x7fff001fed61 = t869;
    *(uint64_t*)0x7fff001fed60 = v19243;

    // 0x1412719b6: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t870;
    *(uint8_t*)0x7fff001fedd6 = t871;
    *(uint8_t*)0x7fff001fedd5 = t872;
    *(uint8_t*)0x7fff001fedd4 = t873;
    *(uint8_t*)0x7fff001fedd3 = t874;
    *(uint8_t*)0x7fff001fedd2 = t875;
    *(uint8_t*)0x7fff001fedd1 = t876;
    *(uint64_t*)0x7fff001fedd0 = v19273;

    // 0x1412719e0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v19311;

    // 0x141271af3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19633;

    // 0x141271b2d: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v19704;

    // 0x141271c4a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20042;

    // 0x141271cbf: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x3b;
    *(uint8_t*)0x7fff001fedf6 = 0x87;
    *(uint8_t*)0x7fff001fedf5 = 0x5;
    *(uint8_t*)0x7fff001fedf4 = 0x37;
    *(uint8_t*)0x7fff001fedf3 = 0x13;
    *(uint8_t*)0x7fff001fedf2 = 0x3f;
    *(uint8_t*)0x7fff001fedf1 = 0x7a;
    *(uint64_t*)0x7fff001fedf0 = v20159;

    // 0x141271cd9: movzx eax, dl
    *(bytes<0>*)<sym> = t877;
    *(bytes<0>*)<sym> = t878;

    // 0x141271d09: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v20223;

    // 0x141271d1d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v20307;

    // 0x141271d24: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t879;
    *(uint8_t*)0x7fff001fed3e = t880;
    *(uint8_t*)0x7fff001fed3d = t881;
    *(uint8_t*)0x7fff001fed3c = t882;
    *(uint8_t*)0x7fff001fed3b = t883;
    *(uint8_t*)0x7fff001fed3a = t884;
    *(uint8_t*)0x7fff001fed39 = t885;
    *(uint64_t*)0x7fff001fed38 = v20326;

    // 0x141271d65: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v20382;

    // 0x141271d87: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v20432;

    // 0x141271d95: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v20454;

    // 0x141271df9: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xc6;
    *(uint8_t*)0x7fff001fed52 = 0x12;
    *(uint8_t*)0x7fff001fed51 = 0x98;
    *(uint64_t*)0x7fff001fed50 = v20563;

    // 0x141271e05: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141271e0b: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141271e5a: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffc6ff;

    // 0x141271e61: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x2;

    // 0x141271ec9: movzx eax, al
    *(bytes<0>*)<sym> = t886;
    *(bytes<0>*)<sym> = t887;

    // 0x141271fc7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v21134;

    // 0x141272035: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xffffe010;

    // 0x141272049: mov dword ptr [r11 + rax], ebx
    *(uint32_t*)0x7fff001fed88 = 0x3901834d;

    // 0x14127205b: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141272063: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v21339;

    // 0x141272086: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127208f: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127209d: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412720a5: cmp dword ptr [rbp - 0x118], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141272115: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x31;

    // 0x141272140: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t888;
    *(uint8_t*)0x7fff001fee16 = t889;
    *(uint8_t*)0x7fff001fee15 = t890;
    *(uint8_t*)0x7fff001fee14 = t891;
    *(uint8_t*)0x7fff001fee13 = t892;
    *(uint8_t*)0x7fff001fee12 = t893;
    *(uint8_t*)0x7fff001fee11 = t894;
    *(uint64_t*)0x7fff001fee10 = v21607;

    // 0x14127214b: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t888;
    *(uint8_t*)0x7fff001fee46 = t889;
    *(uint8_t*)0x7fff001fee45 = t890;
    *(uint8_t*)0x7fff001fee44 = t891;
    *(uint8_t*)0x7fff001fee43 = t892;
    *(uint8_t*)0x7fff001fee42 = t893;
    *(uint8_t*)0x7fff001fee41 = t894;
    *(uint64_t*)0x7fff001fee40 = v21607;

    // 0x141272155: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v21633;

    // 0x141272159: mov qword ptr [rcx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v20841;

    // 0x14127215d: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t895;
    *(uint8_t*)0x7fff001fef2e = t896;
    *(uint8_t*)0x7fff001fef2d = t897;
    *(uint8_t*)0x7fff001fef2c = t898;
    *(uint8_t*)0x7fff001fef2b = t899;
    *(uint8_t*)0x7fff001fef2a = t900;
    *(uint8_t*)0x7fff001fef29 = t901;
    *(uint64_t*)0x7fff001fef28 = v21032;

    // 0x141272164: mov qword ptr [rcx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0xff;
    *(uint8_t*)0x7fff001fef36 = 0x51;
    *(uint8_t*)0x7fff001fef35 = 0xaf;
    *(uint8_t*)0x7fff001fef34 = 0xd7;
    *(uint8_t*)0x7fff001fef33 = 0xed;
    *(uint8_t*)0x7fff001fef32 = 0x55;
    *(uint8_t*)0x7fff001fef31 = 0x8c;
    *(uint64_t*)0x7fff001fef30 = v21124;

    // 0x14127216b: mov qword ptr [rcx + 0x108], r12
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v21164;

    // 0x14127217b: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412721cc: mov qword ptr [r14 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v21811;

    // 0x1412721f3: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t902;
    *(uint8_t*)0x7fff001fef9e = t903;
    *(uint8_t*)0x7fff001fef9d = t904;
    *(uint8_t*)0x7fff001fef9c = t905;
    *(uint8_t*)0x7fff001fef9b = t906;
    *(uint8_t*)0x7fff001fef9a = t907;
    *(uint8_t*)0x7fff001fef99 = t908;
    *(uint64_t*)0x7fff001fef98 = v21844;

    // 0x14127220f: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t909;
    *(uint8_t*)0x7fff001fefb6 = t910;
    *(uint8_t*)0x7fff001fefb5 = t911;
    *(uint8_t*)0x7fff001fefb4 = t912;
    *(uint8_t*)0x7fff001fefb3 = t913;
    *(uint8_t*)0x7fff001fefb2 = t914;
    *(uint8_t*)0x7fff001fefb1 = t915;
    *(uint64_t*)0x7fff001fefb0 = v21877;

    // 0x1412722bd: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t916;
    *(uint8_t*)0x7fff001fefde = t917;
    *(uint8_t*)0x7fff001fefdd = t918;
    *(uint8_t*)0x7fff001fefdc = t919;
    *(uint8_t*)0x7fff001fefdb = t920;
    *(uint8_t*)0x7fff001fefda = t921;
    *(uint8_t*)0x7fff001fefd9 = t922;
    *(uint64_t*)0x7fff001fefd8 = v22064;

    // 0x1417d750e: push rbp
    *(uint8_t*)0x7fff001fee37 = t923;
    *(uint8_t*)0x7fff001fee36 = t924;
    *(uint8_t*)0x7fff001fee35 = t925;
    *(uint8_t*)0x7fff001fee34 = t926;
    *(uint8_t*)0x7fff001fee33 = t927;
    *(uint8_t*)0x7fff001fee32 = t928;
    *(uint8_t*)0x7fff001fee31 = t929;
    *(uint64_t*)0x7fff001fee30 = v22227;

    // 0x1417d7535: cmp r13, rax
    *(bytes<0>*)<sym> = t930;

    // 0x1417d753b: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v22275;

    // 0x1417d754e: cmp r13, rax
    *(bytes<0>*)<sym> = t931;

    // 0x1417d7557: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22305;

    // 0x1417d7575: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v22254;

    // 0x1417d759d: cmp r13, rcx
    *(bytes<0>*)<sym> = t932;

    // 0x1417d75b0: cmp r13, rcx
    *(bytes<0>*)<sym> = t933;

    // 0x1417d75b7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22407;

    // 0x1417d75cf: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t934;
    *(uint8_t*)0x7fff001fedce = t935;
    *(uint8_t*)0x7fff001fedcd = t936;
    *(uint8_t*)0x7fff001fedcc = t937;
    *(uint8_t*)0x7fff001fedcb = t938;
    *(uint8_t*)0x7fff001fedca = t939;
    *(uint8_t*)0x7fff001fedc9 = t940;
    *(uint64_t*)0x7fff001fedc8 = v22256;

    // 0x1417d75d6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3;
    *(uint64_t*)0x7fff001fee18 = v22442;

    // 0x1417d75ea: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t941;
    *(uint8_t*)0x7fff001fee26 = t942;
    *(uint8_t*)0x7fff001fee25 = t943;
    *(uint8_t*)0x7fff001fee24 = t944;
    *(uint8_t*)0x7fff001fee23 = t945;
    *(uint8_t*)0x7fff001fee22 = t946;
    *(uint8_t*)0x7fff001fee21 = t947;
    *(uint64_t*)0x7fff001fee20 = v22471;

    // 0x1417d75f9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xff;
    *(uint64_t*)0x7fff001fee10 = v22492;

    // 0x1417d7602: mov edi, r10d
    *(bytes<0>*)<sym> = t948;

    // 0x1417d7605: and edi, ecx
    *(bytes<0>*)<sym> = t949;

    // 0x1417d7607: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = t950;
    *(uint8_t*)0x7fff001fedb2 = t951;
    *(uint8_t*)0x7fff001fedb1 = t952;
    *(uint32_t*)0x7fff001fedb0 = v22516;

    // 0x1417d760a: mov r8d, r10d
    *(bytes<0>*)<sym> = t948;

    // 0x1417d760d: neg r8d
    *(bytes<0>*)<sym> = t953;

    // 0x1417d7610: and r8d, ecx
    *(bytes<0>*)<sym> = t954;

    // 0x1417d761b: mov r15d, edx
    *(bytes<0>*)<sym> = t955;

    // 0x1417d761e: sub r15d, r10d
    *(bytes<0>*)<sym> = t956;

    // 0x1417d7621: and r15d, ecx
    *(bytes<0>*)<sym> = t957;

    // 0x1417d7627: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t958;
    *(uint8_t*)0x7fff001fecf6 = t959;
    *(uint8_t*)0x7fff001fecf5 = t960;
    *(uint8_t*)0x7fff001fecf4 = t961;
    *(uint8_t*)0x7fff001fecf3 = t962;
    *(uint8_t*)0x7fff001fecf2 = t963;
    *(uint8_t*)0x7fff001fecf1 = t964;
    *(uint64_t*)0x7fff001fecf0 = v22551;

    // 0x1417d7635: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t965;
    *(uint8_t*)0x7fff001fece6 = t966;
    *(uint8_t*)0x7fff001fece5 = t967;
    *(uint8_t*)0x7fff001fece4 = t968;
    *(uint8_t*)0x7fff001fece3 = t969;
    *(uint8_t*)0x7fff001fece2 = t970;
    *(uint8_t*)0x7fff001fece1 = t971;
    *(uint64_t*)0x7fff001fece0 = v22490;

    // 0x1417d7640: mov ebx, r9d
    *(bytes<0>*)<sym> = t972;

    // 0x1417d7643: and ebx, ecx
    *(bytes<0>*)<sym> = t973;

    // 0x1417d7645: mov dword ptr [rbp - 0x84], ebx
    *(uint8_t*)0x7fff001fedaf = t974;
    *(uint8_t*)0x7fff001fedae = t975;
    *(uint8_t*)0x7fff001fedad = t976;
    *(uint8_t*)0x7fff001fedac = t977;
    *(uint32_t*)0x7fff001fedac = v22616;

    // 0x1417d7653: test r8d, r8d
    *(bytes<0>*)<sym> = v22543;

    // 0x1417d765b: cmp r8d, r15d
    *(bytes<0>*)<sym> = t978;

    // 0x1417d7661: add edi, ebx
    *(bytes<0>*)<sym> = t979;

    // 0x1417d7666: sub r8d, r9d
    *(bytes<0>*)<sym> = t980;

    // 0x1417d766c: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t981;
    *(uint8_t*)0x7fff001fecde = t982;
    *(uint8_t*)0x7fff001fecdd = t983;
    *(uint8_t*)0x7fff001fecdc = t984;
    *(uint8_t*)0x7fff001fecdb = t985;
    *(uint8_t*)0x7fff001fecda = t986;
    *(uint8_t*)0x7fff001fecd9 = t987;
    *(uint64_t*)0x7fff001fecd8 = v22606;

    // 0x1417d7673: sub r8d, ecx
    *(bytes<0>*)<sym> = t988;

    // 0x1417d7680: and r9d, r11d
    *(bytes<0>*)<sym> = t989;

    // 0x1417d7691: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t990;
    *(uint8_t*)0x7fff001fecee = t991;
    *(uint8_t*)0x7fff001feced = t992;
    *(uint8_t*)0x7fff001fecec = t993;
    *(uint8_t*)0x7fff001feceb = t994;
    *(uint8_t*)0x7fff001fecea = t995;
    *(uint8_t*)0x7fff001fece9 = t996;
    *(uint64_t*)0x7fff001fece8 = v22741;

    // 0x1417d7698: lea r10d, [rsi + rcx]
    *(bytes<0>*)<sym> = t997;

    // 0x1417d769c: neg r10d
    *(bytes<0>*)<sym> = t998;

    // 0x1417d769f: and r10d, r11d
    *(bytes<0>*)<sym> = t999;

    // 0x1417d76a5: cmp r10d, r9d
    *(bytes<0>*)<sym> = t1000;

    // 0x1417d76af: test edi, 0xffffff
    *(bytes<0>*)<sym> = t1001;

    // 0x1417d76b9: and r9d, ebx
    *(bytes<0>*)<sym> = t1002;

    // 0x1417d76bc: or r9d, r11d
    *(bytes<0>*)<sym> = t1003;

    // 0x1417d76c3: test r10d, r10d
    *(bytes<0>*)<sym> = v22773;

    // 0x1417d76cd: and ebx, ecx
    *(bytes<0>*)<sym> = t1004;

    // 0x1417d76cf: or ebx, edi
    *(bytes<0>*)<sym> = t1005;

    // 0x1417d76d1: add r9d, r8d
    *(bytes<0>*)<sym> = t1006;

    // 0x1417d76d4: add ebx, edx
    *(bytes<0>*)<sym> = t1007;

    // 0x1417d76d6: sub r9d, ebx
    *(bytes<0>*)<sym> = t1008;

    // 0x1417d775d: cmp r10, rcx
    *(bytes<0>*)<sym> = t1009;

    // 0x1417d7764: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v23058;

    // 0x1417d777c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t1010;
    *(uint8_t*)0x7fff001fed96 = t1011;
    *(uint8_t*)0x7fff001fed95 = t1012;
    *(uint8_t*)0x7fff001fed94 = t1013;
    *(uint8_t*)0x7fff001fed93 = t1014;
    *(uint8_t*)0x7fff001fed92 = t1015;
    *(uint8_t*)0x7fff001fed91 = t1016;
    *(uint64_t*)0x7fff001fed90 = v22927;

    // 0x1417d77b3: cmp r10, rcx
    *(bytes<0>*)<sym> = t1017;

    // 0x1417d77ba: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v23166;

    // 0x1417d77c4: and r11d, ebx
    *(bytes<0>*)<sym> = t1018;

    // 0x1417d77c7: mov dword ptr [rbp - 0x7c], r11d
    *(uint8_t*)0x7fff001fedb7 = t1019;
    *(uint8_t*)0x7fff001fedb6 = t1020;
    *(uint8_t*)0x7fff001fedb5 = t1021;
    *(uint8_t*)0x7fff001fedb4 = t1022;
    *(uint32_t*)0x7fff001fedb4 = v23181;

    // 0x1417d7808: cmp r10, rcx
    *(bytes<0>*)<sym> = t1023;

    // 0x1417d780f: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v23278;

    // 0x1417d7819: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v23291;

    // 0x1417d7841: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v22217;

    // 0x1417d784c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t1024;
    *(uint8_t*)0x7fff001fed86 = t1025;
    *(uint8_t*)0x7fff001fed85 = t1026;
    *(uint8_t*)0x7fff001fed84 = t1027;
    *(uint8_t*)0x7fff001fed83 = t1028;
    *(uint8_t*)0x7fff001fed82 = t1029;
    *(uint8_t*)0x7fff001fed81 = t1030;
    *(uint64_t*)0x7fff001fed80 = v23344;

    // 0x1417d7858: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v23357;

    // 0x1417d7864: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v23370;

    // 0x1417d7873: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t1031;
    *(uint8_t*)0x7fff001fed26 = t1032;
    *(uint8_t*)0x7fff001fed25 = t1033;
    *(uint8_t*)0x7fff001fed24 = t1034;
    *(uint8_t*)0x7fff001fed23 = t1035;
    *(uint8_t*)0x7fff001fed22 = t1036;
    *(uint8_t*)0x7fff001fed21 = t1037;
    *(uint64_t*)0x7fff001fed20 = v23383;

    // 0x1417d7882: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v23396;

    // 0x1417d7891: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0x51;
    *(uint8_t*)0x7fff001fee05 = 0xaf;
    *(uint8_t*)0x7fff001fee04 = 0xd7;
    *(uint8_t*)0x7fff001fee03 = 0xed;
    *(uint8_t*)0x7fff001fee02 = 0x55;
    *(uint8_t*)0x7fff001fee01 = 0x8c;
    *(uint64_t*)0x7fff001fee00 = v23409;

    // 0x1417d789d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1038;
    *(uint8_t*)0x7fff001fed16 = t1039;
    *(uint8_t*)0x7fff001fed15 = t1040;
    *(uint8_t*)0x7fff001fed14 = t1041;
    *(uint8_t*)0x7fff001fed13 = t1042;
    *(uint8_t*)0x7fff001fed12 = t1043;
    *(uint8_t*)0x7fff001fed11 = t1044;
    *(uint64_t*)0x7fff001fed10 = v23422;

    // 0x1417d78ac: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v23435;

    // 0x1417d78bb: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v23448;

    // 0x1417d78ca: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t1045;
    *(uint8_t*)0x7fff001fec9e = t1046;
    *(uint8_t*)0x7fff001fec9d = t1047;
    *(uint8_t*)0x7fff001fec9c = t1048;
    *(uint8_t*)0x7fff001fec9b = t1049;
    *(uint8_t*)0x7fff001fec9a = t1050;
    *(uint8_t*)0x7fff001fec99 = t1051;
    *(uint64_t*)0x7fff001fec98 = v23461;

    // 0x1417d793a: and r8d, edx
    *(bytes<0>*)<sym> = t1052;

    // 0x1417d793d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t1053;
    *(uint8_t*)0x7fff001fedfe = t1054;
    *(uint8_t*)0x7fff001fedfd = t1055;
    *(uint8_t*)0x7fff001fedfc = t1056;
    *(uint8_t*)0x7fff001fedfb = t1057;
    *(uint8_t*)0x7fff001fedfa = t1058;
    *(uint8_t*)0x7fff001fedf9 = t1059;
    *(uint64_t*)0x7fff001fedf8 = v23585;

    // 0x1417d7955: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1060;
    *(uint8_t*)0x7fff001fee26 = t1061;
    *(uint8_t*)0x7fff001fee25 = t1062;
    *(uint8_t*)0x7fff001fee24 = t1063;
    *(uint8_t*)0x7fff001fee23 = t1064;
    *(uint8_t*)0x7fff001fee22 = t1065;
    *(uint8_t*)0x7fff001fee21 = t1066;
    *(uint64_t*)0x7fff001fee20 = v23619;

    // 0x1417d7968: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdb831fd93b9a91df;

    // 0x1417d796e: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v23658;

    // 0x1417d7978: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1417d7985: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23482;

    // 0x1417d79bc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7ec618539e2cab32;

    // 0x1417d79c2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v23770;

    // 0x1417d79cc: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1417d7a10: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x38f2cc0bd51f9e0b;

    // 0x1417d7a16: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23883;

    // 0x1417d7a20: mov dword ptr [rbp - 0x74], ebx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;
```
