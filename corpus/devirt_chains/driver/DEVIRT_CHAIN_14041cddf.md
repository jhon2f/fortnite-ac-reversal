# Devirtualized pseudocode — chain driver_14041cddf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041cddf` |
| seed | `0x90716d35cdc58507` |
| insns_emulated | `2992` |
| expected_insns | `2931` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140397521` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2644 |
| raw mem_writes | 2887 |
| stmts after lifting | 5530 |
| constant-only writes before fold | 3136 |
| constant-only writes after fold  | 3136 |
| byte-stores coalesced | 290 |
| stmts killed by DCE | 2241 |
| CSE duplicate RHS avoided | 37 |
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
   rsp = 0x7fff001ff130
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3223)
    t2 = (v3526 ^ v3524)
    t3 = (v3528 * v3524)
    t4 = (v3539 >> 0x3c)
    t5 = (v3548 >> 0x20)
    t6 = (v3550 >> (zext<64>(extract<7:0>(v3541)) & 0x3f))
    t7 = (v3557 ^ v3535)
    t8 = (v3574 * v3524)
    t9 = (v3587 ^ v3585)
   t10 = (v3589 * v3585)
   t11 = (v3600 >> 0x3c)
   t12 = (v3609 >> 0x20)
   t13 = (v3611 >> (zext<64>(extract<7:0>(v3602)) & 0x3f))
   t14 = (v3618 ^ v3596)
   t15 = (v3625 * v3585)
   t16 = (v3581 ^ v3632)
   t17 = (v3647 ^ v3645)
   t18 = (v3660 * v3645)
   t19 = (v3671 >> 0x3c)
   t20 = (v3680 >> 0x20)
   t21 = (v3682 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t22 = (v3696 ^ v3636)
   t23 = (v3689 ^ v3667)
   t24 = (v3705 * v3645)
   t25 = (v3712 ^ v3643)
   t26 = (v3734 ^ v3716)
   t27 = (v3743 | v3698)
   t28 = concat(0x0, ((v3811 == 1) ? 0x1 : 0x0))
   t29 = (v3224 ^ v3826)
   t30 = (v3828 * v3826)
   t31 = (v3839 >> 0x3c)
   t32 = (v3848 >> 0x20)
   t33 = (v3850 >> (zext<64>(extract<7:0>(v3841)) & 0x3f))
   t34 = (v3857 ^ v3835)
   t35 = (v3870 * v3826)
   t36 = (v3877 ^ v3643)
   t37 = (v3888 ^ v3881)
   t38 = concat(0x0, ((v3895 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3912)
   t40 = zext<?>(v3976)
   t41 = (v3966 * v3977)
   t42 = (v4001 + v3984)
   t43 = (v3566 * v3920)
   t44 = (v4009 - v4017)
   t45 = (v4029 + v4021)
   t46 = (v4017 + v3944)
   t47 = (v4051 - v4039)
   t48 = (v4115 * v3977)
   t49 = (v4142 + v4123)
   t50 = (v4364 * v4390)
   t51 = (v4382 + v4392)
   t52 = (v4490 * v4390)
   t53 = (v4498 + v4480)
   t54 = zext<?>(v4587)
   t55 = zext<?>(v4636)
   t56 = zext<?>(v4644)
   t57 = zext<?>(v4652)
   t58 = zext<?>(v4716)
   t59 = concat(extract<63:16>(v4717), extract<15:0>(v4716))
   t60 = zext<?>(v4763)
   t61 = zext<?>(v4772)
   t62 = zext<?>(v4788)
   t63 = (v5275 * v3265)
   t64 = (v5802 * v3913)
   t65 = (v5868 + v5864)
   t66 = (v5829 * v3977)
   t67 = (v5878 - v5864)
   t68 = -(v5864)
   t69 = (v6562 ^ v6560)
   t70 = (v6564 * v6560)
   t71 = (v6575 >> 0x3c)
   t72 = (v6584 >> 0x20)
   t73 = (v6586 >> (zext<64>(extract<7:0>(v6577)) & 0x3f))
   t74 = (v6593 ^ v6571)
   t75 = (v6600 * v6560)
   t76 = (v6607 ^ v3643)
   t77 = (v6630 + v6622)
   t78 = (v6632 * v3913)
   t79 = -(v6935)
   t80 = (v7034 + v7026)
   t81 = (v7056 + v7048)
   t82 = (v7117 - v6686)
   t83 = (v7224 + v7176)
   t84 = (v7569 - v6686)
   t85 = (v7616 + v7608)
   t86 = (v6686 + v3158)
   t87 = (v7683 + v7695)
   t88 = (v7813 - v7851)
   t89 = (v7853 + v7844)
   t90 = (v7861 * v3913)
   t91 = (v7869 + v7851)
   t92 = -(v7873)
   t93 = zext<?>(v7901)
   t94 = zext<?>(v7904)
   t95 = zext<?>(v7912)
   t96 = zext<?>(v7921)
   t97 = zext<?>(v7926)
   t98 = zext<?>(v7934)
   t99 = zext<?>(v7943)
  t100 = zext<?>(v7946)
  t101 = zext<?>(v7955)
  t102 = (v7963 >> 0x1c)
  t103 = (v7972 >> 0x1b)
  t104 = zext<?>(v7983)
  t105 = concat(0x0, ((v8000 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v8025)
  t108 = zext<?>(v8036)
  t109 = zext<?>(v8041)
  t110 = zext<?>(v8049)
  t111 = zext<?>(v8058)
  t112 = zext<?>(v8069)
  t113 = (v8059 << 0x1c)
  t114 = (v8077 | v7956)
  t115 = (v8093 >> 0x38)
  t116 = (v8091 >> 0x37)
  t117 = concat(extract<63:8>(v8102), (extract<7:0>(v8102) & 0xe7))
  t118 = concat(extract<63:8>(v8026), ((v8121 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, (((v8000 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v8026), ((v8134 == 1) ? 0x1 : 0x0))
  t121 = concat(extract<63:8>(v8026), (((v8134 == 1) ? 0x1 : 0x0) | (((v8000 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0))))
  t122 = concat(extract<63:8>(v8070), (((~(v8151) & ~(v8155)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v8159)
  t124 = concat(extract<63:8>(v8160), ((v8165 == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, ((((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0) & ((v8165 == 1) ? 0x1 : 0x0)))
  t126 = concat(0x0, (((((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0) & ((v8165 == 1) ? 0x1 : 0x0)) | (((~(v8151) & ~(v8155)) == 1) ? 0x1 : 0x0)))
  t127 = concat(0x0, ((((((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0) & ((v8165 == 1) ? 0x1 : 0x0)) | (((~(v8151) & ~(v8155)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8102) & 0xe7)))
  t128 = zext<?>(v8209)
  t129 = concat(extract<63:8>(v8026), ((((v8134 == 1) ? 0x1 : 0x0) | (((v8000 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8095)))
  t130 = concat(extract<63:8>(v8026), (((((v8134 == 1) ? 0x1 : 0x0) | (((v8000 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8095)) - ((((((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0) & ((v8165 == 1) ? 0x1 : 0x0)) | (((~(v8151) & ~(v8155)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8102) & 0xe7))))
  t131 = zext<?>(v8233)
  t132 = zext<?>(v8260)
  t133 = zext<?>(v8268)
  t134 = zext<?>(v8297)
  t135 = (v8305 & v8084)
  t136 = zext<?>(v8314)
  t137 = concat(extract<63:8>(v8026), ((((((v8134 == 1) ? 0x1 : 0x0) | (((v8000 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8095)) - ((((((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0) & ((v8165 == 1) ? 0x1 : 0x0)) | (((~(v8151) & ~(v8155)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8102) & 0xe7))) + 0x73))
  t138 = zext<?>(v8331)
  t139 = (v8332 << 0x38)
  t140 = zext<?>(v8341)
  t141 = (v8307 | v8334)
  t142 = (v8353 * v8342)
  t143 = (v8359 * v3171)
  t144 = (v8361 - v8365)
  t145 = (v8381 - v7889)
  t146 = (v8355 - v7889)
  t147 = (v8424 - v7889)
  t148 = (v8553 - v8555)
  t149 = (v8590 + v8555)
  t150 = concat(extract<63:8>(v8664), (extract<7:0>(v3976) ^ 0x1))
  t151 = zext<?>(v8674)
  t152 = zext<?>(v8686)
  t153 = (v8707 | v8687)
  t154 = (v8728 - v8346)
  t155 = (v8730 * v8721)
  t156 = (v8738 + v8346)
  t157 = zext<?>(v8980)
  t158 = zext<?>(v8988)
  t159 = (v9005 * v9007)
  t160 = (v8996 * v9007)
  t161 = (v9019 * v9013)
  t162 = (v9021 + v9009)
  t163 = (v9017 * v9007)
  t164 = (v9013 * v9126)
  t165 = (v9095 + v9033)
  t166 = (v9132 + v9140)
  t167 = (v9155 * v9007)
  t168 = (v9147 + v9128)
  t169 = (v9157 + v9128)
  t170 = (v9367 * v9363)
  t171 = (v8955 * v9365)
  t172 = (v9377 * v9373)
  t173 = (v9383 * v9385)
  t174 = (v9387 + v9369)
  t175 = (v9278 & v9365)
  t176 = (v9399 - v9365)
  t177 = (v9406 + v9414)
  t178 = (v9416 * v9363)
  t179 = (v9428 * v9385)
  t180 = (v9424 + v9379)
  t181 = (v9430 + v9379)
  t182 = concat(extract<63:8>(v9544), (v8673 & v6998))
  t183 = concat(extract<63:8>(v9544), ((v8673 & v6998) | v2832))
  t184 = concat(0x0, (0x87 & ((v8673 & v6998) | v2832)))
  t185 = zext<?>(v9570)
  t186 = (v9542 * v9580)
  t187 = (v9580 * v9526)
  t188 = extract<127:64>((zext<?>(v9580) * 0x1e5e97d9c7161ad6))
  t189 = (v9592 | v9587)
  t190 = (v9591 + v9500)
  t191 = ((v9596 + v9512) + zext<?>(v9605))
  t192 = (v9636 + v9603)
  t193 = ((v9646 + v9611) + zext<?>(v9640))
  t194 = (v9675 | v3806)
  t195 = concat(0x0, ((v9682 == 0) ? 0x1 : 0x0))
  t196 = (v9834 * v9660)
  t197 = -(v9849)
  t198 = (v9841 - v9871)
  t199 = (v9911 - v9895)
  t200 = (v10123 * v3913)
  t201 = -(v10131)
  t202 = (v10155 + v10147)
  t203 = (v10177 + v10169)
  t204 = (v10179 + 0x96f49)
  t205 = (v10207 + v10199)
  t206 = (v10229 + v10221)
  t207 = (v10243 + v10131)
  t208 = (v10299 + v10291)
  t209 = (v10301 + v9686)
  t210 = (v10745 + v10924)
  t211 = (v11033 * v10732)
  t212 = (v11743 ^ v11739)
  t213 = (v11745 * v11739)
  t214 = (v11756 >> 0x3c)
  t215 = (v11765 >> 0x20)
  t216 = (v11767 >> (zext<64>(extract<7:0>(v11758)) & 0x3f))
  t217 = (v11794 ^ v11792)
  t218 = (v11796 * v11792)
  t219 = (v11807 >> 0x3c)
  t220 = (v11816 >> 0x20)
  t221 = (v11818 >> (zext<64>(extract<7:0>(v11809)) & 0x3f))
  t222 = (v11774 ^ v11752)
  t223 = (v11832 * v11739)
  t224 = (v11825 ^ v11803)
  t225 = (v11843 * v11792)
  t226 = (v11850 ^ v11839)
  t227 = (v11861 ^ v11854)
  t228 = (v11872 ^ v11870)
  t229 = (v11874 * v11870)
  t230 = (v11885 >> 0x3c)
  t231 = (v11894 >> 0x20)
  t232 = (v11896 >> (zext<64>(extract<7:0>(v11887)) & 0x3f))
  t233 = (v11903 ^ v11881)
  t234 = (v11910 * v11870)
  t235 = (v11917 ^ v11839)
  t236 = (v11928 ^ v11921)
  t237 = (v11930 | v11863)
  t238 = concat(0x0, ((v11949 == 1) ? 0x1 : 0x0))
  t239 = (v11741 ^ v11953)
  t240 = (v11955 * v11953)
  t241 = (v11966 >> 0x3c)
  t242 = (v11975 >> 0x20)
  t243 = (v11977 >> (zext<64>(extract<7:0>(v11968)) & 0x3f))
  t244 = (v11984 ^ v11962)
  t245 = (v11991 * v11953)
  t246 = (v11998 ^ v11839)
  t247 = concat(0x0, ((v12024 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v12073)
  t249 = (v12298 + v12300)
  t250 = (v12298 ^ v12315)
  t251 = (v12317 * v12315)
  t252 = (v12328 >> 0x3c)
  t253 = (v12337 >> 0x20)
  t254 = (v12339 >> (zext<64>(extract<7:0>(v12330)) & 0x3f))
  t255 = (v12346 ^ v12324)
  t256 = (v12357 * v12315)
  t257 = (v12364 ^ v11839)
  t258 = (v12501 * v12302)
  t259 = (v12518 - v12503)
  t260 = (v12558 + v12375)
  t261 = (v12560 * v12074)
  t262 = (v12594 - v12568)
  t263 = (v12604 + v12568)
  t264 = (v12903 - v12895)
  t265 = (v12913 + v12905)
  t266 = (v12927 ^ v12923)
  t267 = (v12929 * v12923)
  t268 = (v12940 >> 0x3c)
  t269 = (v12949 >> 0x20)
  t270 = (v12951 >> (zext<64>(extract<7:0>(v12942)) & 0x3f))
  t271 = (v12958 ^ v12936)
  t272 = (v12977 * v12923)
  t273 = (v12990 ^ v12988)
  t274 = (v12992 * v12988)
  t275 = (v13003 >> 0x3c)
  t276 = (v13012 >> 0x20)
  t277 = (v13014 >> (zext<64>(extract<7:0>(v13005)) & 0x3f))
  t278 = (v13021 ^ v12999)
  t279 = (v13028 * v12988)
  t280 = (v12984 ^ v13035)
  t281 = (v12925 ^ v13046)
  t282 = (v13050 * v13046)
  t283 = (v13061 >> 0x3c)
  t284 = (v13070 >> 0x20)
  t285 = (v13072 >> (zext<64>(extract<7:0>(v13063)) & 0x3f))
  t286 = (v13086 ^ v13039)
  t287 = (v13079 ^ v13057)
  t288 = (v13108 * v13046)
  t289 = (v13115 ^ v13035)
  t290 = (v13128 ^ v13126)
  t291 = (v13132 * v13126)
  t292 = (v13143 >> 0x3c)
  t293 = (v13152 >> 0x20)
  t294 = (v13154 >> (zext<64>(extract<7:0>(v13145)) & 0x3f))
  t295 = (v13168 ^ v13119)
  t296 = (v13161 ^ v13139)
  t297 = (v13190 * v13126)
  t298 = (v13197 ^ v13035)
  t299 = (v13208 ^ v13201)
  t300 = (v13258 - v12969)
  t301 = (v13285 | v13095)
  t302 = (v13287 | v13217)
  t303 = concat(0x0, ((v13306 == 1) ? 0x1 : 0x0))
  t304 = (v13312 ^ v13310)
  t305 = (v13314 * v13310)
  t306 = (v13325 >> 0x3c)
  t307 = (v13334 >> 0x20)
  t308 = (v13336 >> (zext<64>(extract<7:0>(v13327)) & 0x3f))
  t309 = (v13343 ^ v13321)
  t310 = (v13350 * v13310)
  t311 = (v13357 ^ v13035)
  t312 = (v13379 - v12969)
  t313 = (v13439 + v13389)
  t314 = (v13556 - v13548)
  t315 = concat(extract<63:8>(v13130), 0x0)
  t316 = (v13803 - v12969)
  t317 = (v13842 + v13834)
  t318 = (v13548 + v10352)
  t319 = (v13868 + v13860)
  t320 = zext<?>(v13878)
  t321 = concat(extract<63:8>(v13879), 0x0)
  t322 = (v13942 & v13938)
  t323 = (v13940 >> 0x1a)
  t324 = (v13980 & v13938)
  t325 = (v14098 >> 0x34)
  t326 = (v14353 - v14322)
  t327 = (v14322 + v14363)
  t328 = (v14369 - v14376)
  t329 = (v14386 + v14378)
  t330 = (v14355 - v14402)
  t331 = (v14420 - v14376)
  t332 = (v14700 - v14698)
  t333 = (v14702 - v14694)
  t334 = (v14748 + v14516)
  t335 = (v14516 + v14698)
  t336 = (v14792 - v14694)
  t337 = (v14771 + v14694)
  t338 = (v14870 | v13088)
  t339 = concat(extract<63:8>(v14694), 0x1)
  t340 = (v14872 | v13170)
  t341 = concat(extract<63:8>(v14897), ((v14902 == 0) ? 0x1 : 0x0))
  t342 = concat(extract<63:8>(v14897), (((v14902 == 0) ? 0x1 : 0x0) | 0x1))
  t343 = concat(extract<63:8>(v14897), ((((v14902 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb))
  t344 = zext<?>(v14934)
  t345 = (v14915 * v14937)
  t346 = (v14944 + v10966)
  t347 = concat(extract<63:8>(v14937), 0x0)
  t348 = zext<?>(v15009)
  t349 = (v15129 * v10641)
  t350 = (v15162 * v15166)
  t351 = (v15160 - v15168)
  t352 = zext<?>(v15180)
  t353 = (v15181 + v15172)
  t354 = (v15172 + v15164)
  t355 = (v15185 - v15143)
  t356 = (v15195 - v15143)
  t357 = (v15223 - v15219)
  t358 = (v15203 - v15219)
  t359 = (v15168 + v15143)
  t360 = (v15263 + v15219)
  t361 = (v15287 + v15279)
  t362 = (v15340 | v15166)
  t363 = (v15349 - v14322)
  t364 = (v15351 * v15342)
  t365 = (v15359 + v14322)
  t366 = (v15898 + v10352)
  t367 = (v15891 - v15900)
  t368 = (v15927 + v15919)
  t369 = (v15937 - v15939)
  t370 = (v15959 * v15961)
  t371 = (v15967 + v15963)
  t372 = (v15939 + v15981)
  t373 = (v15993 - v15985)
  t374 = (v16009 - v15985)
  t375 = (v15801 - v15985)
  t376 = (v16059 - v16051)
  t377 = (v16150 - v15951)
  t378 = (v16160 + v16152)
  t379 = (v16152 + v13361)
  t380 = (v16190 + v16182)
  t381 = (v16241 + v15900)
  t382 = (v16243 + v15955)
  t383 = (v16284 + v16286)
  t384 = (v16296 + v16288)
  t385 = (v16325 * v15961)
  t386 = (v15963 - v15977)
  t387 = (v16339 + v16331)
  t388 = (v16361 + v16353)
  t389 = (v16383 + v16375)
  t390 = (v16405 + v16397)
  t391 = (v16327 + v16286)
  t392 = (v16419 + v15977)
  t393 = (v16459 + v13919)
  t394 = (v16475 + v16467)
  t395 = (v16485 + v16499)
  t396 = zext<?>(v16585)
  t397 = zext<?>(v16616)
  t398 = zext<?>(v16797)
  t399 = zext<?>(v16828)
  t400 = zext<?>(v16859)
  t401 = zext<?>(v16980)
  t402 = zext<?>(v17041)
  t403 = zext<?>(v17192)
  t404 = zext<?>(v17283)
  t405 = (v16505 + v16499)
  t406 = (v17306 & 0xfffffffffffffff0)
  t407 = (v17317 - 0x8)
  t408 = (v17336 + v17334)
  t409 = (v17357 + v17334)
  t410 = (v17338 + 0x140003dc3)
  t411 = (v17386 + v17378)
  t412 = concat(0x0, (((~(v17770) & ~(v17774)) == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v17780)
  t414 = zext<?>(v17783)
  t415 = (v17833 * v17784)
  t416 = (v18160 - v17959)
  t417 = (v18176 + v18168)
  t418 = (v18188 + v17959)
  t419 = (v18204 + v18196)
  t420 = (v18228 ^ v17709)
  t421 = (v18245 + v18237)
  t422 = (v18247 * v17784)
  t423 = -(v18255)
  t424 = (v18288 * v18186)
  t425 = (v18290 * v18281)
  t426 = (v18294 + v18186)
  t427 = (v18330 * v18281)
  t428 = (v18388 + v18137)
  t429 = (v18417 * v18281)
  t430 = (v18423 + v18419)
  t431 = (v18220 + 0x140003dc3)
  t432 = (v18425 + v18433)
  t433 = (v18450 - 0x8)
  t434 = (v18452 + 0x8)
  t435 = (0x1c0 + v18527)
  t436 = (v18528 + 0x8)
  t437 = extract<63:56>(v2048)
  t438 = extract<55:48>(v2048)
  t439 = extract<47:40>(v2048)
  t440 = extract<39:32>(v2048)
  t441 = extract<31:24>(v2048)
  t442 = extract<23:16>(v2048)
  t443 = extract<15:8>(v2048)
  t444 = extract<63:56>(v2050)
  t445 = extract<55:48>(v2050)
  t446 = extract<47:40>(v2050)
  t447 = extract<39:32>(v2050)
  t448 = extract<31:24>(v2050)
  t449 = extract<23:16>(v2050)
  t450 = extract<15:8>(v2050)
  t451 = extract<63:56>(v2054)
  t452 = extract<55:48>(v2054)
  t453 = extract<47:40>(v2054)
  t454 = extract<39:32>(v2054)
  t455 = extract<31:24>(v2054)
  t456 = extract<23:16>(v2054)
  t457 = extract<15:8>(v2054)
  t458 = extract<63:56>(v2058)
  t459 = extract<55:48>(v2058)
  t460 = extract<47:40>(v2058)
  t461 = extract<39:32>(v2058)
  t462 = extract<31:24>(v2058)
  t463 = extract<23:16>(v2058)
  t464 = extract<15:8>(v2058)
  t465 = extract<63:56>(v2056)
  t466 = extract<55:48>(v2056)
  t467 = extract<47:40>(v2056)
  t468 = extract<39:32>(v2056)
  t469 = extract<31:24>(v2056)
  t470 = extract<23:16>(v2056)
  t471 = extract<15:8>(v2056)
  t472 = extract<63:56>(v2051)
  t473 = extract<55:48>(v2051)
  t474 = extract<47:40>(v2051)
  t475 = extract<39:32>(v2051)
  t476 = extract<31:24>(v2051)
  t477 = extract<23:16>(v2051)
  t478 = extract<15:8>(v2051)
  t479 = extract<63:56>(v2053)
  t480 = extract<55:48>(v2053)
  t481 = extract<47:40>(v2053)
  t482 = extract<39:32>(v2053)
  t483 = extract<31:24>(v2053)
  t484 = extract<23:16>(v2053)
  t485 = extract<15:8>(v2053)
  t486 = extract<63:56>(v2055)
  t487 = extract<55:48>(v2055)
  t488 = extract<47:40>(v2055)
  t489 = extract<39:32>(v2055)
  t490 = extract<31:24>(v2055)
  t491 = extract<23:16>(v2055)
  t492 = extract<15:8>(v2055)
  t493 = extract<63:56>(v2057)
  t494 = extract<55:48>(v2057)
  t495 = extract<47:40>(v2057)
  t496 = extract<39:32>(v2057)
  t497 = extract<31:24>(v2057)
  t498 = extract<23:16>(v2057)
  t499 = extract<15:8>(v2057)
  t500 = extract<63:56>(v2403)
  t501 = extract<55:48>(v2403)
  t502 = extract<47:40>(v2403)
  t503 = extract<39:32>(v2403)
  t504 = extract<31:24>(v2403)
  t505 = extract<23:16>(v2403)
  t506 = extract<15:8>(v2403)
  t507 = extract<63:56>(v2059)
  t508 = extract<55:48>(v2059)
  t509 = extract<47:40>(v2059)
  t510 = extract<39:32>(v2059)
  t511 = extract<31:24>(v2059)
  t512 = extract<23:16>(v2059)
  t513 = extract<15:8>(v2059)
  t514 = extract<63:56>(v2049)
  t515 = extract<55:48>(v2049)
  t516 = extract<47:40>(v2049)
  t517 = extract<39:32>(v2049)
  t518 = extract<31:24>(v2049)
  t519 = extract<23:16>(v2049)
  t520 = extract<15:8>(v2049)
  t521 = extract<63:56>(v3171)
  t522 = extract<55:48>(v3171)
  t523 = extract<47:40>(v3171)
  t524 = extract<39:32>(v3171)
  t525 = extract<31:24>(v3171)
  t526 = extract<23:16>(v3171)
  t527 = extract<15:8>(v3171)
  t528 = extract<63:56>(v3184)
  t529 = extract<55:48>(v3184)
  t530 = extract<47:40>(v3184)
  t531 = extract<39:32>(v3184)
  t532 = extract<31:24>(v3184)
  t533 = extract<23:16>(v3184)
  t534 = extract<15:8>(v3184)
  t535 = extract<63:56>(v3210)
  t536 = extract<55:48>(v3210)
  t537 = extract<47:40>(v3210)
  t538 = extract<39:32>(v3210)
  t539 = extract<31:24>(v3210)
  t540 = extract<23:16>(v3210)
  t541 = extract<15:8>(v3210)
  t542 = extract<31:0>(v2058)
  t543 = extract<63:56>(v3265)
  t544 = extract<55:48>(v3265)
  t545 = extract<47:40>(v3265)
  t546 = extract<39:32>(v3265)
  t547 = extract<31:24>(v3265)
  t548 = extract<23:16>(v3265)
  t549 = extract<15:8>(v3265)
  t550 = extract<63:56>(v3291)
  t551 = extract<55:48>(v3291)
  t552 = extract<47:40>(v3291)
  t553 = extract<39:32>(v3291)
  t554 = extract<31:24>(v3291)
  t555 = extract<23:16>(v3291)
  t556 = extract<15:8>(v3291)
  t557 = extract<63:56>(v3304)
  t558 = extract<55:48>(v3304)
  t559 = extract<47:40>(v3304)
  t560 = extract<39:32>(v3304)
  t561 = extract<31:24>(v3304)
  t562 = extract<23:16>(v3304)
  t563 = extract<15:8>(v3304)
  t564 = extract<63:56>(v3343)
  t565 = extract<55:48>(v3343)
  t566 = extract<47:40>(v3343)
  t567 = extract<39:32>(v3343)
  t568 = extract<31:24>(v3343)
  t569 = extract<23:16>(v3343)
  t570 = extract<15:8>(v3343)
  t571 = extract<63:56>(v3224)
  t572 = extract<55:48>(v3224)
  t573 = extract<47:40>(v3224)
  t574 = extract<39:32>(v3224)
  t575 = extract<63:56>(v3643)
  t576 = extract<55:48>(v3643)
  t577 = extract<47:40>(v3643)
  t578 = extract<39:32>(v3643)
  t579 = extract<31:24>(v3643)
  t580 = extract<23:16>(v3643)
  t581 = extract<15:8>(v3643)
  t582 = extract<63:56>(v3806)
  t583 = extract<55:48>(v3806)
  t584 = extract<47:40>(v3806)
  t585 = extract<39:32>(v3806)
  t586 = extract<31:24>(v3806)
  t587 = extract<23:16>(v3806)
  t588 = extract<15:8>(v3806)
  t589 = extract<63:56>(v3890)
  t590 = extract<55:48>(v3890)
  t591 = extract<47:40>(v3890)
  t592 = extract<39:32>(v3890)
  t593 = extract<31:24>(v3890)
  t594 = extract<23:16>(v3890)
  t595 = extract<15:8>(v3890)
  t596 = (extract<31:0>(v3910) & extract<31:0>(v3824))
  t597 = extract<63:56>(v3913)
  t598 = extract<55:48>(v3913)
  t599 = extract<47:40>(v3913)
  t600 = extract<39:32>(v3913)
  t601 = extract<31:24>(v3912)
  t602 = extract<23:16>(v3912)
  t603 = extract<15:8>(v3912)
  t604 = (extract<31:0>(v3974) >> 0x1f)
  t605 = extract<63:56>(v3977)
  t606 = extract<55:48>(v3977)
  t607 = extract<47:40>(v3977)
  t608 = extract<39:32>(v3977)
  t609 = extract<31:24>(v3976)
  t610 = extract<23:16>(v3976)
  t611 = extract<15:8>(v3976)
  t612 = (extract<31:0>(v3171) * 0x13f13357)
  t613 = extract<63:56>(v4588)
  t614 = extract<55:48>(v4588)
  t615 = extract<47:40>(v4588)
  t616 = extract<39:32>(v4588)
  t617 = extract<31:24>(v4587)
  t618 = extract<23:16>(v4587)
  t619 = extract<15:8>(v4587)
  t620 = (v4587 & 0x1ffff)
  t621 = (v4587 >> 0x11)
  t622 = extract<31:0>(v4755)
  t623 = (v4763 << 0x11)
  t624 = (v4652 + v4772)
  t625 = extract<63:56>(v5277)
  t626 = extract<55:48>(v5277)
  t627 = extract<47:40>(v5277)
  t628 = extract<39:32>(v5277)
  t629 = extract<31:24>(v5277)
  t630 = extract<23:16>(v5277)
  t631 = extract<15:8>(v5277)
  t632 = extract<63:56>(v5908)
  t633 = extract<55:48>(v5908)
  t634 = extract<47:40>(v5908)
  t635 = extract<39:32>(v5908)
  t636 = extract<31:24>(v5908)
  t637 = extract<23:16>(v5908)
  t638 = extract<15:8>(v5908)
  t639 = extract<63:56>(v7705)
  t640 = extract<55:48>(v7705)
  t641 = extract<47:40>(v7705)
  t642 = extract<39:32>(v7705)
  t643 = extract<31:24>(v7705)
  t644 = extract<23:16>(v7705)
  t645 = extract<15:8>(v7705)
  t646 = extract<31:0>(v7899)
  t647 = (v7901 & 0xa4ef25)
  t648 = (v7904 + v7904)
  t649 = extract<31:0>((v7899 + v7897))
  t650 = (v7921 & 0xfffffff)
  t651 = -(v7912)
  t652 = extract<31:0>((v7899 + v7935))
  t653 = (v7943 + 0xa4ef25)
  t654 = (v7946 & 0xfffffff)
  t655 = (extract<31:0>(v7976) & 0x666b5e)
  t656 = (v7926 - 0xa4ef25)
  t657 = (v7955 - v7926)
  t658 = (extract<31:0>(v7965) + extract<31:0>(v8006))
  t659 = extract<31:0>((v8026 + v8034))
  t660 = (v8036 & 0xfffffff)
  t661 = (v8036 - v7983)
  t662 = (v8049 - extract<31:0>(v8023))
  t663 = (v8058 & 0xfffffff)
  t664 = (v8025 & 0xfffffff)
  t665 = (v8041 - 0x83335af)
  t666 = (v8069 - v8041)
  t667 = (v7983 | extract<31:0>(v8023))
  t668 = (v4587 << 0x7)
  t669 = (v8209 ^ v4587)
  t670 = (v8233 >> 0x17)
  t671 = (v8260 ^ v8233)
  t672 = (v8268 << 0x7)
  t673 = (v8297 ^ v8268)
  t674 = ((((((v8134 == 1) ? 0x1 : 0x0) | (((v8000 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8095)) - ((((((~(v8017) & ~(v8021)) == 1) ? 0x1 : 0x0) & ((v8165 == 1) ? 0x1 : 0x0)) | (((~(v8151) & ~(v8155)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8102) & 0xe7))) + 0x73)
  t675 = zext<?>(v8330)
  t676 = extract<63:56>(v8525)
  t677 = extract<55:48>(v8525)
  t678 = extract<47:40>(v8525)
  t679 = extract<39:32>(v8525)
  t680 = extract<31:24>(v8525)
  t681 = extract<23:16>(v8525)
  t682 = extract<15:8>(v8525)
  t683 = extract<63:56>(v8594)
  t684 = extract<55:48>(v8594)
  t685 = extract<47:40>(v8594)
  t686 = extract<39:32>(v8594)
  t687 = extract<31:24>(v8594)
  t688 = extract<23:16>(v8594)
  t689 = extract<15:8>(v8594)
  t690 = (extract<7:0>(v3976) ^ 0x1)
  t691 = zext<?>(v8673)
  t692 = extract<31:24>(v8674)
  t693 = extract<23:16>(v8674)
  t694 = extract<15:8>(v8674)
  t695 = (0x1 & v8674)
  t696 = extract<63:56>(v8742)
  t697 = extract<55:48>(v8742)
  t698 = extract<47:40>(v8742)
  t699 = extract<39:32>(v8742)
  t700 = extract<31:24>(v8742)
  t701 = extract<23:16>(v8742)
  t702 = extract<15:8>(v8742)
  t703 = (0x87 & v3912)
  t704 = (v8980 & 0x1)
  t705 = (0x87 & ((v8673 & v6998) | v2832))
  t706 = zext<?>(v9569)
  t707 = extract<63:56>(v9686)
  t708 = extract<55:48>(v9686)
  t709 = extract<47:40>(v9686)
  t710 = extract<39:32>(v9686)
  t711 = extract<31:24>(v9686)
  t712 = extract<23:16>(v9686)
  t713 = extract<15:8>(v9686)
  t714 = extract<63:56>(v9699)
  t715 = extract<55:48>(v9699)
  t716 = extract<47:40>(v9699)
  t717 = extract<39:32>(v9699)
  t718 = extract<31:24>(v9699)
  t719 = extract<23:16>(v9699)
  t720 = extract<15:8>(v9699)
  t721 = extract<63:56>(v9712)
  t722 = extract<55:48>(v9712)
  t723 = extract<47:40>(v9712)
  t724 = extract<39:32>(v9712)
  t725 = extract<31:24>(v9712)
  t726 = extract<23:16>(v9712)
  t727 = extract<15:8>(v9712)
  t728 = extract<63:56>(v9738)
  t729 = extract<55:48>(v9738)
  t730 = extract<47:40>(v9738)
  t731 = extract<39:32>(v9738)
  t732 = extract<31:24>(v9738)
  t733 = extract<23:16>(v9738)
  t734 = extract<15:8>(v9738)
  t735 = extract<63:56>(v9203)
  t736 = extract<55:48>(v9203)
  t737 = extract<47:40>(v9203)
  t738 = extract<39:32>(v9203)
  t739 = extract<31:24>(v9203)
  t740 = extract<23:16>(v9203)
  t741 = extract<15:8>(v9203)
  t742 = extract<63:56>(v9498)
  t743 = extract<55:48>(v9498)
  t744 = extract<47:40>(v9498)
  t745 = extract<39:32>(v9498)
  t746 = extract<31:24>(v9498)
  t747 = extract<23:16>(v9498)
  t748 = extract<15:8>(v9498)
  t749 = extract<63:56>(v9638)
  t750 = extract<55:48>(v9638)
  t751 = extract<47:40>(v9638)
  t752 = extract<39:32>(v9638)
  t753 = extract<31:24>(v9638)
  t754 = extract<23:16>(v9638)
  t755 = extract<15:8>(v9638)
  t756 = extract<63:56>(v9648)
  t757 = extract<55:48>(v9648)
  t758 = extract<47:40>(v9648)
  t759 = extract<39:32>(v9648)
  t760 = extract<31:24>(v9648)
  t761 = extract<23:16>(v9648)
  t762 = extract<15:8>(v9648)
  t763 = extract<63:56>(v9963)
  t764 = extract<55:48>(v9963)
  t765 = extract<47:40>(v9963)
  t766 = extract<39:32>(v9963)
  t767 = extract<31:24>(v9963)
  t768 = extract<23:16>(v9963)
  t769 = extract<15:8>(v9963)
  t770 = extract<63:56>(v10325)
  t771 = extract<55:48>(v10325)
  t772 = extract<47:40>(v10325)
  t773 = extract<39:32>(v10325)
  t774 = extract<31:24>(v10325)
  t775 = extract<23:16>(v10325)
  t776 = extract<15:8>(v10325)
  t777 = extract<63:56>(v10352)
  t778 = extract<55:48>(v10352)
  t779 = extract<47:40>(v10352)
  t780 = extract<39:32>(v10352)
  t781 = extract<31:24>(v10352)
  t782 = extract<23:16>(v10352)
  t783 = extract<15:8>(v10352)
  t784 = extract<63:56>(v10365)
  t785 = extract<55:48>(v10365)
  t786 = extract<47:40>(v10365)
  t787 = extract<39:32>(v10365)
  t788 = extract<31:24>(v10365)
  t789 = extract<23:16>(v10365)
  t790 = extract<15:8>(v10365)
  t791 = extract<63:56>(v10574)
  t792 = extract<55:48>(v10574)
  t793 = extract<47:40>(v10574)
  t794 = extract<39:32>(v10574)
  t795 = extract<31:24>(v10574)
  t796 = extract<23:16>(v10574)
  t797 = extract<15:8>(v10574)
  t798 = extract<63:56>(v10589)
  t799 = extract<55:48>(v10589)
  t800 = extract<47:40>(v10589)
  t801 = extract<39:32>(v10589)
  t802 = extract<31:24>(v10589)
  t803 = extract<23:16>(v10589)
  t804 = extract<15:8>(v10589)
  t805 = extract<63:56>(v10641)
  t806 = extract<55:48>(v10641)
  t807 = extract<47:40>(v10641)
  t808 = extract<39:32>(v10641)
  t809 = extract<31:24>(v10641)
  t810 = extract<23:16>(v10641)
  t811 = extract<15:8>(v10641)
  t812 = extract<63:56>(v10667)
  t813 = extract<55:48>(v10667)
  t814 = extract<47:40>(v10667)
  t815 = extract<39:32>(v10667)
  t816 = extract<31:24>(v10667)
  t817 = extract<23:16>(v10667)
  t818 = extract<15:8>(v10667)
  t819 = extract<63:56>(v10680)
  t820 = extract<55:48>(v10680)
  t821 = extract<47:40>(v10680)
  t822 = extract<39:32>(v10680)
  t823 = extract<31:24>(v10680)
  t824 = extract<23:16>(v10680)
  t825 = extract<15:8>(v10680)
  t826 = extract<63:56>(v10693)
  t827 = extract<55:48>(v10693)
  t828 = extract<47:40>(v10693)
  t829 = extract<39:32>(v10693)
  t830 = extract<31:24>(v10693)
  t831 = extract<23:16>(v10693)
  t832 = extract<15:8>(v10693)
  t833 = extract<63:56>(v10706)
  t834 = extract<55:48>(v10706)
  t835 = extract<47:40>(v10706)
  t836 = extract<39:32>(v10706)
  t837 = extract<31:24>(v10706)
  t838 = extract<23:16>(v10706)
  t839 = extract<15:8>(v10706)
  t840 = extract<63:56>(v10719)
  t841 = extract<55:48>(v10719)
  t842 = extract<47:40>(v10719)
  t843 = extract<39:32>(v10719)
  t844 = extract<31:24>(v10719)
  t845 = extract<23:16>(v10719)
  t846 = extract<15:8>(v10719)
  t847 = extract<63:56>(v10732)
  t848 = extract<55:48>(v10732)
  t849 = extract<47:40>(v10732)
  t850 = extract<39:32>(v10732)
  t851 = extract<31:24>(v10732)
  t852 = extract<23:16>(v10732)
  t853 = extract<15:8>(v10732)
  t854 = extract<63:56>(v10943)
  t855 = extract<55:48>(v10943)
  t856 = extract<47:40>(v10943)
  t857 = extract<39:32>(v10943)
  t858 = extract<31:24>(v10943)
  t859 = extract<23:16>(v10943)
  t860 = extract<15:8>(v10943)
  t861 = extract<63:56>(v11035)
  t862 = extract<55:48>(v11035)
  t863 = extract<47:40>(v11035)
  t864 = extract<39:32>(v11035)
  t865 = extract<31:24>(v11035)
  t866 = extract<23:16>(v11035)
  t867 = extract<15:8>(v11035)
  t868 = (v12002 - v12009)
  t869 = (extract<31:0>(v12071) & extract<31:0>(v11951))
  t870 = extract<63:56>(v12302)
  t871 = extract<55:48>(v12302)
  t872 = extract<47:40>(v12302)
  t873 = extract<39:32>(v12302)
  t874 = extract<31:24>(v12302)
  t875 = extract<23:16>(v12302)
  t876 = extract<15:8>(v12302)
  t877 = extract<63:56>(v12368)
  t878 = extract<55:48>(v12368)
  t879 = extract<47:40>(v12368)
  t880 = extract<39:32>(v12368)
  t881 = extract<31:24>(v12368)
  t882 = extract<23:16>(v12368)
  t883 = extract<15:8>(v12368)
  t884 = extract<63:56>(v12074)
  t885 = extract<55:48>(v12074)
  t886 = extract<47:40>(v12074)
  t887 = extract<39:32>(v12074)
  t888 = extract<31:24>(v12073)
  t889 = extract<23:16>(v12073)
  t890 = extract<15:8>(v12073)
  t891 = extract<63:56>(v12503)
  t892 = extract<55:48>(v12503)
  t893 = extract<47:40>(v12503)
  t894 = extract<39:32>(v12503)
  t895 = extract<31:24>(v12503)
  t896 = extract<23:16>(v12503)
  t897 = extract<15:8>(v12503)
  t898 = extract<63:56>(v12520)
  t899 = extract<55:48>(v12520)
  t900 = extract<47:40>(v12520)
  t901 = extract<39:32>(v12520)
  t902 = extract<31:24>(v12520)
  t903 = extract<23:16>(v12520)
  t904 = extract<15:8>(v12520)
  t905 = extract<63:56>(v12539)
  t906 = extract<55:48>(v12539)
  t907 = extract<47:40>(v12539)
  t908 = extract<39:32>(v12539)
  t909 = extract<31:24>(v12539)
  t910 = extract<23:16>(v12539)
  t911 = extract<15:8>(v12539)
  t912 = extract<63:56>(v13088)
  t913 = extract<55:48>(v13088)
  t914 = extract<47:40>(v13088)
  t915 = extract<39:32>(v13088)
  t916 = extract<31:24>(v13088)
  t917 = extract<23:16>(v13088)
  t918 = extract<15:8>(v13088)
  t919 = extract<63:56>(v13170)
  t920 = extract<55:48>(v13170)
  t921 = extract<47:40>(v13170)
  t922 = extract<39:32>(v13170)
  t923 = extract<31:24>(v13170)
  t924 = extract<23:16>(v13170)
  t925 = extract<15:8>(v13170)
  t926 = extract<63:56>(v13210)
  t927 = extract<55:48>(v13210)
  t928 = extract<47:40>(v13210)
  t929 = extract<39:32>(v13210)
  t930 = extract<31:24>(v13210)
  t931 = extract<23:16>(v13210)
  t932 = extract<15:8>(v13210)
  t933 = extract<63:56>(v13361)
  t934 = extract<55:48>(v13361)
  t935 = extract<47:40>(v13361)
  t936 = extract<39:32>(v13361)
  t937 = extract<31:24>(v13361)
  t938 = extract<23:16>(v13361)
  t939 = extract<15:8>(v13361)
  t940 = extract<31:0>(v13672)
  t941 = extract<63:56>(v13919)
  t942 = extract<55:48>(v13919)
  t943 = extract<47:40>(v13919)
  t944 = extract<39:32>(v13919)
  t945 = extract<31:24>(v13919)
  t946 = extract<23:16>(v13919)
  t947 = extract<15:8>(v13919)
  t948 = extract<63:56>(v14752)
  t949 = extract<55:48>(v14752)
  t950 = extract<47:40>(v14752)
  t951 = extract<39:32>(v14752)
  t952 = extract<31:24>(v14752)
  t953 = extract<23:16>(v14752)
  t954 = extract<15:8>(v14752)
  t955 = ((((v14902 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb)
  t956 = zext<?>(v14933)
  t957 = extract<63:56>(v14948)
  t958 = extract<55:48>(v14948)
  t959 = extract<47:40>(v14948)
  t960 = extract<39:32>(v14948)
  t961 = extract<31:24>(v14948)
  t962 = extract<23:16>(v14948)
  t963 = extract<15:8>(v14948)
  t964 = extract<31:0>(v15002)
  t965 = (extract<31:0>(v10706) * 0xe16e0673)
  t966 = extract<63:56>(v15363)
  t967 = extract<55:48>(v15363)
  t968 = extract<47:40>(v15363)
  t969 = extract<39:32>(v15363)
  t970 = extract<31:24>(v15363)
  t971 = extract<23:16>(v15363)
  t972 = extract<15:8>(v15363)
  t973 = extract<63:56>(v15585)
  t974 = extract<55:48>(v15585)
  t975 = extract<47:40>(v15585)
  t976 = extract<39:32>(v15585)
  t977 = extract<31:24>(v15585)
  t978 = extract<23:16>(v15585)
  t979 = extract<15:8>(v15585)
  t980 = extract<63:56>(v14506)
  t981 = extract<55:48>(v14506)
  t982 = extract<47:40>(v14506)
  t983 = extract<39:32>(v14506)
  t984 = extract<31:24>(v14506)
  t985 = extract<23:16>(v14506)
  t986 = extract<15:8>(v14506)
  t987 = extract<63:56>(v15609)
  t988 = extract<55:48>(v15609)
  t989 = extract<47:40>(v15609)
  t990 = extract<39:32>(v15609)
  t991 = extract<31:24>(v15609)
  t992 = extract<23:16>(v15609)
  t993 = extract<15:8>(v15609)
  t994 = extract<63:56>(v14862)
  t995 = extract<55:48>(v14862)
  t996 = extract<47:40>(v14862)
  t997 = extract<39:32>(v14862)
  t998 = extract<31:24>(v14862)
  t999 = extract<23:16>(v14862)
  t1000 = extract<15:8>(v14862)
  t1001 = extract<63:56>(v15659)
  t1002 = extract<55:48>(v15659)
  t1003 = extract<47:40>(v15659)
  t1004 = extract<39:32>(v15659)
  t1005 = extract<31:24>(v15659)
  t1006 = extract<23:16>(v15659)
  t1007 = extract<15:8>(v15659)
  t1008 = extract<63:56>(v15137)
  t1009 = extract<55:48>(v15137)
  t1010 = extract<47:40>(v15137)
  t1011 = extract<39:32>(v15137)
  t1012 = extract<31:24>(v15137)
  t1013 = extract<23:16>(v15137)
  t1014 = extract<15:8>(v15137)
  t1015 = extract<63:56>(v15297)
  t1016 = extract<55:48>(v15297)
  t1017 = extract<47:40>(v15297)
  t1018 = extract<39:32>(v15297)
  t1019 = extract<31:24>(v15297)
  t1020 = extract<23:16>(v15297)
  t1021 = extract<15:8>(v15297)
  t1022 = extract<63:56>(v15733)
  t1023 = extract<55:48>(v15733)
  t1024 = extract<47:40>(v15733)
  t1025 = extract<39:32>(v15733)
  t1026 = extract<31:24>(v15733)
  t1027 = extract<23:16>(v15733)
  t1028 = extract<15:8>(v15733)
  t1029 = extract<63:56>(v15900)
  t1030 = extract<55:48>(v15900)
  t1031 = extract<47:40>(v15900)
  t1032 = extract<39:32>(v15900)
  t1033 = extract<31:24>(v15900)
  t1034 = extract<23:16>(v15900)
  t1035 = extract<15:8>(v15900)
  t1036 = extract<63:56>(v16127)
  t1037 = extract<55:48>(v16127)
  t1038 = extract<47:40>(v16127)
  t1039 = extract<39:32>(v16127)
  t1040 = extract<31:24>(v16127)
  t1041 = extract<23:16>(v16127)
  t1042 = extract<15:8>(v16127)
  t1043 = extract<63:56>(v16251)
  t1044 = extract<55:48>(v16251)
  t1045 = extract<47:40>(v16251)
  t1046 = extract<39:32>(v16251)
  t1047 = extract<31:24>(v16251)
  t1048 = extract<23:16>(v16251)
  t1049 = extract<15:8>(v16251)
  t1050 = extract<63:56>(v16306)
  t1051 = extract<55:48>(v16306)
  t1052 = extract<47:40>(v16306)
  t1053 = extract<39:32>(v16306)
  t1054 = extract<31:24>(v16306)
  t1055 = extract<23:16>(v16306)
  t1056 = extract<15:8>(v16306)
  t1057 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v16138, v16139, v16140, v16141, v16142, v16143, v16144, v16145)
  t1058 = concat(v9822, v9823, v9824, v9825, v9826, v9827, v9828, v9829, v9811, v9812, v9813, v9814, v9815, v9816, v9817, v9818)
  t1059 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v15736, v15737, v15738, v15739, v15740, v15741, v15742, v15743)
  t1060 = concat(v15723, v15724, v15725, v15726, v15727, v15728, v15729, v15730, v15710, v15711, v15712, v15713, v15714, v15715, v15716, v15717)
  t1061 = concat(v15699, v15700, v15701, v15702, v15703, v15704, v15705, v15706, v15688, v15689, v15690, v15691, v15692, v15693, v15694, v15695)
  t1062 = concat(v15662, v15663, v15664, v15665, v15666, v15667, v15668, v15669, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t1063 = concat(v15649, v15650, v15651, v15652, v15653, v15654, v15655, v15656, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t1064 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v15612, v15613, v15614, v15615, v15616, v15617, v15618, v15619)
  t1065 = concat(v15599, v15600, v15601, v15602, v15603, v15604, v15605, v15606, v15588, v15589, v15590, v15591, v15592, v15593, v15594, v15595)
  t1066 = extract<63:56>(v17338)
  t1067 = extract<55:48>(v17338)
  t1068 = extract<47:40>(v17338)
  t1069 = extract<39:32>(v17338)
  t1070 = extract<31:24>(v17338)
  t1071 = extract<23:16>(v17338)
  t1072 = extract<15:8>(v17338)
  t1073 = extract<63:56>(v17359)
  t1074 = extract<55:48>(v17359)
  t1075 = extract<47:40>(v17359)
  t1076 = extract<39:32>(v17359)
  t1077 = extract<31:24>(v17359)
  t1078 = extract<23:16>(v17359)
  t1079 = extract<15:8>(v17359)
  t1080 = (v17709 - v17759)
  t1081 = extract<31:0>(v17709)
  t1082 = (v17780 & extract<31:0>(v17776))
  t1083 = extract<63:56>(v18220)
  t1084 = extract<55:48>(v18220)
  t1085 = extract<47:40>(v18220)
  t1086 = extract<39:32>(v18220)
  t1087 = extract<31:24>(v18220)
  t1088 = extract<23:16>(v18220)
  t1089 = extract<15:8>(v18220)
  t1090 = extract<63:56>(v18298)
  t1091 = extract<55:48>(v18298)
  t1092 = extract<47:40>(v18298)
  t1093 = extract<39:32>(v18298)
  t1094 = extract<31:24>(v18298)
  t1095 = extract<23:16>(v18298)
  t1096 = extract<15:8>(v18298)
  t1097 = extract<63:56>(v18342)
  t1098 = extract<55:48>(v18342)
  t1099 = extract<47:40>(v18342)
  t1100 = extract<39:32>(v18342)
  t1101 = extract<31:24>(v18342)
  t1102 = extract<23:16>(v18342)
  t1103 = extract<15:8>(v18342)
  t1104 = extract<63:56>(v18369)
  t1105 = extract<55:48>(v18369)
  t1106 = extract<47:40>(v18369)
  t1107 = extract<39:32>(v18369)
  t1108 = extract<31:24>(v18369)
  t1109 = extract<23:16>(v18369)
  t1110 = extract<15:8>(v18369)
  t1111 = extract<63:56>(v18398)
  t1112 = extract<55:48>(v18398)
  t1113 = extract<47:40>(v18398)
  t1114 = extract<39:32>(v18398)
  t1115 = extract<31:24>(v18398)
  t1116 = extract<23:16>(v18398)
  t1117 = extract<15:8>(v18398)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414bccdc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429a8a96: mov rbp, rsp
    rbp = v2770;

    // 0x1429a8aa0: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1429a8aa8: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1429a8b2f: mov r11, rdi
    r11 = v2916;

    // 0x1429a8b3c: mov rsi, rcx
    rsi = v2922;

    // 0x1429a8b42: sub rsi, rdx
    rsi = v2932;

    // 0x1429a8b56: mov r14, r11
    r14 = v2918;

    // 0x1429a8b60: add rax, rdx
    rax = v2975;

    // 0x1429a8b63: add rax, rdi
    rax = v2983;

    // 0x1429a8b8a: mov r11, rsi
    r11 = v3001;

    // 0x1429a8bee: add rdi, r9
    rdi = v3098;

    // 0x1429a8c02: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1429a8c0d: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1429a8c16: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1429a8c2b: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1429a8c34: mov r11d, dword ptr [r12 + 0x88]
    r11 = t1;

    // 0x1429a8c3c: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1429a8c69: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1429a8c78: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1429a8c87: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1429a8c96: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1429a8cc3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1429a8d16: sub rcx, rsi
    rcx = v3428;

    // 0x1429a8d29: add rdx, rsi
    rdx = v3454;

    // 0x1429a8d30: add rdx, rax
    rdx = v3462;

    // 0x1429a8d47: mov rsi, r8
    rsi = v2792;

    // 0x1429a8d4a: mov r14, r8
    r14 = v2792;

    // 0x1429a8d61: mov r9, r11
    r9 = v3224;

    // 0x1429a8d64: xor r9, r8
    r9 = t2;

    // 0x1429a8d67: imul r9, r8
    r9 = t3;

    // 0x1429a8d6b: mov rcx, r9
    rcx = v3535;

    // 0x1429a8d6e: shr rcx, 0x3c
    rcx = t4;

    // 0x1429a8d72: mov rax, r9
    rax = v3535;

    // 0x1429a8d75: shr rax, 0x20
    rax = t5;

    // 0x1429a8d79: shr rax, cl
    rax = t6;

    // 0x1429a8d89: xor rax, r9
    rax = t7;

    // 0x1429a8d8c: imul rax, r8
    rax = t8;

    // 0x1429a8d9a: mov r8, r11
    r8 = v3224;

    // 0x1429a8d9d: xor r8, rdi
    r8 = t9;

    // 0x1429a8da0: imul r8, rdi
    r8 = t10;

    // 0x1429a8da4: mov rcx, r8
    rcx = v3596;

    // 0x1429a8da7: shr rcx, 0x3c
    rcx = t11;

    // 0x1429a8dab: mov r9, r8
    r9 = v3596;

    // 0x1429a8dae: shr r9, 0x20
    r9 = t12;

    // 0x1429a8db2: shr r9, cl
    r9 = t13;

    // 0x1429a8db5: xor r9, r8
    r9 = t14;

    // 0x1429a8db8: imul r9, rdi
    r9 = t15;

    // 0x1429a8dbc: xor rax, r9
    rax = t16;

    // 0x1429a8dbf: mov r13, r9
    r13 = v3632;

    // 0x1429a8dcc: mov r8, r11
    r8 = v3224;

    // 0x1429a8dd3: xor r8, rdi
    r8 = t17;

    // 0x1429a8dd6: imul r8, rdi
    r8 = t18;

    // 0x1429a8dda: mov rcx, r8
    rcx = v3667;

    // 0x1429a8ddd: shr rcx, 0x3c
    rcx = t19;

    // 0x1429a8de1: mov r9, r8
    r9 = v3667;

    // 0x1429a8de4: shr r9, 0x20
    r9 = t20;

    // 0x1429a8de8: shr r9, cl
    r9 = t21;

    // 0x1429a8df5: xor rcx, rax
    rcx = t22;

    // 0x1429a8df8: xor r9, r8
    r9 = t23;

    // 0x1429a8dfb: imul r9, rdi
    r9 = t24;

    // 0x1429a8dff: xor r9, r13
    r9 = t25;

    // 0x1429a8e10: xor rax, r9
    rax = t26;

    // 0x1429a8e13: mov r8, rax
    r8 = v3736;

    // 0x1429a8e2f: or r8, rcx
    r8 = t27;

    // 0x1429a8e39: sete dil
    rdi = t28;

    // 0x1429a8e47: xor r11, r8
    r11 = t29;

    // 0x1429a8e4a: imul r11, r8
    r11 = t30;

    // 0x1429a8e4e: mov rcx, r11
    rcx = v3835;

    // 0x1429a8e51: shr rcx, 0x3c
    rcx = t31;

    // 0x1429a8e55: mov r10, r11
    r10 = v3835;

    // 0x1429a8e58: shr r10, 0x20
    r10 = t32;

    // 0x1429a8e5c: shr r10, cl
    r10 = t33;

    // 0x1429a8e6c: xor r10, r11
    r10 = t34;

    // 0x1429a8e6f: imul r10, r8
    r10 = t35;

    // 0x1429a8e73: xor r10, r13
    r10 = t36;

    // 0x1429a8e80: xor rax, r10
    rax = t37;

    // 0x1429a8e8f: sete al
    rax = t38;

    // 0x1429a8e92: and eax, edi
    rax = t39;

    // 0x1429a8e94: mov rdi, rax
    rdi = v3913;

    // 0x1429a8ea5: mov r13, rbx
    r13 = v2794;

    // 0x1429a8eb2: mov rcx, r8
    rcx = v3944;

    // 0x1429a8ec8: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3304;

    // 0x1429a8ecf: shr ebx, 0x1f
    rbx = t40;

    // 0x1429a8ed2: imul rdx, rbx
    rdx = t41;

    // 0x1429a8eda: mov r15, qword ptr [rbp - 0x30]
    r15 = v3497;

    // 0x1429a8ee1: add rax, rdx
    rax = t42;

    // 0x1429a8ee4: imul rsi, rdi
    rsi = t43;

    // 0x1429a8ee8: sub rax, rsi
    rax = t44;

    // 0x1429a8ef5: add rcx, rax
    rcx = t45;

    // 0x1429a8ef8: lea rax, [rsi + r8]
    rax = t46;

    // 0x1429a8efc: mov rsi, r8
    rsi = v3944;

    // 0x1429a8eff: mov r10, qword ptr [rbp - 0x10]
    r10 = v2852;

    // 0x1429a8f0e: mov rdx, rdi
    rdx = v4049;

    // 0x1429a8f11: sub rdx, rax
    rdx = t47;

    // 0x1429a8f14: add rax, rcx
    rax = v4039;

    // 0x1429a8f17: sub rdx, rcx
    rdx = v4053;

    // 0x1429a8f1a: mov r8, qword ptr [rbp - 0x18]
    r8 = v2918;

    // 0x1429a8f50: imul rcx, rbx
    rcx = t48;

    // 0x1429a8f54: add rcx, rsi
    rcx = t49;

    // 0x1429a8f68: mov rdx, r14
    rdx = v3495;

    // 0x1429a8f75: sub rax, rcx
    rax = v4188;

    // 0x1429a8f85: add rcx, rdi
    rcx = v4049;

    // 0x1429a8f88: mov rbx, rdi
    rbx = v4049;

    // 0x1429a8f9d: mov r9, r11
    r9 = v4228;

    // 0x1429a8fc9: mov r10, r11
    r10 = v4228;

    // 0x1429a8fcc: mov r15, r11
    r15 = v4228;

    // 0x1429a8fda: mov rdi, rax
    rdi = v4243;

    // 0x1429a8fee: add rsi, r10
    rsi = v4319;

    // 0x1429a8ffb: mov rbx, r13
    rbx = v3935;

    // 0x1429a9024: mov r13, qword ptr [rbp - 0x38]
    r13 = v3977;

    // 0x1429a9028: imul r10, r13
    r10 = t50;

    // 0x1429a902c: add r15, r10
    r15 = t51;

    // 0x1429a903f: mov r11, qword ptr [rbp - 0x10]
    r11 = v2852;

    // 0x1429a9047: sub r9, r15
    r9 = v4413;

    // 0x1429a9066: add r15, r14
    r15 = v4449;

    // 0x1429a9078: mov r9, r10
    r9 = v4465;

    // 0x1429a9085: sub rdx, r10
    rdx = v4488;

    // 0x1429a9088: imul rdx, r13
    rdx = t52;

    // 0x1429a908c: add rdx, r9
    rdx = t53;

    // 0x1429a9093: add rax, r10
    rax = v4465;

    // 0x1429a90a3: mov r9, r10
    r9 = v4465;

    // 0x1429a90b7: sub rax, rdx
    rax = v4563;

    // 0x1429a90ba: add rax, r9
    rax = v4571;

    // 0x1429a90bd: imul r14d, dword ptr [rbp - 0x40], 0x13f13357
    r14 = t54;

    // 0x1429a90cb: lea edi, [rsi + r14]
    rdi = t54;

    // 0x1429a90cf: mov r10d, edi
    r10 = t54;

    // 0x1429a90d2: sub edi, r9d
    rdi = t54;

    // 0x1429a90d5: sub edi, r9d
    rdi = t54;

    // 0x1429a90dd: mov r15d, r14d
    r15 = t54;

    // 0x1429a90e7: and r15d, ecx
    r15 = t55;

    // 0x1429a90ea: and r10d, ecx
    r10 = t56;

    // 0x1429a90ed: and edi, ecx
    rdi = t57;

    // 0x1429a90fe: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4083;

    // 0x1429a9108: mov r8, qword ptr [rbp - 0x18]
    r8 = v2918;

    // 0x1429a9113: mov ecx, r14d
    rcx = t54;

    // 0x1429a9116: shr ecx, 0x11
    rcx = t58;

    // 0x1429a9128: adc cx, si
    rcx = t59;

    // 0x1429a912b: sub ecx, r9d
    rcx = t60;

    // 0x1429a912e: shl ecx, 0x11
    rcx = t61;

    // 0x1429a9131: sub edi, r13d
    rdi = t57;

    // 0x1429a9134: add edi, ecx
    rdi = t62;

    // 0x1429a914a: mov r11, qword ptr [rbp - 0x30]
    r11 = v3497;

    // 0x1429a9170: mov r10, rcx
    r10 = v4837;

    // 0x1429a9173: mov rbx, rcx
    rbx = v4837;

    // 0x1429a9176: xor r10, r13
    r10 = v4841;

    // 0x1429a917d: mov rcx, r10
    rcx = v4854;

    // 0x1429a918b: mov r9, r10
    r9 = v4854;

    // 0x1429a91b3: mov r15, rbx
    r15 = v4845;

    // 0x1429a91b6: mov r14, rbx
    r14 = v4845;

    // 0x1429a91b9: xor r15, r10
    r15 = v4915;

    // 0x1429a91c0: mov rcx, r15
    rcx = v4928;

    // 0x1429a91c7: mov r13, r15
    r13 = v4928;

    // 0x1429a91db: mov r12, r9
    r12 = v4911;

    // 0x1429a91fb: lea rdx, [rdx + r8]
    rdx = v5004;

    // 0x1429a9214: mov r15, r14
    r15 = v4919;

    // 0x1429a921e: xor r15, r10
    r15 = v5019;

    // 0x1429a9225: mov rcx, r15
    rcx = v5041;

    // 0x1429a922c: mov r13, r15
    r13 = v5041;

    // 0x1429a9276: mov rdx, r14
    rdx = v4919;

    // 0x1429a9279: xor rdx, rax
    rdx = v5144;

    // 0x1429a9280: mov rcx, rdx
    rcx = v5155;

    // 0x1429a9287: mov rdi, rdx
    rdi = v5155;

    // 0x1429a92c9: mov r10, rcx
    r10 = v5246;

    // 0x1429a92cc: mov r8, qword ptr [rbp - 0x20]
    r8 = v4123;

    // 0x1429a92d0: add rsi, r8
    rsi = v5259;

    // 0x1429a92d3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2918;

    // 0x1429a92e5: imul rax, qword ptr [rbp - 0x100]
    rax = t63;

    // 0x1429a9302: mov r13, qword ptr [rbp - 0x78]
    r13 = v4337;

    // 0x1429a931d: add rax, r8
    rax = v5259;

    // 0x1429a9354: mov rdx, qword ptr [rsi + r9]
    rdx = v5369;

    // 0x1429a935f: mov rcx, rdx
    rcx = v5399;

    // 0x1429a9393: add rdx, r8
    rdx = v5259;

    // 0x1429a939f: mov rax, qword ptr [rax + r9]
    rax = v5369;

    // 0x1429a93a3: mov rdx, rax
    rdx = v5497;

    // 0x1429a93c1: mov rsi, rdi
    rsi = v5461;

    // 0x1429a93e4: add r14, r8
    r14 = v5259;

    // 0x1429a940d: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3226;

    // 0x1429a9414: mov rdx, r15
    rdx = v5667;

    // 0x1429a944b: add rax, r8
    rax = v5259;

    // 0x1429a9456: mov rdi, r10
    rdi = v5257;

    // 0x1429a945d: add rdx, r8
    rdx = v5259;

    // 0x1429a94bb: imul rcx, qword ptr [rbp - 0x50]
    rcx = t64;

    // 0x1429a94c0: mov rdx, rsi
    rdx = v5555;

    // 0x1429a94c3: add rdx, rcx
    rdx = t65;

    // 0x1429a94c6: imul r8, qword ptr [rbp - 0x38]
    r8 = t66;

    // 0x1429a94cb: sub r8, rcx
    r8 = t67;

    // 0x1429a94d2: sub r12, rcx
    r12 = t68;

    // 0x1429a94d5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2852;

    // 0x1429a94dd: add rdx, r8
    rdx = v5870;

    // 0x1429a94e7: sub r12, r8
    r12 = v5894;

    // 0x1429a9528: sub r8, r10
    r8 = v5984;

    // 0x1429a953b: add rcx, r10
    rcx = v6010;

    // 0x1429a954b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2918;

    // 0x1429a9553: add rax, r11
    rax = v6028;

    // 0x1429a9567: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4083;

    // 0x1429a956e: mov r15, rsi
    r15 = v6063;

    // 0x1429a9571: xor r15, r11
    r15 = v6061;

    // 0x1429a9578: mov rcx, r15
    rcx = v6074;

    // 0x1429a957f: mov rdx, r15
    rdx = v6074;

    // 0x1429a9593: mov r13, rsi
    r13 = v6063;

    // 0x1429a9596: xor r13, r10
    r13 = v6103;

    // 0x1429a959d: mov rcx, r13
    rcx = v6114;

    // 0x1429a95a4: mov r8, r13
    r8 = v6114;

    // 0x1429a95c6: mov r11, rsi
    r11 = v6063;

    // 0x1429a95c9: xor r11, r10
    r11 = v6165;

    // 0x1429a95d0: mov rcx, r11
    rcx = v6176;

    // 0x1429a95d7: mov r15, r11
    r15 = v6176;

    // 0x1429a95f6: mov rax, rdi
    rax = v6036;

    // 0x1429a95f9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5728;

    // 0x1429a9605: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5764;

    // 0x1429a9618: mov r12, rax
    r12 = v6241;

    // 0x1429a9658: mov r11, rsi
    r11 = v6063;

    // 0x1429a965b: xor r11, r10
    r11 = v6347;

    // 0x1429a9662: mov rcx, r11
    rcx = v6358;

    // 0x1429a9669: mov r15, r11
    r15 = v6358;

    // 0x1429a96aa: xor rsi, r10
    rsi = v6450;

    // 0x1429a96b1: mov rcx, rsi
    rcx = v6459;

    // 0x1429a96b8: mov r13, rsi
    r13 = v6459;

    // 0x1429a96f0: mov rdx, rcx
    rdx = v6540;

    // 0x1429a9701: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3224;

    // 0x1429a9705: xor rsi, r8
    rsi = t69;

    // 0x1429a9708: imul rsi, r8
    rsi = t70;

    // 0x1429a970c: mov rcx, rsi
    rcx = v6571;

    // 0x1429a970f: shr rcx, 0x3c
    rcx = t71;

    // 0x1429a9713: mov r10, rsi
    r10 = v6571;

    // 0x1429a9716: shr r10, 0x20
    r10 = t72;

    // 0x1429a971a: shr r10, cl
    r10 = t73;

    // 0x1429a971d: xor r10, rsi
    r10 = t74;

    // 0x1429a9720: imul r10, r8
    r10 = t75;

    // 0x1429a9724: xor r10, qword ptr [rbp - 0x58]
    r10 = t76;

    // 0x1429a972c: sub r10, rax
    r10 = v6611;

    // 0x1429a9739: add r15, r10
    r15 = t77;

    // 0x1429a973c: imul r15, qword ptr [rbp - 0x50]
    r15 = t78;

    // 0x1429a974b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4228;

    // 0x1429a9752: mov r10, rdx
    r10 = v6646;

    // 0x1429a9755: xor r10, r8
    r10 = v6644;

    // 0x1429a975c: mov rcx, r10
    rcx = v6657;

    // 0x1429a9763: mov r11, r10
    r11 = v6657;

    // 0x1429a976d: add r15, rax
    r15 = v6640;

    // 0x1429a9781: mov r10, rdx
    r10 = v6646;

    // 0x1429a9784: xor r10, r8
    r10 = v6705;

    // 0x1429a978b: mov rcx, r10
    rcx = v6716;

    // 0x1429a9792: mov rax, r10
    rax = v6716;

    // 0x1429a97bd: mov r11, rdx
    r11 = v6646;

    // 0x1429a97c0: xor r11, r10
    r11 = v6772;

    // 0x1429a97c7: mov rcx, r11
    rcx = v6783;

    // 0x1429a97ce: mov r13, r11
    r13 = v6783;

    // 0x1429a97f9: xor rdx, r10
    rdx = v6839;

    // 0x1429a9800: mov rcx, rdx
    rcx = v6848;

    // 0x1429a9807: mov r11, rdx
    r11 = v6848;

    // 0x1429a982b: mov r10, qword ptr [rbp - 0x78]
    r10 = v4337;

    // 0x1429a9832: mov r8, qword ptr [rbp - 0x10]
    r8 = v2852;

    // 0x1429a983d: mov rcx, r15
    rcx = v6686;

    // 0x1429a9840: neg rcx
    rcx = t79;

    // 0x1429a9843: mov r13, rcx
    r13 = v6937;

    // 0x1429a985a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6245;

    // 0x1429a9879: or eax, dword ptr [rbp - 0x38]
    rax = t40;

    // 0x1429a9883: sub rcx, r13
    rcx = v6937;

    // 0x1429a9890: add r11, rcx
    r11 = t80;

    // 0x1429a9897: sub rcx, r11
    rcx = v7026;

    // 0x1429a98a4: add rdx, rcx
    rdx = t81;

    // 0x1429a98b1: mov rax, qword ptr [rbp - 0x90]
    rax = v4919;

    // 0x1429a98b8: xor rax, rsi
    rax = v7066;

    // 0x1429a98bf: mov rcx, rax
    rcx = v7077;

    // 0x1429a98c6: mov r8, rax
    r8 = v7077;

    // 0x1429a98de: mov rax, r12
    rax = v6281;

    // 0x1429a98f1: sub r8, r15
    r8 = t82;

    // 0x1429a98f4: sub r8, r13
    r8 = v7152;

    // 0x1429a98f7: sub r8, r11
    r8 = v7160;

    // 0x1429a98fa: sub r8, rdx
    r8 = v7168;

    // 0x1429a9907: mov r10, rbx
    r10 = v6986;

    // 0x1429a9911: mov rcx, r10
    rcx = v7195;

    // 0x1429a9918: mov r9, r10
    r9 = v7195;

    // 0x1429a992c: add rdi, r8
    rdi = t83;

    // 0x1429a9940: mov r10, rbx
    r10 = v6986;

    // 0x1429a994a: mov rcx, r10
    rcx = v7256;

    // 0x1429a9951: mov r8, r10
    r8 = v7256;

    // 0x1429a9962: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5257;

    // 0x1429a9991: mov rax, rbx
    rax = v6986;

    // 0x1429a9994: mov r9, rbx
    r9 = v6986;

    // 0x1429a999e: mov rcx, r9
    rcx = v7359;

    // 0x1429a99a5: mov r10, r9
    r10 = v7359;

    // 0x1429a99d7: mov r10, rbx
    r10 = v6986;

    // 0x1429a99e8: mov rcx, r10
    rcx = v7447;

    // 0x1429a99ef: mov r12, r10
    r12 = v7447;

    // 0x1429a9a29: mov rcx, rax
    rcx = v7529;

    // 0x1429a9a30: mov r10, rax
    r10 = v7529;

    // 0x1429a9a44: sub r10, r15
    r10 = t84;

    // 0x1429a9a47: sub r10, r13
    r10 = v7576;

    // 0x1429a9a4a: sub r10, r11
    r10 = v7584;

    // 0x1429a9a4d: sub r10, rdx
    r10 = v7592;

    // 0x1429a9a50: sub r10, rdi
    r10 = v7600;

    // 0x1429a9a5d: add rcx, r10
    rcx = t85;

    // 0x1429a9a6e: add r15, qword ptr [rbp - 0x110]
    r15 = t86;

    // 0x1429a9a75: add r15, r13
    r15 = v7651;

    // 0x1429a9a78: add r15, r11
    r15 = v7659;

    // 0x1429a9a7b: add r15, rdx
    r15 = v7667;

    // 0x1429a9a7e: add r15, rdi
    r15 = v7675;

    // 0x1429a9a8f: add r15, rax
    r15 = t87;

    // 0x1429a9a92: add r15, rcx
    r15 = v7697;

    // 0x1429a9aa6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3197;

    // 0x1429a9abd: mov rdx, r10
    rdx = v7745;

    // 0x1429a9ad0: mov rsi, rdi
    rsi = v7726;

    // 0x1429a9b03: mov rax, qword ptr [rbp - 0x40]
    rax = v3171;

    // 0x1429a9b07: sub r10, rax
    r10 = t88;

    // 0x1429a9b0a: add r10, rsi
    r10 = t89;

    // 0x1429a9b0d: imul r10, qword ptr [rbp - 0x50]
    r10 = t90;

    // 0x1429a9b12: lea r14, [r10 + rax]
    r14 = t91;

    // 0x1429a9b16: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4465;

    // 0x1429a9b1d: sub r8, r14
    r8 = t92;

    // 0x1429a9b25: add r14, r8
    r14 = v7873;

    // 0x1429a9b2d: mov rax, qword ptr [rbp - 0x80]
    rax = v3210;

    // 0x1429a9b31: mov ecx, eax
    rcx = t93;

    // 0x1429a9b33: and ecx, esi
    rcx = t94;

    // 0x1429a9b35: add ecx, ecx
    rcx = t95;

    // 0x1429a9b37: lea edi, [rax + rsi]
    rdi = t96;

    // 0x1429a9b3f: and edi, edx
    rdi = t97;

    // 0x1429a9b41: neg ecx
    rcx = t98;

    // 0x1429a9b43: lea r13d, [rax + rcx]
    r13 = t99;

    // 0x1429a9b47: add r13d, 0xa4ef25
    r13 = t100;

    // 0x1429a9b4e: and r13d, edx
    r13 = t101;

    // 0x1429a9b51: mov r11, rax
    r11 = v7899;

    // 0x1429a9b54: shr r11, 0x1c
    r11 = t102;

    // 0x1429a9b58: mov rcx, rax
    rcx = v7899;

    // 0x1429a9b5b: mov r15, rax
    r15 = v7899;

    // 0x1429a9b5e: shr rcx, 0x1b
    rcx = t103;

    // 0x1429a9b62: and ecx, 0x666b5e
    rcx = t104;

    // 0x1429a9b6c: setb bl
    rbx = t105;

    // 0x1429a9b75: seta r9b
    r9 = t106;

    // 0x1429a9b79: add r11d, ebx
    r11 = t107;

    // 0x1429a9b81: lea edi, [r11 + rsi]
    rdi = t108;

    // 0x1429a9b85: mov r12d, edi
    r12 = t108;

    // 0x1429a9b88: and r12d, edx
    r12 = t109;

    // 0x1429a9b8b: sub edi, ecx
    rdi = t110;

    // 0x1429a9b8d: sub edi, r9d
    rdi = t111;

    // 0x1429a9b90: mov eax, edi
    rax = t111;

    // 0x1429a9b92: and eax, edx
    rax = t112;

    // 0x1429a9b94: shl rdi, 0x1c
    rdi = t113;

    // 0x1429a9b98: or rdi, r13
    rdi = t114;

    // 0x1429a9b9b: mov rdx, r15
    rdx = v7974;

    // 0x1429a9b9e: mov r13, r15
    r13 = v7974;

    // 0x1429a9ba1: shr r13, 0x38
    r13 = t115;

    // 0x1429a9ba5: shr rdx, 0x37
    rdx = t116;

    // 0x1429a9ba9: and dl, 0xe7
    rdx = t117;

    // 0x1429a9bb3: sete r11b
    r11 = t118;

    // 0x1429a9bb7: and bl, r11b
    rbx = t119;

    // 0x1429a9bbd: setb r11b
    r11 = t120;

    // 0x1429a9bc1: or r11b, bl
    r11 = t121;

    // 0x1429a9bc7: seta al
    rax = t122;

    // 0x1429a9bca: or ecx, r9d
    rcx = t123;

    // 0x1429a9bcd: sete cl
    rcx = t124;

    // 0x1429a9bd0: and r9b, cl
    r9 = t125;

    // 0x1429a9bd3: or r9b, al
    r9 = t126;

    // 0x1429a9bd6: add r9b, dl
    r9 = t127;

    // 0x1429a9bd9: mov r15, qword ptr [rbp - 0x78]
    r15 = v4337;

    // 0x1429a9be5: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4588;

    // 0x1429a9bec: mov eax, edx
    rax = t54;

    // 0x1429a9bee: shl eax, cl
    rax = t128;

    // 0x1429a9bf0: add r11b, r13b
    r11 = t129;

    // 0x1429a9bf3: sub r11b, r9b
    r11 = t130;

    // 0x1429a9bf6: xor eax, edx
    rax = t131;

    // 0x1429a9c01: mov edx, eax
    rdx = t131;

    // 0x1429a9c03: shr edx, cl
    rdx = t132;

    // 0x1429a9c05: xor edx, eax
    rdx = t133;

    // 0x1429a9c0a: mov rbx, r15
    rbx = v8191;

    // 0x1429a9c13: mov esi, edx
    rsi = t133;

    // 0x1429a9c15: shl esi, cl
    rsi = t134;

    // 0x1429a9c21: and rax, rdi
    rax = t135;

    // 0x1429a9c24: xor esi, edx
    rsi = t136;

    // 0x1429a9c26: add r11b, 0x73
    r11 = t137;

    // 0x1429a9c2a: movzx ecx, r11b
    rcx = t138;

    // 0x1429a9c2e: shl rcx, 0x38
    rcx = t139;

    // 0x1429a9c32: rol esi, 0x1d
    rsi = t140;

    // 0x1429a9c35: or rax, rcx
    rax = t141;

    // 0x1429a9c42: imul rdi, rsi
    rdi = t142;

    // 0x1429a9c50: imul r9, qword ptr [rbp - 0x40]
    r9 = t143;

    // 0x1429a9c55: add r8, r10
    r8 = v7869;

    // 0x1429a9c58: sub r9, r8
    r9 = t144;

    // 0x1429a9c5b: mov rdx, rax
    rdx = v8346;

    // 0x1429a9c5e: sub rdx, r14
    rdx = t145;

    // 0x1429a9c61: mov r10, qword ptr [rbp - 0x58]
    r10 = v7008;

    // 0x1429a9c69: sub rdi, r14
    rdi = t146;

    // 0x1429a9c74: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6973;

    // 0x1429a9c7b: sub rsi, r14
    rsi = t147;

    // 0x1429a9c7e: lea rcx, [r14 + rdx]
    rcx = v7889;

    // 0x1429a9c82: sub rdi, rdx
    rdi = v8397;

    // 0x1429a9c85: sub rsi, rdx
    rsi = v8431;

    // 0x1429a9c88: sub r9, rdx
    r9 = v8373;

    // 0x1429a9c8b: mov r8, qword ptr [rbp - 0x10]
    r8 = v7135;

    // 0x1429a9c93: add rcx, rdi
    rcx = v8439;

    // 0x1429a9c96: sub rsi, rdi
    rsi = v8449;

    // 0x1429a9c99: mov rdx, r9
    rdx = v8457;

    // 0x1429a9c9c: sub rdx, rdi
    rdx = v8487;

    // 0x1429a9c9f: mov r12, qword ptr [rbp - 0x48]
    r12 = v7298;

    // 0x1429a9ca7: add rcx, rsi
    rcx = v8471;

    // 0x1429a9caa: sub rdx, rsi
    rdx = v8489;

    // 0x1429a9cad: mov r15, qword ptr [rbp - 0x88]
    r15 = v7633;

    // 0x1429a9cb8: add rdx, rcx
    rdx = v8503;

    // 0x1429a9cbf: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5213;

    // 0x1429a9ccd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3184;

    // 0x1429a9cd4: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3291;

    // 0x1429a9cdb: sub rdx, rsi
    rdx = t148;

    // 0x1429a9cee: or rcx, r15
    rcx = v8581;

    // 0x1429a9cf1: imul rdx, rcx
    rdx = v8557;

    // 0x1429a9cf5: add rdx, rsi
    rdx = t149;

    // 0x1429a9cff: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3197;

    // 0x1429a9d1b: imul rsi, rcx
    rsi = v8633;

    // 0x1429a9d2a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3977;

    // 0x1429a9d2e: xor cl, 1
    rcx = t150;

    // 0x1429a9d31: movzx edx, cl
    rdx = t151;

    // 0x1429a9d3a: and ecx, edx
    rcx = t152;

    // 0x1429a9d3c: or r12, r8
    r12 = v8465;

    // 0x1429a9d3f: mov r9, r8
    r9 = v8465;

    // 0x1429a9d42: mov rdx, r12
    rdx = v8694;

    // 0x1429a9d45: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2822;

    // 0x1429a9d4c: or rdx, rsi
    rdx = v8705;

    // 0x1429a9d4f: or rdx, rcx
    rdx = t153;

    // 0x1429a9d52: or rdx, r15
    rdx = v8714;

    // 0x1429a9d55: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3210;

    // 0x1429a9d59: sub rcx, rax
    rcx = t154;

    // 0x1429a9d5c: imul rcx, rdx
    rcx = t155;

    // 0x1429a9d60: add rcx, rax
    rcx = t156;

    // 0x1429a9d67: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3252;

    // 0x1429a9d7f: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3239;

    // 0x1429a9d99: mov rdi, rdx
    rdi = v8793;

    // 0x1429a9d9e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2918;

    // 0x1429a9dae: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5233;

    // 0x1429a9dc7: mov rax, rdx
    rax = v8839;

    // 0x1429a9dca: or rax, qword ptr [rbp - 0x30]
    rax = v6917;

    // 0x1429a9dce: or rax, r10
    rax = v8391;

    // 0x1429a9dd1: or rax, r15
    rax = v8519;

    // 0x1429a9ddb: add rdx, rdi
    rdx = v8880;

    // 0x1429a9dde: add rax, qword ptr [rbp - 0x1b0]
    rax = v3098;

    // 0x1429a9df4: mov rdx, r10
    rdx = v8391;

    // 0x1429a9df7: or rdx, r9
    rdx = v8701;

    // 0x1429a9dfe: mov r11, qword ptr [rbp - 0x20]
    r11 = v6540;

    // 0x1429a9e02: or r11, qword ptr [rbp - 0x50]
    r11 = v3913;

    // 0x1429a9e14: and ecx, r11d
    rcx = t157;

    // 0x1429a9e17: and ecx, 1
    rcx = t158;

    // 0x1429a9e1a: or rcx, rdx
    rcx = v8989;

    // 0x1429a9e2b: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3265;

    // 0x1429a9e32: imul rsi, rbx
    rsi = t159;

    // 0x1429a9e36: imul rcx, rbx
    rcx = t160;

    // 0x1429a9e48: imul r13, rcx
    r13 = t161;

    // 0x1429a9e4c: add r13, rsi
    r13 = t162;

    // 0x1429a9e4f: imul r8, rbx
    r8 = t163;

    // 0x1429a9e53: mov r10, qword ptr [rbp - 0x60]
    r10 = v6973;

    // 0x1429a9e57: mov rsi, r10
    rsi = v9037;

    // 0x1429a9e99: imul rcx, rsi
    rcx = t164;

    // 0x1429a9e9d: add r10, r8
    r10 = t165;

    // 0x1429a9ea4: add r10, rax
    r10 = t166;

    // 0x1429a9eb1: imul r8, rbx
    r8 = t167;

    // 0x1429a9eb5: add r10, rcx
    r10 = t168;

    // 0x1429a9eb8: add r8, rcx
    r8 = t169;

    // 0x1429a9ebb: mov r9, qword ptr [rbp - 0x48]
    r9 = v7298;

    // 0x1429a9ec3: add r13, r10
    r13 = v9025;

    // 0x1429a9ec6: sub r8, r10
    r8 = v9169;

    // 0x1429a9ecd: add r8, r13
    r8 = v9183;

    // 0x1429a9ede: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3278;

    // 0x1429a9ee5: sub rax, r14
    rax = v9213;

    // 0x1429a9ef5: mov r13, qword ptr [rbp - 0x58]
    r13 = v7008;

    // 0x1429a9f07: sub rcx, rdx
    rcx = v9246;

    // 0x1429a9f13: add rax, rcx
    rax = v9256;

    // 0x1429a9f16: add rcx, rdx
    rcx = v9242;

    // 0x1429a9f20: mov rdi, qword ptr [rbp - 0x180]
    rdi = v5399;

    // 0x1429a9f2a: sub rdi, rcx
    rdi = v9282;

    // 0x1429a9f2d: sub rdi, r14
    rdi = v9289;

    // 0x1429a9f45: sub r14, rcx
    r14 = v9317;

    // 0x1429a9f4c: add rax, rdi
    rax = v9329;

    // 0x1429a9f4f: sub r14, rdi
    r14 = v9321;

    // 0x1429a9f56: mov rbx, r15
    rbx = v8519;

    // 0x1429a9f59: add r14, rax
    r14 = v9333;

    // 0x1429a9f66: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3304;

    // 0x1429a9f6d: mov rdi, r15
    rdi = v9365;

    // 0x1429a9f70: imul rdi, rcx
    rdi = t170;

    // 0x1429a9f74: imul r11, r15
    r11 = t171;

    // 0x1429a9f7c: imul rax, r11
    rax = t172;

    // 0x1429a9f80: mov rdx, r11
    rdx = v9373;

    // 0x1429a9f8d: imul rdx, r9
    rdx = t173;

    // 0x1429a9f91: add rdx, rdi
    rdx = t174;

    // 0x1429a9f94: and rsi, r15
    rsi = t175;

    // 0x1429a9f97: sub rsi, r15
    rsi = t176;

    // 0x1429a9f9e: add rsi, rdi
    rsi = t177;

    // 0x1429a9fa1: imul rsi, rcx
    rsi = t178;

    // 0x1429a9fa5: mov rcx, r15
    rcx = v9365;

    // 0x1429a9fa8: imul rcx, r9
    rcx = t179;

    // 0x1429a9fac: add rsi, rax
    rsi = t180;

    // 0x1429a9faf: add rcx, rax
    rcx = t181;

    // 0x1429a9fb2: mov r11, qword ptr [rbp - 0x30]
    r11 = v6917;

    // 0x1429a9fba: add rdx, rsi
    rdx = v9391;

    // 0x1429a9fbd: sub rcx, rsi
    rcx = v9442;

    // 0x1429a9fc0: or r12, r13
    r12 = v9240;

    // 0x1429a9fc3: or r12, rbx
    r12 = v9353;

    // 0x1429a9fca: add rcx, rdx
    rcx = v9456;

    // 0x1429a9fcd: mov r9, rcx
    r9 = v9490;

    // 0x1429a9fd0: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3010;

    // 0x1429a9fd7: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3330;

    // 0x1429a9feb: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3317;

    // 0x1429aa005: mov r10, rax
    r10 = v9534;

    // 0x1429aa008: mov eax, dword ptr [rbp - 0x38]
    rax = t151;

    // 0x1429aa00b: and al, byte ptr [rbp - 0x28]
    rax = t182;

    // 0x1429aa00e: or al, byte ptr [rbp - 0x108]
    rax = t183;

    // 0x1429aa01a: and dl, al
    rdx = t184;

    // 0x1429aa01c: movzx eax, dl
    rax = t185;

    // 0x1429aa01f: or rax, qword ptr [rbp - 0xb0]
    rax = v9571;

    // 0x1429aa026: or rax, rbx
    rax = v9573;

    // 0x1429aa029: imul r10, rax
    r10 = t186;

    // 0x1429aa02d: mul rcx
    rax = t187;
    rdx = t188;

    // 0x1429aa030: or rdx, r10
    rdx = t189;

    // 0x1429aa033: add rax, rsi
    rax = t190;

    // 0x1429aa036: adc rdx, rdi
    rdx = t191;

    // 0x1429aa039: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5908;

    // 0x1429aa040: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6042;

    // 0x1429aa047: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6266;

    // 0x1429aa05c: add rcx, rax
    rcx = t192;

    // 0x1429aa069: adc rsi, rdx
    rsi = t193;

    // 0x1429aa06c: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3343;

    // 0x1429aa073: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4083;

    // 0x1429aa07a: sub rdx, r10
    rdx = v9656;

    // 0x1429aa07f: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3890;

    // 0x1429aa086: or rdi, qword ptr [rbp - 0x1c0]
    rdi = t194;

    // 0x1429aa08d: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x1429aa094: mov r15, qword ptr [rbp - 0x90]
    r15 = v7705;

    // 0x1429aa09f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8525;

    // 0x1429aa0a8: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8594;

    // 0x1429aa0b4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8645;

    // 0x1429aa0bd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8742;

    // 0x1429aa0c6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8897;

    // 0x1429aa0d2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8916;

    // 0x1429aa106: setne al
    rax = t195;

    // 0x1429aa109: or rax, r11
    rax = v9832;

    // 0x1429aa10c: mov rcx, rdx
    rcx = v9660;

    // 0x1429aa10f: imul rax, rdx
    rax = t196;

    // 0x1429aa113: mov rdx, r10
    rdx = v9658;

    // 0x1429aa116: add rdx, rax
    rdx = v9843;

    // 0x1429aa119: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4465;

    // 0x1429aa120: sub rsi, rdx
    rsi = t197;

    // 0x1429aa127: add rax, rsi
    rax = v9843;

    // 0x1429aa12a: sub rcx, rax
    rcx = t198;

    // 0x1429aa12d: mov rax, rcx
    rax = v9879;

    // 0x1429aa130: mov r8, qword ptr [rbp - 0x10]
    r8 = v7135;

    // 0x1429aa138: add rdx, rax
    rdx = v9849;

    // 0x1429aa13b: sub rcx, rax
    rcx = v9879;

    // 0x1429aa13e: mov rax, qword ptr [rbp - 0x98]
    rax = v6986;

    // 0x1429aa145: sub rax, rdx
    rax = t199;

    // 0x1429aa148: sub rax, rsi
    rax = v9913;

    // 0x1429aa14b: add rdx, rsi
    rdx = v9895;

    // 0x1429aa14e: mov r9, qword ptr [rbp - 0x48]
    r9 = v7298;

    // 0x1429aa156: sub rcx, rax
    rcx = v9903;

    // 0x1429aa159: add rdx, rax
    rdx = v9929;

    // 0x1429aa160: add rdx, rcx
    rdx = v9951;

    // 0x1429aa16b: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6334;

    // 0x1429aa179: mov rax, qword ptr [rbp - 0x158]
    rax = v6421;

    // 0x1429aa180: or rax, r11
    rax = v9991;

    // 0x1429aa183: mov r10, r11
    r10 = v9450;

    // 0x1429aa193: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3158;

    // 0x1429aa19d: imul rdx, rax
    rdx = v10013;

    // 0x1429aa1a1: mov rsi, rdx
    rsi = v10021;

    // 0x1429aa1d2: add rcx, rdx
    rcx = v10057;

    // 0x1429aa1f6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6540;

    // 0x1429aa216: add rcx, rdx
    rcx = v10121;

    // 0x1429aa219: imul rcx, qword ptr [rbp - 0x50]
    rcx = t200;

    // 0x1429aa21e: sub rdx, rcx
    rdx = t201;

    // 0x1429aa225: sub rdx, r10
    rdx = v10135;

    // 0x1429aa232: add rsi, rdx
    rsi = t202;

    // 0x1429aa239: sub rdx, rsi
    rdx = v10147;

    // 0x1429aa246: add rdi, rdx
    rdi = t203;

    // 0x1429aa249: add rdi, 0x96f49
    rdi = t204;

    // 0x1429aa254: sub rdx, rdi
    rdx = v10169;

    // 0x1429aa261: add r8, rdx
    r8 = t205;

    // 0x1429aa268: sub rdx, r8
    rdx = v10199;

    // 0x1429aa275: add r9, rdx
    r9 = t206;

    // 0x1429aa27c: add rax, qword ptr [rbp - 0xe8]
    rax = v3226;

    // 0x1429aa283: add rax, rcx
    rax = t207;

    // 0x1429aa286: add rax, r10
    rax = v10251;

    // 0x1429aa289: add rax, rsi
    rax = v10259;

    // 0x1429aa28c: add rax, rdi
    rax = v10267;

    // 0x1429aa28f: add rax, r8
    rax = v10275;

    // 0x1429aa292: add rax, r9
    rax = v10283;

    // 0x1429aa29f: add rcx, rax
    rcx = t208;

    // 0x1429aa2a2: add rcx, r15
    rcx = t209;

    // 0x1429aa2ac: pop rbp
    rbp = v2057;

    // 0x141319800: mov rbp, rsp
    rbp = v10330;

    // 0x14131980a: mov rax, qword ptr [r12]
    rax = v9686;

    // 0x141319815: mov rax, qword ptr [r12 + 8]
    rax = v9699;

    // 0x14131981e: mov rax, qword ptr [r12 + 0x48]
    rax = v9725;

    // 0x14131982a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141319832: mov r9, qword ptr [r12 + 0x198]
    r9 = v10069;

    // 0x141319851: mov rax, rdx
    rax = v10406;

    // 0x141319854: mov r15, rdx
    r15 = v10406;

    // 0x141319893: mov rax, rdi
    rax = v10480;

    // 0x1413198bb: mov rdx, r9
    rdx = v10393;

    // 0x1413198cd: mov rbx, rax
    rbx = v10539;

    // 0x1413198d7: add rcx, rsi
    rcx = v10558;

    // 0x1413198da: mov rax, qword ptr [r12 + 0x50]
    rax = v9738;

    // 0x1413198ef: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1413198fb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14131990a: mov rsi, qword ptr [r12 + 0xd8]
    rsi = v9751;

    // 0x141319919: mov rsi, qword ptr [r12 + 0xe0]
    rsi = v9764;

    // 0x141319928: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v9203;

    // 0x141319937: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v9355;

    // 0x141319943: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141319952: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14131995e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14131996d: mov rsi, qword ptr [r12 + 0x150]
    rsi = v9498;

    // 0x141319979: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141319988: mov rsi, qword ptr [r12 + 0x170]
    rsi = v9963;

    // 0x141319997: mov r10, qword ptr [r12 + 0x30]
    r10 = v9712;

    // 0x1413199b7: mov rdi, r15
    rdi = v10416;

    // 0x1413199d1: add rcx, r9
    rcx = v10801;

    // 0x141319a07: mov rdi, r8
    rdi = v10391;

    // 0x141319a50: add r10, rdi
    r10 = t210;

    // 0x141319a6c: mov r13, r10
    r13 = v10966;

    // 0x141319a94: imul r10, r9
    r10 = v10886;

    // 0x141319aa8: imul r10, rsi
    r10 = t211;

    // 0x141319aeb: mov rbx, r11
    rbx = v10512;

    // 0x141319af2: imul rcx, r11
    rcx = v11091;

    // 0x141319b1d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10480;

    // 0x141319b35: sub rdi, r10
    rdi = v11178;

    // 0x141319b48: add rcx, r10
    rcx = v11204;

    // 0x141319b53: add rcx, r9
    rcx = v11212;

    // 0x141319b84: imul rdi, rbx
    rdi = v11273;

    // 0x141319bc8: sub r11, rbx
    r11 = v11345;

    // 0x141319bdb: add rdi, rbx
    rdi = v11375;

    // 0x141319bef: add r9, r10
    r9 = v11401;

    // 0x141319c0d: mov rax, qword ptr [rbp - 0x10]
    rax = v10406;

    // 0x141319c11: mov rdi, rax
    rdi = v11435;

    // 0x141319c24: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10539;

    // 0x141319c2f: add rcx, r9
    rcx = v11463;

    // 0x141319c4e: mov rcx, rax
    rcx = v11435;

    // 0x141319c68: add r9, rdi
    r9 = v11516;

    // 0x141319c78: mov rcx, rax
    rcx = v11435;

    // 0x141319c92: add r11, rdi
    r11 = v11565;

    // 0x141319ca2: mov rcx, rax
    rcx = v11435;

    // 0x141319cbc: add r14, rdi
    r14 = v11614;

    // 0x141319cd0: mov rcx, rax
    rcx = v11435;

    // 0x141319cea: add r15, rdi
    r15 = v11674;

    // 0x141319cfa: mov rcx, rax
    rcx = v11435;

    // 0x141319d14: add r13, rdi
    r13 = v11723;

    // 0x141319d21: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10589;

    // 0x141319d25: mov rbx, rdx
    rbx = v11741;

    // 0x141319d28: xor rbx, r10
    rbx = t212;

    // 0x141319d2b: imul rbx, r10
    rbx = t213;

    // 0x141319d2f: mov rcx, rbx
    rcx = v11752;

    // 0x141319d32: shr rcx, 0x3c
    rcx = t214;

    // 0x141319d36: mov rdi, rbx
    rdi = v11752;

    // 0x141319d39: shr rdi, 0x20
    rdi = t215;

    // 0x141319d3d: shr rdi, cl
    rdi = t216;

    // 0x141319d51: mov rax, rdx
    rax = v11741;

    // 0x141319d54: xor rax, r12
    rax = t217;

    // 0x141319d57: imul rax, r12
    rax = t218;

    // 0x141319d5b: mov rcx, rax
    rcx = v11803;

    // 0x141319d5e: shr rcx, 0x3c
    rcx = t219;

    // 0x141319d62: mov rsi, rax
    rsi = v11803;

    // 0x141319d65: shr rsi, 0x20
    rsi = t220;

    // 0x141319d69: shr rsi, cl
    rsi = t221;

    // 0x141319d6c: xor rdi, rbx
    rdi = t222;

    // 0x141319d6f: imul rdi, r10
    rdi = t223;

    // 0x141319d73: xor rsi, rax
    rsi = t224;

    // 0x141319d76: imul rsi, r12
    rsi = t225;

    // 0x141319d7a: xor rsi, rdi
    rsi = t226;

    // 0x141319d87: xor rax, rsi
    rax = t227;

    // 0x141319d94: mov r10, rdx
    r10 = v11741;

    // 0x141319d97: xor r10, rsi
    r10 = t228;

    // 0x141319d9a: imul r10, rsi
    r10 = t229;

    // 0x141319d9e: mov rcx, r10
    rcx = v11881;

    // 0x141319da1: shr rcx, 0x3c
    rcx = t230;

    // 0x141319da5: mov rbx, r10
    rbx = v11881;

    // 0x141319da8: shr rbx, 0x20
    rbx = t231;

    // 0x141319dac: shr rbx, cl
    rbx = t232;

    // 0x141319daf: xor rbx, r10
    rbx = t233;

    // 0x141319db2: imul rbx, rsi
    rbx = t234;

    // 0x141319db6: xor rbx, rdi
    rbx = t235;

    // 0x141319dc3: xor rcx, rbx
    rcx = t236;

    // 0x141319dc8: or rcx, rax
    rcx = t237;

    // 0x141319dcb: sete bl
    rbx = t238;

    // 0x141319dd8: xor rdx, rax
    rdx = t239;

    // 0x141319ddb: imul rdx, rax
    rdx = t240;

    // 0x141319ddf: mov rcx, rdx
    rcx = v11962;

    // 0x141319de2: shr rcx, 0x3c
    rcx = t241;

    // 0x141319de6: mov r10, rdx
    r10 = v11962;

    // 0x141319de9: shr r10, 0x20
    r10 = t242;

    // 0x141319ded: shr r10, cl
    r10 = t243;

    // 0x141319df0: xor r10, rdx
    r10 = t244;

    // 0x141319df3: imul r10, rax
    r10 = t245;

    // 0x141319df7: xor r10, rdi
    r10 = t246;

    // 0x141319e49: sete r12b
    r12 = t247;

    // 0x141319e4d: and r12d, ebx
    r12 = t248;

    // 0x141319e7d: mov r15, qword ptr [rbp - 0x58]
    r15 = v10524;

    // 0x141319e84: mov r9, qword ptr [rbp - 0x10]
    r9 = v10406;

    // 0x141319e88: mov rcx, r9
    rcx = v12111;

    // 0x141319e9b: mov r10, qword ptr [rbp - 0x20]
    r10 = v10539;

    // 0x141319ea3: mov rdx, r8
    rdx = v10391;

    // 0x141319ea9: add rax, rsi
    rax = v12141;

    // 0x141319ece: mov rcx, r9
    rcx = v12111;

    // 0x141319ed1: mov r8, r9
    r8 = v12111;

    // 0x141319ef2: add rax, rsi
    rax = v12207;

    // 0x141319f17: mov rcx, r8
    rcx = v12183;

    // 0x141319f31: add r9, rax
    r9 = v12282;

    // 0x141319f34: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10589;

    // 0x141319f38: mov r13, qword ptr [rbp - 0x40]
    r13 = v10924;

    // 0x141319f3c: lea r14, [rsi + r13]
    r14 = t249;

    // 0x141319f51: xor rsi, rax
    rsi = t250;

    // 0x141319f54: imul rsi, rax
    rsi = t251;

    // 0x141319f58: mov rcx, rsi
    rcx = v12324;

    // 0x141319f5b: shr rcx, 0x3c
    rcx = t252;

    // 0x141319f5f: mov rdx, rsi
    rdx = v12324;

    // 0x141319f62: shr rdx, 0x20
    rdx = t253;

    // 0x141319f66: shr rdx, cl
    rdx = t254;

    // 0x141319f77: xor rdx, rsi
    rdx = t255;

    // 0x141319f7a: imul rdx, rax
    rdx = t256;

    // 0x141319f7e: xor rdx, rdi
    rdx = t257;

    // 0x141319f81: mov r10, rdx
    r10 = v12368;

    // 0x141319f92: mov rdi, r11
    rdi = v12355;

    // 0x141319f95: xor rdi, rdx
    rdi = v12388;

    // 0x141319f9c: mov rcx, rdi
    rcx = v12399;

    // 0x141319fa3: mov rsi, rdi
    rsi = v12399;

    // 0x141319fb7: mov r8, r11
    r8 = v12355;

    // 0x141319fba: xor r8, rax
    r8 = v12428;

    // 0x141319fc1: mov rcx, r8
    rcx = v12439;

    // 0x141319fc8: mov r9, r8
    r9 = v12439;

    // 0x141319fe7: mov rcx, r12
    rcx = v12074;

    // 0x141319fea: imul rcx, r14
    rcx = t258;

    // 0x141319ff5: mov rax, r13
    rax = v12300;

    // 0x141319ff8: sub rax, rcx
    rax = t259;

    // 0x141319fff: add rbx, rax
    rbx = v12520;

    // 0x14131a013: add r8, r10
    r8 = t260;

    // 0x14131a016: imul r8, r12
    r8 = t261;

    // 0x14131a01d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10512;

    // 0x14131a031: sub rdi, r8
    rdi = t262;

    // 0x14131a034: imul rdi, rax
    rdi = v12596;

    // 0x14131a056: mov r9, r11
    r9 = v12355;

    // 0x14131a059: xor r9, rdx
    r9 = v12628;

    // 0x14131a060: mov rcx, r9
    rcx = v12639;

    // 0x14131a067: mov r10, r9
    r10 = v12639;

    // 0x14131a09c: mov r9, r11
    r9 = v12355;

    // 0x14131a0a6: xor r9, rdx
    r9 = v12708;

    // 0x14131a0ad: mov rcx, r9
    rcx = v12730;

    // 0x14131a0b4: mov r10, r9
    r10 = v12730;

    // 0x14131a0c5: mov rdx, rbx
    rdx = v12574;

    // 0x14131a0eb: mov r10, rcx
    r10 = v12806;

    // 0x14131a0ff: mov rdx, r11
    rdx = v12355;

    // 0x14131a102: xor rdx, rax
    rdx = v12826;

    // 0x14131a109: mov rcx, rdx
    rcx = v12837;

    // 0x14131a110: mov r9, rdx
    r9 = v12837;

    // 0x14131a12b: add rdi, r8
    rdi = t263;

    // 0x14131a12e: mov rax, r9
    rax = v12877;

    // 0x14131a131: sub rax, rdi
    rax = t264;

    // 0x14131a13e: add rsi, rax
    rsi = t265;

    // 0x14131a14b: mov r9, qword ptr [rbp - 0x28]
    r9 = v10365;

    // 0x14131a14f: mov r8, r9
    r8 = v12925;

    // 0x14131a152: xor r8, rax
    r8 = t266;

    // 0x14131a155: imul r8, rax
    r8 = t267;

    // 0x14131a159: mov rcx, r8
    rcx = v12936;

    // 0x14131a15c: shr rcx, 0x3c
    rcx = t268;

    // 0x14131a160: mov rdx, r8
    rdx = v12936;

    // 0x14131a163: shr rdx, 0x20
    rdx = t269;

    // 0x14131a167: shr rdx, cl
    rdx = t270;

    // 0x14131a16e: add rsi, rdi
    rsi = v12895;

    // 0x14131a171: xor rdx, r8
    rdx = t271;

    // 0x14131a174: imul rdx, rax
    rdx = t272;

    // 0x14131a182: mov r8, r9
    r8 = v12925;

    // 0x14131a185: xor r8, rdi
    r8 = t273;

    // 0x14131a188: imul r8, rdi
    r8 = t274;

    // 0x14131a18c: mov rcx, r8
    rcx = v12999;

    // 0x14131a18f: shr rcx, 0x3c
    rcx = t275;

    // 0x14131a193: mov rax, r8
    rax = v12999;

    // 0x14131a196: shr rax, 0x20
    rax = t276;

    // 0x14131a19a: shr rax, cl
    rax = t277;

    // 0x14131a19d: xor rax, r8
    rax = t278;

    // 0x14131a1a0: imul rax, rdi
    rax = t279;

    // 0x14131a1a4: xor rdx, rax
    rdx = t280;

    // 0x14131a1b1: mov r11, r9
    r11 = v12925;

    // 0x14131a1b4: xor r9, r8
    r9 = t281;

    // 0x14131a1b7: imul r9, r8
    r9 = t282;

    // 0x14131a1bb: mov rcx, r9
    rcx = v13057;

    // 0x14131a1be: shr rcx, 0x3c
    rcx = t283;

    // 0x14131a1c2: mov rdi, r9
    rdi = v13057;

    // 0x14131a1c5: shr rdi, 0x20
    rdi = t284;

    // 0x14131a1c9: shr rdi, cl
    rdi = t285;

    // 0x14131a1d6: xor rcx, rdx
    rcx = t286;

    // 0x14131a1d9: mov r10, rcx
    r10 = v13088;

    // 0x14131a1e3: xor rdi, r9
    rdi = t287;

    // 0x14131a1e6: imul rdi, r8
    rdi = t288;

    // 0x14131a1ea: xor rdi, rax
    rdi = t289;

    // 0x14131a1f7: mov r8, r11
    r8 = v13048;

    // 0x14131a1fa: mov r13, r11
    r13 = v13048;

    // 0x14131a1fd: xor r8, rdx
    r8 = t290;

    // 0x14131a200: imul r8, rdx
    r8 = t291;

    // 0x14131a204: mov rcx, r8
    rcx = v13139;

    // 0x14131a207: shr rcx, 0x3c
    rcx = t292;

    // 0x14131a20b: mov r9, r8
    r9 = v13139;

    // 0x14131a20e: shr r9, 0x20
    r9 = t293;

    // 0x14131a212: shr r9, cl
    r9 = t294;

    // 0x14131a21f: xor rcx, rdi
    rcx = t295;

    // 0x14131a222: mov r11, rcx
    r11 = v13170;

    // 0x14131a22c: xor r9, r8
    r9 = t296;

    // 0x14131a22f: imul r9, rdx
    r9 = t297;

    // 0x14131a233: xor r9, rax
    r9 = t298;

    // 0x14131a240: xor rcx, r9
    rcx = t299;

    // 0x14131a243: mov r8, rcx
    r8 = v13210;

    // 0x14131a24d: mov rdx, r15
    rdx = v12102;

    // 0x14131a25a: mov r12, r15
    r12 = v12102;

    // 0x14131a25d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10480;

    // 0x14131a26d: sub rdi, rsi
    rdi = t300;

    // 0x14131a27e: mov rcx, r11
    rcx = v13177;

    // 0x14131a281: or rcx, r10
    rcx = t301;

    // 0x14131a287: or rcx, r8
    rcx = t302;

    // 0x14131a28a: sete r14b
    r14 = t303;

    // 0x14131a298: mov r8, r13
    r8 = v13130;

    // 0x14131a29b: xor r8, rdx
    r8 = t304;

    // 0x14131a29e: imul r8, rdx
    r8 = t305;

    // 0x14131a2a2: mov rcx, r8
    rcx = v13321;

    // 0x14131a2a5: shr rcx, 0x3c
    rcx = t306;

    // 0x14131a2a9: mov r9, r8
    r9 = v13321;

    // 0x14131a2ac: shr r9, 0x20
    r9 = t307;

    // 0x14131a2b0: shr r9, cl
    r9 = t308;

    // 0x14131a2b3: xor r9, r8
    r9 = t309;

    // 0x14131a2b6: imul r9, rdx
    r9 = t310;

    // 0x14131a2ba: xor r9, rax
    r9 = t311;

    // 0x14131a2c4: mov rax, r9
    rax = v13361;

    // 0x14131a2c7: sub rax, rsi
    rax = t312;

    // 0x14131a2ca: sub rax, rdi
    rax = v13381;

    // 0x14131a2d7: mov r11, qword ptr [rbp - 0x88]
    r11 = v10378;

    // 0x14131a2de: mov r10, r11
    r10 = v13399;

    // 0x14131a2e8: mov rcx, r10
    rcx = v13410;

    // 0x14131a2ef: mov r9, r10
    r9 = v13410;

    // 0x14131a303: add r8, rax
    r8 = t313;

    // 0x14131a317: mov rdx, r11
    rdx = v13399;

    // 0x14131a31a: mov r15, r11
    r15 = v13399;

    // 0x14131a324: mov rcx, rdx
    rcx = v13473;

    // 0x14131a32b: mov r10, rdx
    r10 = v13473;

    // 0x14131a34a: mov r12, qword ptr [rbp - 0x50]
    r12 = v11000;

    // 0x14131a355: add r11, rsi
    r11 = v12969;

    // 0x14131a362: sub r14, r11
    r14 = t314;

    // 0x14131a38e: mov rdx, r15
    rdx = v13464;

    // 0x14131a398: mov rcx, rdx
    rcx = v13615;

    // 0x14131a39f: mov r10, rdx
    r10 = v13615;

    // 0x14131a3c0: sete r13b
    r13 = t315;

    // 0x14131a3d2: mov rdx, r15
    rdx = v13464;

    // 0x14131a3dc: mov rcx, rdx
    rcx = v13689;

    // 0x14131a3e3: mov r10, rdx
    r10 = v13689;

    // 0x14131a414: mov rdx, r15
    rdx = v13464;

    // 0x14131a41e: mov rcx, rdx
    rcx = v13763;

    // 0x14131a425: mov r10, rdx
    r10 = v13763;

    // 0x14131a439: sub r10, rsi
    r10 = t316;

    // 0x14131a43c: sub r10, rdi
    r10 = v13810;

    // 0x14131a43f: sub r10, r8
    r10 = v13818;

    // 0x14131a442: sub r10, r14
    r10 = v13826;

    // 0x14131a44f: add rax, r10
    rax = t317;

    // 0x14131a452: add r11, qword ptr [rbp - 0xa8]
    r11 = t318;

    // 0x14131a459: add r11, r14
    r11 = v13852;

    // 0x14131a466: add rdx, r11
    rdx = t319;

    // 0x14131a469: mov ecx, r13d
    rcx = t320;

    // 0x14131a46c: and cl, byte ptr [rbp - 1]
    rcx = t321;

    // 0x14131a46f: and cl, bl
    rcx = t321;

    // 0x14131a47f: add rdx, rax
    rdx = v13870;

    // 0x14131a48e: mov r9, qword ptr [rbp - 0x48]
    r9 = v10680;

    // 0x14131a492: mov rsi, r9
    rsi = v13940;

    // 0x14131a495: and rsi, rax
    rsi = t322;

    // 0x14131a498: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10654;

    // 0x14131a49c: mov r13, rdx
    r13 = v13951;

    // 0x14131a4a2: mov rdi, rdx
    rdi = v13951;

    // 0x14131a4a5: mov r11, rdx
    r11 = v13951;

    // 0x14131a4af: shr r9, 0x1a
    r9 = t323;

    // 0x14131a4b3: and r9, rax
    r9 = t324;

    // 0x14131a4be: mov r14, rsi
    r14 = v13944;

    // 0x14131a4c9: mov r8, r14
    r8 = v14011;

    // 0x14131a4d0: mov rcx, r9
    rcx = v13987;

    // 0x14131a4d7: mov r10, rcx
    r10 = v14026;

    // 0x14131a4de: add r10, rsi
    r10 = v14007;

    // 0x14131a4e1: mov r12, r10
    r12 = v14039;

    // 0x14131a4e4: add r10, r8
    r10 = v14017;

    // 0x14131a4f0: add rbx, rbx
    rbx = v14059;

    // 0x14131a4fd: add r8, r10
    r8 = v14074;

    // 0x14131a500: mov r15, r8
    r15 = v14076;

    // 0x14131a503: sub r8, rbx
    r8 = v14076;

    // 0x14131a50a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10680;

    // 0x14131a50e: shr rdx, 0x34
    rdx = t325;

    // 0x14131a536: mov rbx, rdi
    rbx = v14120;

    // 0x14131a58b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v12806;

    // 0x14131a592: mov rcx, r15
    rcx = v14329;

    // 0x14131a595: mov r12, qword ptr [rbp - 0x80]
    r12 = v12576;

    // 0x14131a599: or rcx, r12
    rcx = v14333;

    // 0x14131a5a0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10365;

    // 0x14131a5a4: sub rsi, rbx
    rsi = t326;

    // 0x14131a5a7: imul rcx, rsi
    rcx = v14355;

    // 0x14131a5b9: lea rax, [rbx + rcx]
    rax = t327;

    // 0x14131a5bd: sub rdx, rax
    rdx = t328;

    // 0x14131a5ca: add r13, rdx
    r13 = t329;

    // 0x14131a5cd: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13268;

    // 0x14131a5d8: add rcx, r13
    rcx = v14363;

    // 0x14131a5db: sub rsi, rcx
    rsi = t330;

    // 0x14131a5de: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10574;

    // 0x14131a5e5: mov rcx, rdx
    rcx = v14418;

    // 0x14131a5e8: sub rcx, rax
    rcx = t331;

    // 0x14131a5eb: sub rcx, r13
    rcx = v14422;

    // 0x14131a5ee: add r13, rax
    r13 = v14376;

    // 0x14131a5f1: mov rax, rsi
    rax = v14410;

    // 0x14131a5f4: mov r11, qword ptr [rbp - 0x30]
    r11 = v13513;

    // 0x14131a5fc: sub rcx, rax
    rcx = v14430;

    // 0x14131a5ff: sub rsi, rax
    rsi = v14410;

    // 0x14131a602: add r13, rax
    r13 = v14438;

    // 0x14131a605: mov rax, qword ptr [rbp - 0x10]
    rax = v13566;

    // 0x14131a60d: sub rsi, rcx
    rsi = v14462;

    // 0x14131a610: add r13, rcx
    r13 = v14470;

    // 0x14131a613: mov r8, qword ptr [rbp - 0x18]
    r8 = v13897;

    // 0x14131a61b: add r13, rsi
    r13 = v14492;

    // 0x14131a62f: or rax, rdi
    rax = v14396;

    // 0x14131a632: or r12, rax
    r12 = v14333;

    // 0x14131a635: or r8, r11
    r8 = v14448;

    // 0x14131a638: or r12, r8
    r12 = v14531;

    // 0x14131a63b: or r8, rax
    r8 = v14524;

    // 0x14131a65b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10378;

    // 0x14131a662: mov rcx, qword ptr [rbp - 0x118]
    rcx = v12087;

    // 0x14131a669: sub rsi, rcx
    rsi = v14602;

    // 0x14131a673: or r8, rax
    r8 = v14614;

    // 0x14131a67a: add rsi, rcx
    rsi = v14604;

    // 0x14131a681: mov rax, rdx
    rax = v14418;

    // 0x14131a684: mov rcx, qword ptr [rbp - 0x110]
    rcx = v12236;

    // 0x14131a68b: sub rax, rcx
    rax = v14657;

    // 0x14131a692: add rax, rcx
    rax = v14659;

    // 0x14131a69c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v12539;

    // 0x14131a6a3: imul rdx, qword ptr [rbp - 0x78]
    rdx = v14692;

    // 0x14131a6a8: mov r9, qword ptr [rbp - 0x100]
    r9 = v12503;

    // 0x14131a6af: mov rsi, qword ptr [rbp - 0x108]
    rsi = v12302;

    // 0x14131a6b6: sub rsi, r9
    rsi = t332;

    // 0x14131a6b9: sub rsi, rdx
    rsi = t333;

    // 0x14131a6bf: add rax, qword ptr [rbp - 0x40]
    rax = v12520;

    // 0x14131a6c3: or r12, r15
    r12 = v14545;

    // 0x14131a6ca: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10943;

    // 0x14131a6d1: imul rcx, r12
    rcx = v14746;

    // 0x14131a6d5: add rcx, r10
    rcx = t334;

    // 0x14131a6df: add r10, r9
    r10 = t335;

    // 0x14131a6e2: or r11, rdi
    r11 = v14396;

    // 0x14131a6e5: mov rcx, r11
    rcx = v14779;

    // 0x14131a6ec: sub rax, rcx
    rax = v14720;

    // 0x14131a6ef: sub rax, rdx
    rax = t336;

    // 0x14131a6f2: add r10, rdx
    r10 = t337;

    // 0x14131a6f5: sub rsi, rcx
    rsi = v14710;

    // 0x14131a6f8: add r10, rcx
    r10 = v14808;

    // 0x14131a6fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13566;

    // 0x14131a703: sub rsi, rax
    rsi = v14816;

    // 0x14131a706: add r10, rax
    r10 = v14824;

    // 0x14131a709: mov rax, rsi
    rax = v14838;

    // 0x14131a70c: mov r9, qword ptr [rbp - 0x18]
    r9 = v13897;

    // 0x14131a714: add r10, rax
    r10 = v14846;

    // 0x14131a717: mov rax, qword ptr [rbp - 0xe0]
    rax = v13210;

    // 0x14131a71e: or rax, qword ptr [rbp - 0xe8]
    rax = t338;

    // 0x14131a725: or r9, rcx
    r9 = v14832;

    // 0x14131a728: mov dl, byte ptr [rbp - 8]
    rdx = t339;

    // 0x14131a731: or rax, qword ptr [rbp - 0xf0]
    rax = t340;

    // 0x14131a738: setne al
    rax = t341;

    // 0x14131a750: or al, dl
    rax = t342;

    // 0x14131a752: and al, sil
    rax = t343;

    // 0x14131a755: movzx eax, al
    rax = t344;

    // 0x14131a758: or rax, r9
    rax = v14935;

    // 0x14131a75b: imul rcx, rax
    rcx = t345;

    // 0x14131a75f: add rcx, qword ptr [rbp - 0x170]
    rcx = t346;

    // 0x14131a774: mov r14, qword ptr [rbp - 0x178]
    r14 = v10615;

    // 0x14131a77b: sub r14, rcx
    r14 = v14971;

    // 0x14131a783: mov rsi, qword ptr [rbp - 0x180]
    rsi = v10628;

    // 0x14131a78a: sbb rsi, r12
    rsi = v14983;

    // 0x14131a78d: mov al, byte ptr [rbp - 2]
    rax = t347;

    // 0x14131a790: and al, byte ptr [rbp - 3]
    rax = t347;

    // 0x14131a793: and al, byte ptr [rbp - 1]
    rax = t347;

    // 0x14131a796: mov edx, eax
    rdx = t348;

    // 0x14131a798: mov rax, qword ptr [rbp - 0x38]
    rax = v10480;

    // 0x14131a79c: mov r15, qword ptr [rbp - 0x50]
    r15 = v11000;

    // 0x14131a7ac: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10524;

    // 0x14131a7b7: mov rax, qword ptr [rbp - 0x28]
    rax = v14614;

    // 0x14131a7bb: or rax, rdx
    rax = v15050;

    // 0x14131a7c5: add rdx, rsi
    rdx = v15066;

    // 0x14131a7c8: add rax, rcx
    rax = v14969;

    // 0x14131a7ee: add r14, rax
    r14 = v15127;

    // 0x14131a7f1: imul r14, qword ptr [rbp - 0x188]
    r14 = t349;

    // 0x14131a806: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10654;

    // 0x14131a81b: mov r15, rdx
    r15 = v15152;

    // 0x14131a81e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v12074;

    // 0x14131a825: imul rdi, rdx
    rdi = t350;

    // 0x14131a829: sub rcx, rdi
    rcx = t351;

    // 0x14131a82c: imul esi, dword ptr [rbp - 0x68], 0xe16e0673
    rsi = t352;

    // 0x14131a833: add rsi, rcx
    rsi = t353;

    // 0x14131a836: mov rax, qword ptr [rbp - 0x168]
    rax = v11287;

    // 0x14131a83d: add rax, rcx
    rax = v15172;

    // 0x14131a840: add rcx, r15
    rcx = t354;

    // 0x14131a843: sub rsi, r12
    rsi = t355;

    // 0x14131a846: imul rsi, qword ptr [rbp - 0x78]
    rsi = v15211;

    // 0x14131a84b: sub rax, r12
    rax = t356;

    // 0x14131a84e: sub rax, rsi
    rax = t357;

    // 0x14131a855: sub rcx, rsi
    rcx = t358;

    // 0x14131a858: sub rcx, rax
    rcx = v15243;

    // 0x14131a85f: add rdi, r12
    rdi = t359;

    // 0x14131a862: add rdi, rsi
    rdi = t360;

    // 0x14131a865: add rdi, rax
    rdi = v15271;

    // 0x14131a872: add r9, rdi
    r9 = t361;

    // 0x14131a875: add r9, rcx
    r9 = v15289;

    // 0x14131a878: mov rax, qword ptr [rbp - 0xa0]
    rax = v10667;

    // 0x14131a87f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12159;

    // 0x14131a886: sub rax, rcx
    rax = v15305;

    // 0x14131a88d: add rax, rcx
    rax = v15307;

    // 0x14131a897: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14728;

    // 0x14131a89b: or rcx, rdx
    rcx = t362;

    // 0x14131a89e: mov rax, qword ptr [rbp - 0x48]
    rax = v10680;

    // 0x14131a8a2: sub rax, rbx
    rax = t363;

    // 0x14131a8a5: imul rax, rcx
    rax = t364;

    // 0x14131a8a9: add rax, rbx
    rax = t365;

    // 0x14131a8b0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10693;

    // 0x14131a8b7: mov rax, qword ptr [rbp - 0x140]
    rax = v12043;

    // 0x14131a8be: sub rsi, rax
    rsi = v15382;

    // 0x14131a8c5: add rsi, rax
    rsi = v15384;

    // 0x14131a8c8: mov rax, qword ptr [rbp - 0x68]
    rax = v10706;

    // 0x14131a8cc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v12028;

    // 0x14131a8d3: sub rax, rcx
    rax = v15406;

    // 0x14131a8da: add rax, rcx
    rax = v15408;

    // 0x14131a8e1: or r11, qword ptr [rbp - 0x28]
    r11 = v14614;

    // 0x14131a8ef: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10378;

    // 0x14131a8f6: mov rcx, rdx
    rcx = v15450;

    // 0x14131a902: mov rax, r15
    rax = v15469;

    // 0x14131a912: mov rdi, rdx
    rdi = v15450;

    // 0x14131a91e: mov r12, qword ptr [rbp - 0x190]
    r12 = v10719;

    // 0x14131a925: mov r8, qword ptr [rbp - 0x158]
    r8 = v12058;

    // 0x14131a92c: sub r12, r8
    r12 = v15512;

    // 0x14131a933: mov rcx, rdx
    rcx = v15450;

    // 0x14131a951: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9684;

    // 0x14131a958: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13919;

    // 0x14131a966: mov rdx, qword ptr [rbp - 0x98]
    rdx = v14752;

    // 0x14131a971: mov rdx, qword ptr [rbp - 0x70]
    rdx = v14638;

    // 0x14131a979: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14673;

    // 0x14131a98b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v14948;

    // 0x14131a996: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15083;

    // 0x14131a9a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15102;

    // 0x14131a9ba: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v15321;

    // 0x14131a9c8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15363;

    // 0x14131a9da: mov rdx, qword ptr [rbp - 0x68]
    rdx = v15422;

    // 0x14131a9f7: mov rax, rcx
    rax = v15801;

    // 0x14131a9fa: sub rax, r8
    rax = v15808;

    // 0x14131aa01: sub rax, r11
    rax = v15810;

    // 0x14131aa04: sub r12, r11
    r12 = v15516;

    // 0x14131aa0c: add rdx, rax
    rdx = v15836;

    // 0x14131aa0f: sub r12, rax
    r12 = v15828;

    // 0x14131aa17: add r12, rdx
    r12 = v15840;

    // 0x14131aa2b: add rax, qword ptr [rbp - 0x130]
    rax = v15879;

    // 0x14131aa40: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12368;

    // 0x14131aa44: add rsi, qword ptr [rbp - 0xa8]
    rsi = t366;

    // 0x14131aa4f: sub rdx, rsi
    rdx = t367;

    // 0x14131aa5c: add rdi, rdx
    rdi = t368;

    // 0x14131aa5f: mov rbx, qword ptr [rbp - 0x198]
    rbx = v10732;

    // 0x14131aa66: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10693;

    // 0x14131aa6d: sub rbx, r10
    rbx = t369;

    // 0x14131aa70: mov r8, qword ptr [rbp - 0x78]
    r8 = v14335;

    // 0x14131aa74: imul rax, r8
    rax = v15881;

    // 0x14131aa78: imul rdi, r8
    rdi = v15929;

    // 0x14131aa86: mov r12, qword ptr [rbp - 0xc8]
    r12 = v12074;

    // 0x14131aa8d: imul rsi, r12
    rsi = t370;

    // 0x14131aa9b: add r15, rsi
    r15 = t371;

    // 0x14131aa9e: imul r15, r8
    r15 = v15969;

    // 0x14131aaa2: imul r8, rbx
    r8 = v15941;

    // 0x14131aaa6: add r10, r8
    r10 = t372;

    // 0x14131aab3: sub r9, r10
    r9 = t373;

    // 0x14131aab6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v13268;

    // 0x14131aac1: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v11035;

    // 0x14131aac8: sub r14, r10
    r14 = t374;

    // 0x14131aacb: sub rcx, r10
    rcx = t375;

    // 0x14131aace: add r10, r9
    r10 = v15985;

    // 0x14131aad1: sub r14, r9
    r14 = v16011;

    // 0x14131aad4: sub rcx, r9
    rcx = v16019;

    // 0x14131aad7: add r9, r8
    r9 = v15981;

    // 0x14131aada: mov r8, rbx
    r8 = v15941;

    // 0x14131aadd: sub r8, r9
    r8 = t376;

    // 0x14131aae0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13513;

    // 0x14131aae8: add r10, r14
    r10 = v16027;

    // 0x14131aaeb: sub rcx, r14
    rcx = v16043;

    // 0x14131aaee: sub r8, r14
    r8 = v16061;

    // 0x14131aaf1: mov r14, qword ptr [rbp - 0x10]
    r14 = v13566;

    // 0x14131aaf9: add r10, rcx
    r10 = v16075;

    // 0x14131aafc: sub r8, rcx
    r8 = v16091;

    // 0x14131aaff: mov r13, qword ptr [rbp - 0x18]
    r13 = v13897;

    // 0x14131ab07: add r8, r10
    r8 = v16105;

    // 0x14131ab0a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9684;

    // 0x14131ab18: mov r10, qword ptr [rbp - 0xa8]
    r10 = v10352;

    // 0x14131ab1f: mov rcx, r10
    rcx = v16148;

    // 0x14131ab22: sub rcx, rax
    rcx = t377;

    // 0x14131ab2f: add r8, rcx
    r8 = t378;

    // 0x14131ab32: add rcx, qword ptr [rbp - 0x128]
    rcx = t379;

    // 0x14131ab3d: sub rcx, r8
    rcx = v16170;

    // 0x14131ab4a: add r9, rcx
    r9 = t380;

    // 0x14131ab4d: add r8, rax
    r8 = v15951;

    // 0x14131ab61: add rax, r9
    rax = v16218;

    // 0x14131ab75: add rax, qword ptr [rbp - 0x20]
    rax = t381;

    // 0x14131ab79: add rax, rdi
    rax = t382;

    // 0x14131ab9c: mov rdi, r10
    rdi = v16148;

    // 0x14131ab9f: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v10602;

    // 0x14131aba6: add rdi, r10
    rdi = t383;

    // 0x14131abb3: add rcx, rdi
    rcx = t384;

    // 0x14131abb6: add rcx, rax
    rcx = v16298;

    // 0x14131abca: imul rax, r12
    rax = t385;

    // 0x14131abce: sub rsi, r15
    rsi = t386;

    // 0x14131abdb: add rcx, rsi
    rcx = t387;

    // 0x14131abe2: sub rsi, rcx
    rsi = v16331;

    // 0x14131abef: add rdi, rsi
    rdi = t388;

    // 0x14131abf6: sub rsi, rdi
    rsi = v16353;

    // 0x14131ac03: add r8, rsi
    r8 = t389;

    // 0x14131ac0a: sub rsi, r8
    rsi = v16375;

    // 0x14131ac17: add r9, rsi
    r9 = t390;

    // 0x14131ac1e: add rax, r10
    rax = t391;

    // 0x14131ac21: add rax, r15
    rax = t392;

    // 0x14131ac24: add rax, rcx
    rax = v16427;

    // 0x14131ac27: add rax, rdi
    rax = v16435;

    // 0x14131ac2a: add rax, r8
    rax = v16443;

    // 0x14131ac2d: add rax, r9
    rax = v16451;

    // 0x14131ac30: add rax, qword ptr [rbp - 0xc0]
    rax = t393;

    // 0x14131ac41: add rcx, rax
    rcx = t394;

    // 0x14131ac44: mov r12, rdx
    r12 = v16135;

    // 0x14131ac4e: pop rbp
    rbp = v10325;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v16251;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v16306;

    // 0x14038d65a: mov rsp, r12
    rsp = v16485;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t395;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t396;
    zmm0 = t397;
    zmm0 = t398;
    zmm0 = t399;
    zmm0 = t400;
    zmm0 = t401;
    zmm0 = t402;
    zmm0 = t403;
    zmm0 = t404;

    // 0x14038d675: add rsp, rax
    rsp = t405;

    // 0x14038d691: mov r12, rsp
    r12 = v17306;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t406;

    // 0x14038d698: sub rsp, 8
    rsp = t407;

    // 0x1400f0caa: mov rax, qword ptr [r12]
    rax = v15585;

    // 0x1400f0cb8: add rcx, rax
    rcx = t408;

    // 0x1400f0cc9: add rdx, rax
    rdx = t409;

    // 0x1400f0cd4: add rcx, qword ptr [r12 + 0xc0]
    rcx = t410;

    // 0x1400f0ce6: add rax, rcx
    rax = t411;

    // 0x1427b6584: mov r8, rax
    r8 = v17398;

    // 0x1427b6587: xor r8, rdi
    r8 = v17400;

    // 0x1427b658e: mov rcx, r8
    rcx = v17411;

    // 0x1427b6595: mov rdx, r8
    rdx = v17411;

    // 0x1427b65a9: mov r10, rax
    r10 = v17398;

    // 0x1427b65ac: xor r10, r9
    r10 = v17440;

    // 0x1427b65b3: mov rcx, r10
    rcx = v17451;

    // 0x1427b65ba: mov rsi, r10
    rsi = v17451;

    // 0x1427b65c1: shr rsi, cl
    rsi = v17466;

    // 0x1427b65ec: mov r8, rax
    r8 = v17398;

    // 0x1427b65ef: xor r8, rdx
    r8 = v17519;

    // 0x1427b65f6: mov rcx, r8
    rcx = v17530;

    // 0x1427b65fd: mov r9, r8
    r9 = v17530;

    // 0x1427b6628: mov r9, rax
    r9 = v17398;

    // 0x1427b662b: xor r9, r8
    r9 = v17586;

    // 0x1427b6632: mov rcx, r9
    rcx = v17597;

    // 0x1427b6639: mov r10, r9
    r10 = v17597;

    // 0x1427b666c: mov r9, rax
    r9 = v17398;

    // 0x1427b666f: xor r9, r8
    r9 = v17669;

    // 0x1427b6676: mov rcx, r9
    rcx = v17680;

    // 0x1427b667d: mov r10, r9
    r10 = v17680;

    // 0x1427b6687: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v17359;

    // 0x1427b66c1: seta bl
    rbx = t412;

    // 0x1427b66cc: mov edi, edx
    rdi = t413;

    // 0x1427b66ce: and edi, ebx
    rdi = t414;

    // 0x1427b66e4: mov r14, r9
    r14 = v17778;

    // 0x1427b66e7: xor r14, r10
    r14 = v17793;

    // 0x1427b66ee: mov rcx, r14
    rcx = v17804;

    // 0x1427b66f5: mov r11, r14
    r11 = v17804;

    // 0x1427b66ff: sub r8, rsi
    r8 = v17791;

    // 0x1427b6713: mov r14, r9
    r14 = v17778;

    // 0x1427b6716: xor r14, r10
    r14 = v17852;

    // 0x1427b671d: mov rcx, r14
    rcx = v17863;

    // 0x1427b6724: mov r15, r14
    r15 = v17863;

    // 0x1427b674f: mov r15, r9
    r15 = v17778;

    // 0x1427b6752: xor r15, r14
    r15 = v17919;

    // 0x1427b6759: mov rcx, r15
    rcx = v17930;

    // 0x1427b6760: mov r13, r15
    r13 = v17930;

    // 0x1427b676a: imul r8, rdi
    r8 = t415;

    // 0x1427b6796: mov r15, r9
    r15 = v17778;

    // 0x1427b6799: xor r15, r14
    r15 = v17999;

    // 0x1427b67a0: mov rcx, r15
    rcx = v18010;

    // 0x1427b67a7: mov r13, r15
    r13 = v18010;

    // 0x1427b67dc: xor r9, r15
    r9 = v18083;

    // 0x1427b67e3: mov rcx, r9
    rcx = v18092;

    // 0x1427b67ea: mov r14, r9
    r14 = v18092;

    // 0x1427b67fd: mov rcx, qword ptr [r12]
    rcx = v17338;

    // 0x1427b6815: sub r14, rsi
    r14 = v18143;

    // 0x1427b6818: sub r14, r8
    r14 = t416;

    // 0x1427b6825: add r11, r14
    r11 = t417;

    // 0x1427b6828: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v15137;

    // 0x1427b6830: add rsi, rcx
    rsi = v18137;

    // 0x1427b6833: add rsi, r8
    rsi = t418;

    // 0x1427b6840: add r8, rsi
    r8 = t419;

    // 0x1427b684f: add r8, r11
    r8 = v18206;

    // 0x1427b685c: xor r11, rdx
    r11 = t420;

    // 0x1427b685f: sub r11, rsi
    r11 = v18230;

    // 0x1427b686c: add rdx, r11
    rdx = t421;

    // 0x1427b686f: imul rdx, rdi
    rdx = t422;

    // 0x1427b6881: sub r11, rdx
    r11 = t423;

    // 0x1427b688c: or r10, rdi
    r10 = v17784;

    // 0x1427b6899: imul rdi, rbx
    rdi = t424;

    // 0x1427b689d: imul rdi, r10
    rdi = t425;

    // 0x1427b68a1: add rdi, rbx
    rdi = t426;

    // 0x1427b68a4: mov rbx, qword ptr [r12 + 0x100]
    rbx = v15733;

    // 0x1427b68b8: sub rbx, rax
    rbx = v18306;

    // 0x1427b68bb: imul rbx, r10
    rbx = t427;

    // 0x1427b68bf: add rbx, rax
    rbx = v18338;

    // 0x1427b68ca: add r11, rdx
    r11 = v18255;

    // 0x1427b68cd: add r11, rsi
    r11 = v18361;

    // 0x1427b68e2: add rax, rcx
    rax = t428;

    // 0x1427b68e5: add rax, r9
    rax = v18390;

    // 0x1427b68fa: imul rax, r10
    rax = t429;

    // 0x1427b6908: add rcx, rax
    rcx = t430;

    // 0x1427b690b: add r8, qword ptr [r12 + 0xc0]
    r8 = t431;

    // 0x1427b6913: add rcx, r8
    rcx = t432;

    // 0x140397511: mov rsp, r12
    rsp = v17315;

    // 0x140397514: call 0x14038d18e
    rsp = t433;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14506;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15609;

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
    rsi = v14862;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18298;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15297;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18342;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v18369;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t397;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16127;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t434;

    // 0x140397519: lea rsp, [rsp + 0x1c0]
    rsp = t435;

    // 0x140397521: ret
    rsp = t436;

    // 0x14041cde7: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x14041cdec;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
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
    *(uint8_t*)0x7fff001fee77 = t444;
    *(uint8_t*)0x7fff001fee76 = t445;
    *(uint8_t*)0x7fff001fee75 = t446;
    *(uint8_t*)0x7fff001fee74 = t447;
    *(uint8_t*)0x7fff001fee73 = t448;
    *(uint8_t*)0x7fff001fee72 = t449;
    *(uint8_t*)0x7fff001fee71 = t450;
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
    *(uint8_t*)0x7fff001fee97 = t451;
    *(uint8_t*)0x7fff001fee96 = t452;
    *(uint8_t*)0x7fff001fee95 = t453;
    *(uint8_t*)0x7fff001fee94 = t454;
    *(uint8_t*)0x7fff001fee93 = t455;
    *(uint8_t*)0x7fff001fee92 = t456;
    *(uint8_t*)0x7fff001fee91 = t457;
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
    *(uint8_t*)0x7fff001feecf = t458;
    *(uint8_t*)0x7fff001feece = t459;
    *(uint8_t*)0x7fff001feecd = t460;
    *(uint8_t*)0x7fff001feecc = t461;
    *(uint8_t*)0x7fff001feecb = t462;
    *(uint8_t*)0x7fff001feeca = t463;
    *(uint8_t*)0x7fff001feec9 = t464;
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
    *(uint8_t*)0x7fff001fee27 = t465;
    *(uint8_t*)0x7fff001fee26 = t466;
    *(uint8_t*)0x7fff001fee25 = t467;
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint8_t*)0x7fff001fee23 = t469;
    *(uint8_t*)0x7fff001fee22 = t470;
    *(uint8_t*)0x7fff001fee21 = t471;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t472;
    *(uint8_t*)0x7fff001fef2e = t473;
    *(uint8_t*)0x7fff001fef2d = t474;
    *(uint8_t*)0x7fff001fef2c = t475;
    *(uint8_t*)0x7fff001fef2b = t476;
    *(uint8_t*)0x7fff001fef2a = t477;
    *(uint8_t*)0x7fff001fef29 = t478;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t479;
    *(uint8_t*)0x7fff001fef3e = t480;
    *(uint8_t*)0x7fff001fef3d = t481;
    *(uint8_t*)0x7fff001fef3c = t482;
    *(uint8_t*)0x7fff001fef3b = t483;
    *(uint8_t*)0x7fff001fef3a = t484;
    *(uint8_t*)0x7fff001fef39 = t485;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t486;
    *(uint8_t*)0x7fff001fef46 = t487;
    *(uint8_t*)0x7fff001fef45 = t488;
    *(uint8_t*)0x7fff001fef44 = t489;
    *(uint8_t*)0x7fff001fef43 = t490;
    *(uint8_t*)0x7fff001fef42 = t491;
    *(uint8_t*)0x7fff001fef41 = t492;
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
    *(uint8_t*)0x7fff001fef67 = t493;
    *(uint8_t*)0x7fff001fef66 = t494;
    *(uint8_t*)0x7fff001fef65 = t495;
    *(uint8_t*)0x7fff001fef64 = t496;
    *(uint8_t*)0x7fff001fef63 = t497;
    *(uint8_t*)0x7fff001fef62 = t498;
    *(uint8_t*)0x7fff001fef61 = t499;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t500;
    *(uint8_t*)0x7fff001fef96 = t501;
    *(uint8_t*)0x7fff001fef95 = t502;
    *(uint8_t*)0x7fff001fef94 = t503;
    *(uint8_t*)0x7fff001fef93 = t504;
    *(uint8_t*)0x7fff001fef92 = t505;
    *(uint8_t*)0x7fff001fef91 = t506;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t507;
    *(uint8_t*)0x7fff001fef9e = t508;
    *(uint8_t*)0x7fff001fef9d = t509;
    *(uint8_t*)0x7fff001fef9c = t510;
    *(uint8_t*)0x7fff001fef9b = t511;
    *(uint8_t*)0x7fff001fef9a = t512;
    *(uint8_t*)0x7fff001fef99 = t513;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14041cdf6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414bcced: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414bccfe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429a8a95: push rbp
    *(uint8_t*)0x7fff001fee37 = t493;
    *(uint8_t*)0x7fff001fee36 = t494;
    *(uint8_t*)0x7fff001fee35 = t495;
    *(uint8_t*)0x7fff001fee34 = t496;
    *(uint8_t*)0x7fff001fee33 = t497;
    *(uint8_t*)0x7fff001fee32 = t498;
    *(uint8_t*)0x7fff001fee31 = t499;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429a8ac9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x97f3bbc35ec9a92b;

    // 0x1429a8acf: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v2822;

    // 0x1429a8ae3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x97f3bbc35ec9a92c;

    // 0x1429a8b15: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5a494fb93adc1c63;

    // 0x1429a8b28: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5a494fb93adc1c64;

    // 0x1429a8b59: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2918;

    // 0x1429a8b80: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0xf6;
    *(uint8_t*)0x7fff001fec5e = 0x27;
    *(uint8_t*)0x7fff001fec5d = 0xf1;
    *(uint8_t*)0x7fff001fec5c = 0x3d;
    *(uint8_t*)0x7fff001fec5b = 0x80;
    *(uint8_t*)0x7fff001fec5a = 0x5f;
    *(uint8_t*)0x7fff001fec59 = 0xad;
    *(uint64_t*)0x7fff001fec58 = v3010;

    // 0x1429a8b8d: mov qword ptr [rbp - 0x1a8], rsi
    *(uint64_t*)0x7fff001fec88 = v3001;

    // 0x1429a8bdc: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3098;

    // 0x1429a8be7: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3117;

    // 0x1429a8c06: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3158;

    // 0x1429a8c12: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t521;
    *(uint8_t*)0x7fff001fedf6 = t522;
    *(uint8_t*)0x7fff001fedf5 = t523;
    *(uint8_t*)0x7fff001fedf4 = t524;
    *(uint8_t*)0x7fff001fedf3 = t525;
    *(uint8_t*)0x7fff001fedf2 = t526;
    *(uint8_t*)0x7fff001fedf1 = t527;
    *(uint64_t*)0x7fff001fedf0 = v3171;

    // 0x1429a8c1b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t528;
    *(uint8_t*)0x7fff001fed76 = t529;
    *(uint8_t*)0x7fff001fed75 = t530;
    *(uint8_t*)0x7fff001fed74 = t531;
    *(uint8_t*)0x7fff001fed73 = t532;
    *(uint8_t*)0x7fff001fed72 = t533;
    *(uint8_t*)0x7fff001fed71 = t534;
    *(uint64_t*)0x7fff001fed70 = v3184;

    // 0x1429a8c27: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3197;

    // 0x1429a8c30: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t535;
    *(uint8_t*)0x7fff001fedb6 = t536;
    *(uint8_t*)0x7fff001fedb5 = t537;
    *(uint8_t*)0x7fff001fedb4 = t538;
    *(uint8_t*)0x7fff001fedb3 = t539;
    *(uint8_t*)0x7fff001fedb2 = t540;
    *(uint8_t*)0x7fff001fedb1 = t541;
    *(uint64_t*)0x7fff001fedb0 = v3210;

    // 0x1429a8c34: mov r11d, dword ptr [r12 + 0x88]
    *(bytes<0>*)<sym> = t542;

    // 0x1429a8c44: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3226;

    // 0x1429a8c53: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v3239;

    // 0x1429a8c62: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v3252;

    // 0x1429a8c71: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t543;
    *(uint8_t*)0x7fff001fed36 = t544;
    *(uint8_t*)0x7fff001fed35 = t545;
    *(uint8_t*)0x7fff001fed34 = t546;
    *(uint8_t*)0x7fff001fed33 = t547;
    *(uint8_t*)0x7fff001fed32 = t548;
    *(uint8_t*)0x7fff001fed31 = t549;
    *(uint64_t*)0x7fff001fed30 = v3265;

    // 0x1429a8c80: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3278;

    // 0x1429a8c8f: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t550;
    *(uint8_t*)0x7fff001feca6 = t551;
    *(uint8_t*)0x7fff001feca5 = t552;
    *(uint8_t*)0x7fff001feca4 = t553;
    *(uint8_t*)0x7fff001feca3 = t554;
    *(uint8_t*)0x7fff001feca2 = t555;
    *(uint8_t*)0x7fff001feca1 = t556;
    *(uint64_t*)0x7fff001feca0 = v3291;

    // 0x1429a8c9e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t557;
    *(uint8_t*)0x7fff001fed3e = t558;
    *(uint8_t*)0x7fff001fed3d = t559;
    *(uint8_t*)0x7fff001fed3c = t560;
    *(uint8_t*)0x7fff001fed3b = t561;
    *(uint8_t*)0x7fff001fed3a = t562;
    *(uint8_t*)0x7fff001fed39 = t563;
    *(uint64_t*)0x7fff001fed38 = v3304;

    // 0x1429a8cad: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3317;

    // 0x1429a8cbc: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3330;

    // 0x1429a8ccb: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t564;
    *(uint8_t*)0x7fff001fec56 = t565;
    *(uint8_t*)0x7fff001fec55 = t566;
    *(uint8_t*)0x7fff001fec54 = t567;
    *(uint8_t*)0x7fff001fec53 = t568;
    *(uint8_t*)0x7fff001fec52 = t569;
    *(uint8_t*)0x7fff001fec51 = t570;
    *(uint64_t*)0x7fff001fec50 = v3343;

    // 0x1429a8cdc: movdqu xmmword ptr [rdx + rax], xmm1
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x1429a8d0f: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x1429a8d50: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3497;

    // 0x1429a8dcf: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t571;
    *(uint8_t*)0x7fff001fedd6 = t572;
    *(uint8_t*)0x7fff001fedd5 = t573;
    *(uint8_t*)0x7fff001fedd4 = t574;
    *(uint8_t*)0x7fff001fedd3 = t462;
    *(uint8_t*)0x7fff001fedd2 = t463;
    *(uint8_t*)0x7fff001fedd1 = t464;
    *(uint64_t*)0x7fff001fedd0 = v3224;

    // 0x1429a8e02: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t575;
    *(uint8_t*)0x7fff001fedde = t576;
    *(uint8_t*)0x7fff001feddd = t577;
    *(uint8_t*)0x7fff001feddc = t578;
    *(uint8_t*)0x7fff001feddb = t579;
    *(uint8_t*)0x7fff001fedda = t580;
    *(uint8_t*)0x7fff001fedd9 = t581;
    *(uint64_t*)0x7fff001fedd8 = v3643;

    // 0x1429a8e32: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t582;
    *(uint8_t*)0x7fff001fec76 = t583;
    *(uint8_t*)0x7fff001fec75 = t584;
    *(uint8_t*)0x7fff001fec74 = t585;
    *(uint8_t*)0x7fff001fec73 = t586;
    *(uint8_t*)0x7fff001fec72 = t587;
    *(uint8_t*)0x7fff001fec71 = t588;
    *(uint64_t*)0x7fff001fec70 = v3806;

    // 0x1429a8e83: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t589;
    *(uint8_t*)0x7fff001fec7e = t590;
    *(uint8_t*)0x7fff001fec7d = t591;
    *(uint8_t*)0x7fff001fec7c = t592;
    *(uint8_t*)0x7fff001fec7b = t593;
    *(uint8_t*)0x7fff001fec7a = t594;
    *(uint8_t*)0x7fff001fec79 = t595;
    *(uint64_t*)0x7fff001fec78 = v3890;

    // 0x1429a8e92: and eax, edi
    *(bytes<0>*)<sym> = t596;

    // 0x1429a8e97: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t597;
    *(uint8_t*)0x7fff001fede6 = t598;
    *(uint8_t*)0x7fff001fede5 = t599;
    *(uint8_t*)0x7fff001fede4 = t600;
    *(uint8_t*)0x7fff001fede3 = t601;
    *(uint8_t*)0x7fff001fede2 = t602;
    *(uint8_t*)0x7fff001fede1 = t603;
    *(uint64_t*)0x7fff001fede0 = v3913;

    // 0x1429a8ecf: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t604;

    // 0x1429a8ed6: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t605;
    *(uint8_t*)0x7fff001fedfe = t606;
    *(uint8_t*)0x7fff001fedfd = t607;
    *(uint8_t*)0x7fff001fedfc = t608;
    *(uint8_t*)0x7fff001fedfb = t609;
    *(uint8_t*)0x7fff001fedfa = t610;
    *(uint8_t*)0x7fff001fedf9 = t611;
    *(uint64_t*)0x7fff001fedf8 = v3977;

    // 0x1429a8f25: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4083;

    // 0x1429a8f4c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4123;

    // 0x1429a8f6b: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3495;

    // 0x1429a8fcf: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4228;

    // 0x1429a8fe1: cmp rsi, r9
    *(bytes<0>*)<sym> = v4258;

    // 0x1429a9071: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v4465;

    // 0x1429a90aa: cmp rax, rcx
    *(bytes<0>*)<sym> = v4524;

    // 0x1429a90bd: imul r14d, dword ptr [rbp - 0x40], 0x13f13357
    *(bytes<0>*)<sym> = t612;

    // 0x1429a90e0: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t613;
    *(uint8_t*)0x7fff001fecfe = t614;
    *(uint8_t*)0x7fff001fecfd = t615;
    *(uint8_t*)0x7fff001fecfc = t616;
    *(uint8_t*)0x7fff001fecfb = t617;
    *(uint8_t*)0x7fff001fecfa = t618;
    *(uint8_t*)0x7fff001fecf9 = t619;
    *(uint64_t*)0x7fff001fecf8 = v4588;

    // 0x1429a90e7: and r15d, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x1429a90ea: and r10d, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x1429a90ed: and edi, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x1429a90ef: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4337;

    // 0x1429a9116: shr ecx, 0x11
    *(bytes<0>*)<sym> = t621;

    // 0x1429a911d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a9125: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a912b: sub ecx, r9d
    *(bytes<0>*)<sym> = t622;

    // 0x1429a912e: shl ecx, 0x11
    *(bytes<0>*)<sym> = t623;

    // 0x1429a9134: add edi, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x1429a9184: mov qword ptr [rbp - 0x188], r12
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x1429a91ed: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v4986;

    // 0x1429a9204: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1429a9217: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4919;

    // 0x1429a9236: mov dword ptr [rax + rdx], edi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1429a9240: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4975;

    // 0x1429a9259: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v5115;

    // 0x1429a9266: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1429a92ad: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5213;

    // 0x1429a92bc: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5233;

    // 0x1429a92f4: mov qword ptr [rsi + r9], rax
    *(uint8_t*)0x7fff001fed57 = t625;
    *(uint8_t*)0x7fff001fed56 = t626;
    *(uint8_t*)0x7fff001fed55 = t627;
    *(uint8_t*)0x7fff001fed54 = t628;
    *(uint8_t*)0x7fff001fed53 = t629;
    *(uint8_t*)0x7fff001fed52 = t630;
    *(uint8_t*)0x7fff001fed51 = t631;
    *(uint64_t*)0x7fff001fed50 = v5277;

    // 0x1429a9331: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v5341;

    // 0x1429a9349: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v5369;

    // 0x1429a9350: mov qword ptr [rax + r9], rcx
    *(uint64_t*)0x7fff001fed50 = v5369;

    // 0x1429a9358: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v5399;

    // 0x1429a9377: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0xd57f5cb8e;

    // 0x1429a93b4: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x10;

    // 0x1429a93fa: cmp dl, 1
    *(bytes<0>*)<sym> = 0x3;

    // 0x1429a944e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5728;

    // 0x1429a9459: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5257;

    // 0x1429a9460: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5764;

    // 0x1429a94e0: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t632;
    *(uint8_t*)0x7fff001fecc6 = t633;
    *(uint8_t*)0x7fff001fecc5 = t634;
    *(uint8_t*)0x7fff001fecc4 = t635;
    *(uint8_t*)0x7fff001fecc3 = t636;
    *(uint8_t*)0x7fff001fecc2 = t637;
    *(uint8_t*)0x7fff001fecc1 = t638;
    *(uint64_t*)0x7fff001fecc0 = v5908;

    // 0x1429a9556: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v6042;

    // 0x1429a9601: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6245;

    // 0x1429a9611: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v6266;

    // 0x1429a961e: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v6283;

    // 0x1429a9647: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v6334;

    // 0x1429a968f: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v6421;

    // 0x1429a96d8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x347f9967d248e8c8;

    // 0x1429a96de: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v6523;

    // 0x1429a96f3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6540;

    // 0x1429a9839: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6917;

    // 0x1429a9862: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6973;

    // 0x1429a9876: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1429a987f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7008;

    // 0x1429a98e9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7135;

    // 0x1429a9968: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7298;

    // 0x1429a9980: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa8db320a870013b4;

    // 0x1429a99c6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2f67da5e084a0255;

    // 0x1429a99da: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6986;

    // 0x1429a9a0f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x42d93d8a8da1d258;

    // 0x1429a9a67: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v7633;

    // 0x1429a9a95: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t639;
    *(uint8_t*)0x7fff001feda6 = t640;
    *(uint8_t*)0x7fff001feda5 = t641;
    *(uint8_t*)0x7fff001feda4 = t642;
    *(uint8_t*)0x7fff001feda3 = t643;
    *(uint8_t*)0x7fff001feda2 = t644;
    *(uint8_t*)0x7fff001feda1 = t645;
    *(uint64_t*)0x7fff001feda0 = v7705;

    // 0x1429a9aeb: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x400;

    // 0x1429a9af4: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x800;

    // 0x1429a9b31: mov ecx, eax
    *(bytes<0>*)<sym> = t646;

    // 0x1429a9b33: and ecx, esi
    *(bytes<0>*)<sym> = t647;

    // 0x1429a9b35: add ecx, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x1429a9b37: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t649;

    // 0x1429a9b3f: and edi, edx
    *(bytes<0>*)<sym> = t650;

    // 0x1429a9b41: neg ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1429a9b43: lea r13d, [rax + rcx]
    *(bytes<0>*)<sym> = t652;

    // 0x1429a9b47: add r13d, 0xa4ef25
    *(bytes<0>*)<sym> = t653;

    // 0x1429a9b4e: and r13d, edx
    *(bytes<0>*)<sym> = t654;

    // 0x1429a9b62: and ecx, 0x666b5e
    *(bytes<0>*)<sym> = t655;

    // 0x1429a9b6a: cmp edi, esi
    *(bytes<0>*)<sym> = t656;

    // 0x1429a9b72: cmp r13d, edi
    *(bytes<0>*)<sym> = t657;

    // 0x1429a9b79: add r11d, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x1429a9b81: lea edi, [r11 + rsi]
    *(bytes<0>*)<sym> = t659;

    // 0x1429a9b88: and r12d, edx
    *(bytes<0>*)<sym> = t660;

    // 0x1429a9b8b: sub edi, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x1429a9b8d: sub edi, r9d
    *(bytes<0>*)<sym> = t662;

    // 0x1429a9b92: and eax, edx
    *(bytes<0>*)<sym> = t663;

    // 0x1429a9bac: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t664;

    // 0x1429a9bba: cmp r12d, esi
    *(bytes<0>*)<sym> = t665;

    // 0x1429a9bc4: cmp eax, r12d
    *(bytes<0>*)<sym> = t666;

    // 0x1429a9bca: or ecx, r9d
    *(bytes<0>*)<sym> = t667;

    // 0x1429a9bee: shl eax, cl
    *(bytes<0>*)<sym> = t668;

    // 0x1429a9bf6: xor eax, edx
    *(bytes<0>*)<sym> = t669;

    // 0x1429a9c03: shr edx, cl
    *(bytes<0>*)<sym> = t670;

    // 0x1429a9c05: xor edx, eax
    *(bytes<0>*)<sym> = t671;

    // 0x1429a9c15: shl esi, cl
    *(bytes<0>*)<sym> = t672;

    // 0x1429a9c24: xor esi, edx
    *(bytes<0>*)<sym> = t673;

    // 0x1429a9c2a: movzx ecx, r11b
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x1429a9cbb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t676;
    *(uint8_t*)0x7fff001fedf6 = t677;
    *(uint8_t*)0x7fff001fedf5 = t678;
    *(uint8_t*)0x7fff001fedf4 = t679;
    *(uint8_t*)0x7fff001fedf3 = t680;
    *(uint8_t*)0x7fff001fedf2 = t681;
    *(uint8_t*)0x7fff001fedf1 = t682;
    *(uint64_t*)0x7fff001fedf0 = v8525;

    // 0x1429a9cf8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t683;
    *(uint8_t*)0x7fff001fed76 = t684;
    *(uint8_t*)0x7fff001fed75 = t685;
    *(uint8_t*)0x7fff001fed74 = t686;
    *(uint8_t*)0x7fff001fed73 = t687;
    *(uint8_t*)0x7fff001fed72 = t688;
    *(uint8_t*)0x7fff001fed71 = t689;
    *(uint64_t*)0x7fff001fed70 = v8594;

    // 0x1429a9d26: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v8645;

    // 0x1429a9d31: movzx edx, cl
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x1429a9d34: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t692;
    *(uint8_t*)0x7fff001fedfa = t693;
    *(uint8_t*)0x7fff001fedf9 = t694;
    *(uint32_t*)0x7fff001fedf8 = v8674;

    // 0x1429a9d3a: and ecx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x1429a9d63: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t696;
    *(uint8_t*)0x7fff001fedb6 = t697;
    *(uint8_t*)0x7fff001fedb5 = t698;
    *(uint8_t*)0x7fff001fedb4 = t699;
    *(uint8_t*)0x7fff001fedb3 = t700;
    *(uint8_t*)0x7fff001fedb2 = t701;
    *(uint8_t*)0x7fff001fedb1 = t702;
    *(uint64_t*)0x7fff001fedb0 = v8742;

    // 0x1429a9dc0: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v8839;

    // 0x1429a9de5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8897;

    // 0x1429a9df0: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8916;

    // 0x1429a9e0c: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x87;

    // 0x1429a9e14: and ecx, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x1429a9e17: and ecx, 1
    *(bytes<0>*)<sym> = t704;

    // 0x1429a9e7c: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xfffffffd57f5cbae;

    // 0x1429a9e87: cmp rdx, r10
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1429aa01c: movzx eax, dl
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x1429aa04e: mov qword ptr [rdi + rcx], rsi
    *(uint64_t*)0x7fff001fed68 = v9621;

    // 0x1429aa09b: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t707;
    *(uint8_t*)0x7fff001fee46 = t708;
    *(uint8_t*)0x7fff001fee45 = t709;
    *(uint8_t*)0x7fff001fee44 = t710;
    *(uint8_t*)0x7fff001fee43 = t711;
    *(uint8_t*)0x7fff001fee42 = t712;
    *(uint8_t*)0x7fff001fee41 = t713;
    *(uint64_t*)0x7fff001fee40 = v9686;

    // 0x1429aa0a3: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t714;
    *(uint8_t*)0x7fff001fee4e = t715;
    *(uint8_t*)0x7fff001fee4d = t716;
    *(uint8_t*)0x7fff001fee4c = t717;
    *(uint8_t*)0x7fff001fee4b = t718;
    *(uint8_t*)0x7fff001fee4a = t719;
    *(uint8_t*)0x7fff001fee49 = t720;
    *(uint64_t*)0x7fff001fee48 = v9699;

    // 0x1429aa0af: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t721;
    *(uint8_t*)0x7fff001fee76 = t722;
    *(uint8_t*)0x7fff001fee75 = t723;
    *(uint8_t*)0x7fff001fee74 = t724;
    *(uint8_t*)0x7fff001fee73 = t725;
    *(uint8_t*)0x7fff001fee72 = t726;
    *(uint8_t*)0x7fff001fee71 = t727;
    *(uint64_t*)0x7fff001fee70 = v9712;

    // 0x1429aa0b8: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v9725;

    // 0x1429aa0c1: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t728;
    *(uint8_t*)0x7fff001fee96 = t729;
    *(uint8_t*)0x7fff001fee95 = t730;
    *(uint8_t*)0x7fff001fee94 = t731;
    *(uint8_t*)0x7fff001fee93 = t732;
    *(uint8_t*)0x7fff001fee92 = t733;
    *(uint8_t*)0x7fff001fee91 = t734;
    *(uint64_t*)0x7fff001fee90 = v9738;

    // 0x1429aa0ca: mov qword ptr [r12 + 0xd8], rdi
    *(uint64_t*)0x7fff001fef18 = v9751;

    // 0x1429aa0d6: mov qword ptr [r12 + 0xe0], rdi
    *(uint64_t*)0x7fff001fef20 = v9764;

    // 0x1429aa0de: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t735;
    *(uint8_t*)0x7fff001fef2e = t736;
    *(uint8_t*)0x7fff001fef2d = t737;
    *(uint8_t*)0x7fff001fef2c = t738;
    *(uint8_t*)0x7fff001fef2b = t739;
    *(uint8_t*)0x7fff001fef2a = t740;
    *(uint8_t*)0x7fff001fef29 = t741;
    *(uint64_t*)0x7fff001fef28 = v9203;

    // 0x1429aa0e6: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v9355;

    // 0x1429aa0ee: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t742;
    *(uint8_t*)0x7fff001fef96 = t743;
    *(uint8_t*)0x7fff001fef95 = t744;
    *(uint8_t*)0x7fff001fef94 = t745;
    *(uint8_t*)0x7fff001fef93 = t746;
    *(uint8_t*)0x7fff001fef92 = t747;
    *(uint8_t*)0x7fff001fef91 = t748;
    *(uint64_t*)0x7fff001fef90 = v9498;

    // 0x1429aa0f6: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t749;
    *(uint8_t*)0x7fff001fefa6 = t750;
    *(uint8_t*)0x7fff001fefa5 = t751;
    *(uint8_t*)0x7fff001fefa4 = t752;
    *(uint8_t*)0x7fff001fefa3 = t753;
    *(uint8_t*)0x7fff001fefa2 = t754;
    *(uint8_t*)0x7fff001fefa1 = t755;
    *(uint64_t*)0x7fff001fefa0 = v9638;

    // 0x1429aa0fe: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t756;
    *(uint8_t*)0x7fff001fefae = t757;
    *(uint8_t*)0x7fff001fefad = t758;
    *(uint8_t*)0x7fff001fefac = t759;
    *(uint8_t*)0x7fff001fefab = t760;
    *(uint8_t*)0x7fff001fefaa = t761;
    *(uint8_t*)0x7fff001fefa9 = t762;
    *(uint64_t*)0x7fff001fefa8 = v9648;

    // 0x1429aa163: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t763;
    *(uint8_t*)0x7fff001fefb6 = t764;
    *(uint8_t*)0x7fff001fefb5 = t765;
    *(uint8_t*)0x7fff001fefb4 = t766;
    *(uint8_t*)0x7fff001fefb3 = t767;
    *(uint8_t*)0x7fff001fefb2 = t768;
    *(uint8_t*)0x7fff001fefb1 = t769;
    *(uint64_t*)0x7fff001fefb0 = v9963;

    // 0x1429aa1d5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10069;

    // 0x1429aa1e4: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10088;

    // 0x1413197ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t770;
    *(uint8_t*)0x7fff001fee36 = t771;
    *(uint8_t*)0x7fff001fee35 = t772;
    *(uint8_t*)0x7fff001fee34 = t773;
    *(uint8_t*)0x7fff001fee33 = t774;
    *(uint8_t*)0x7fff001fee32 = t775;
    *(uint8_t*)0x7fff001fee31 = t776;
    *(uint64_t*)0x7fff001fee30 = v10325;

    // 0x14131980e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t777;
    *(uint8_t*)0x7fff001fed8e = t778;
    *(uint8_t*)0x7fff001fed8d = t779;
    *(uint8_t*)0x7fff001fed8c = t780;
    *(uint8_t*)0x7fff001fed8b = t781;
    *(uint8_t*)0x7fff001fed8a = t782;
    *(uint8_t*)0x7fff001fed89 = t783;
    *(uint64_t*)0x7fff001fed88 = v10352;

    // 0x14131981a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t784;
    *(uint8_t*)0x7fff001fee0e = t785;
    *(uint8_t*)0x7fff001fee0d = t786;
    *(uint8_t*)0x7fff001fee0c = t787;
    *(uint8_t*)0x7fff001fee0b = t788;
    *(uint8_t*)0x7fff001fee0a = t789;
    *(uint8_t*)0x7fff001fee09 = t790;
    *(uint64_t*)0x7fff001fee08 = v10365;

    // 0x141319823: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v10378;

    // 0x141319857: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10406;

    // 0x141319875: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe855bf4b2ad839af;

    // 0x14131988c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe855bf4b2ad839b0;

    // 0x141319896: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v10480;

    // 0x1413198a7: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5b2ec9a7082eb4a;

    // 0x1413198b8: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5b2ec9a7082eb49;

    // 0x1413198d0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10539;

    // 0x1413198df: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t791;
    *(uint8_t*)0x7fff001feda6 = t792;
    *(uint8_t*)0x7fff001feda5 = t793;
    *(uint8_t*)0x7fff001feda4 = t794;
    *(uint8_t*)0x7fff001feda3 = t795;
    *(uint8_t*)0x7fff001feda2 = t796;
    *(uint8_t*)0x7fff001feda1 = t797;
    *(uint64_t*)0x7fff001feda0 = v10574;

    // 0x1413198f7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t798;
    *(uint8_t*)0x7fff001fee1e = t799;
    *(uint8_t*)0x7fff001fee1d = t800;
    *(uint8_t*)0x7fff001fee1c = t801;
    *(uint8_t*)0x7fff001fee1b = t802;
    *(uint8_t*)0x7fff001fee1a = t803;
    *(uint8_t*)0x7fff001fee19 = t804;
    *(uint64_t*)0x7fff001fee18 = v10589;

    // 0x141319903: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v10602;

    // 0x141319912: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10615;

    // 0x141319921: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10628;

    // 0x141319930: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t805;
    *(uint8_t*)0x7fff001fecae = t806;
    *(uint8_t*)0x7fff001fecad = t807;
    *(uint8_t*)0x7fff001fecac = t808;
    *(uint8_t*)0x7fff001fecab = t809;
    *(uint8_t*)0x7fff001fecaa = t810;
    *(uint8_t*)0x7fff001feca9 = t811;
    *(uint64_t*)0x7fff001feca8 = v10641;

    // 0x14131993f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10654;

    // 0x14131994b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t812;
    *(uint8_t*)0x7fff001fed96 = t813;
    *(uint8_t*)0x7fff001fed95 = t814;
    *(uint8_t*)0x7fff001fed94 = t815;
    *(uint8_t*)0x7fff001fed93 = t816;
    *(uint8_t*)0x7fff001fed92 = t817;
    *(uint8_t*)0x7fff001fed91 = t818;
    *(uint64_t*)0x7fff001fed90 = v10667;

    // 0x14131995a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t819;
    *(uint8_t*)0x7fff001fedee = t820;
    *(uint8_t*)0x7fff001feded = t821;
    *(uint8_t*)0x7fff001fedec = t822;
    *(uint8_t*)0x7fff001fedeb = t823;
    *(uint8_t*)0x7fff001fedea = t824;
    *(uint8_t*)0x7fff001fede9 = t825;
    *(uint64_t*)0x7fff001fede8 = v10680;

    // 0x141319966: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t826;
    *(uint8_t*)0x7fff001fed5e = t827;
    *(uint8_t*)0x7fff001fed5d = t828;
    *(uint8_t*)0x7fff001fed5c = t829;
    *(uint8_t*)0x7fff001fed5b = t830;
    *(uint8_t*)0x7fff001fed5a = t831;
    *(uint8_t*)0x7fff001fed59 = t832;
    *(uint64_t*)0x7fff001fed58 = v10693;

    // 0x141319975: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t833;
    *(uint8_t*)0x7fff001fedce = t834;
    *(uint8_t*)0x7fff001fedcd = t835;
    *(uint8_t*)0x7fff001fedcc = t836;
    *(uint8_t*)0x7fff001fedcb = t837;
    *(uint8_t*)0x7fff001fedca = t838;
    *(uint8_t*)0x7fff001fedc9 = t839;
    *(uint64_t*)0x7fff001fedc8 = v10706;

    // 0x141319981: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t840;
    *(uint8_t*)0x7fff001feca6 = t841;
    *(uint8_t*)0x7fff001feca5 = t842;
    *(uint8_t*)0x7fff001feca4 = t843;
    *(uint8_t*)0x7fff001feca3 = t844;
    *(uint8_t*)0x7fff001feca2 = t845;
    *(uint8_t*)0x7fff001feca1 = t846;
    *(uint64_t*)0x7fff001feca0 = v10719;

    // 0x141319990: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t847;
    *(uint8_t*)0x7fff001fec9e = t848;
    *(uint8_t*)0x7fff001fec9d = t849;
    *(uint8_t*)0x7fff001fec9c = t850;
    *(uint8_t*)0x7fff001fec9b = t851;
    *(uint8_t*)0x7fff001fec9a = t852;
    *(uint8_t*)0x7fff001fec99 = t853;
    *(uint64_t*)0x7fff001fec98 = v10732;

    // 0x1413199a6: movups xmmword ptr [rdi + rcx], xmm0
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x1413199ec: mov dword ptr [r9 + rcx], edi
    *(uint32_t*)0x7fff001ff0a0 = 0x0;

    // 0x141319a38: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0xf5;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xe4;
    *(uint8_t*)0x7fff001fecd4 = 0x63;
    *(uint8_t*)0x7fff001fecd3 = 0xcd;
    *(uint8_t*)0x7fff001fecd2 = 0xf2;
    *(uint8_t*)0x7fff001fecd1 = 0x3c;
    *(uint64_t*)0x7fff001fecd0 = v10903;

    // 0x141319a4c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v10924;

    // 0x141319a53: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t854;
    *(uint8_t*)0x7fff001fed9e = t855;
    *(uint8_t*)0x7fff001fed9d = t856;
    *(uint8_t*)0x7fff001fed9c = t857;
    *(uint8_t*)0x7fff001fed9b = t858;
    *(uint8_t*)0x7fff001fed9a = t859;
    *(uint8_t*)0x7fff001fed99 = t860;
    *(uint64_t*)0x7fff001fed98 = v10943;

    // 0x141319a6f: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0xa2;
    *(uint8_t*)0x7fff001fecc6 = 0x1;
    *(uint8_t*)0x7fff001fecc5 = 0x79;
    *(uint8_t*)0x7fff001fecc4 = 0x29;
    *(uint8_t*)0x7fff001fecc3 = 0xbb;
    *(uint8_t*)0x7fff001fecc2 = 0xea;
    *(uint8_t*)0x7fff001fecc1 = 0xb0;
    *(uint64_t*)0x7fff001fecc0 = v10966;

    // 0x141319a83: cmp rdx, r10
    *(bytes<0>*)<sym> = 0xb0454af27f88ce82;

    // 0x141319aac: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t861;
    *(uint8_t*)0x7fff001fec8e = t862;
    *(uint8_t*)0x7fff001fec8d = t863;
    *(uint8_t*)0x7fff001fec8c = t864;
    *(uint8_t*)0x7fff001fec8b = t865;
    *(uint8_t*)0x7fff001fec8a = t866;
    *(uint8_t*)0x7fff001fec89 = t867;
    *(uint64_t*)0x7fff001fec88 = v11035;

    // 0x141319abd: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001fec77 = t861;
    *(uint8_t*)0x7fff001fec76 = t862;
    *(uint8_t*)0x7fff001fec75 = t863;
    *(uint8_t*)0x7fff001fec74 = t864;
    *(uint8_t*)0x7fff001fec73 = t865;
    *(uint8_t*)0x7fff001fec72 = t866;
    *(uint8_t*)0x7fff001fec71 = t867;
    *(uint64_t*)0x7fff001fec70 = v11035;

    // 0x141319aee: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10512;

    // 0x141319b4f: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v11000;

    // 0x141319b97: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11287;

    // 0x141319bfc: mov qword ptr [rdi + rcx], r9
    *(uint64_t*)0x7fff001ff0c8 = v11405;

    // 0x141319ccc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x97;
    *(uint8_t*)0x7fff001fedde = 0xcb;
    *(uint8_t*)0x7fff001feddd = 0x3;
    *(uint8_t*)0x7fff001feddc = 0x14;
    *(uint8_t*)0x7fff001feddb = 0xf2;
    *(uint8_t*)0x7fff001fedda = 0xb6;
    *(uint8_t*)0x7fff001fedd9 = 0x63;
    *(uint64_t*)0x7fff001fedd8 = v10524;

    // 0x141319d40: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v9684;

    // 0x141319e07: cmp r10, rax
    *(bytes<0>*)<sym> = t868;

    // 0x141319e18: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12028;

    // 0x141319e2d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12043;

    // 0x141319e42: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12058;

    // 0x141319e4d: and r12d, ebx
    *(bytes<0>*)<sym> = t869;

    // 0x141319e6c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12087;

    // 0x141319eba: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12159;

    // 0x141319eeb: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v12139;

    // 0x141319f03: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12236;

    // 0x141319f40: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t870;
    *(uint8_t*)0x7fff001fed2e = t871;
    *(uint8_t*)0x7fff001fed2d = t872;
    *(uint8_t*)0x7fff001fed2c = t873;
    *(uint8_t*)0x7fff001fed2b = t874;
    *(uint8_t*)0x7fff001fed2a = t875;
    *(uint8_t*)0x7fff001fed29 = t876;
    *(uint64_t*)0x7fff001fed28 = v12302;

    // 0x141319f84: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t877;
    *(uint8_t*)0x7fff001fee16 = t878;
    *(uint8_t*)0x7fff001fee15 = t879;
    *(uint8_t*)0x7fff001fee14 = t880;
    *(uint8_t*)0x7fff001fee13 = t881;
    *(uint8_t*)0x7fff001fee12 = t882;
    *(uint8_t*)0x7fff001fee11 = t883;
    *(uint64_t*)0x7fff001fee10 = v12368;

    // 0x141319fe0: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t884;
    *(uint8_t*)0x7fff001fed6e = t885;
    *(uint8_t*)0x7fff001fed6d = t886;
    *(uint8_t*)0x7fff001fed6c = t887;
    *(uint8_t*)0x7fff001fed6b = t888;
    *(uint8_t*)0x7fff001fed6a = t889;
    *(uint8_t*)0x7fff001fed69 = t890;
    *(uint64_t*)0x7fff001fed68 = v12074;

    // 0x141319fee: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t891;
    *(uint8_t*)0x7fff001fed36 = t892;
    *(uint8_t*)0x7fff001fed35 = t893;
    *(uint8_t*)0x7fff001fed34 = t894;
    *(uint8_t*)0x7fff001fed33 = t895;
    *(uint8_t*)0x7fff001fed32 = t896;
    *(uint8_t*)0x7fff001fed31 = t897;
    *(uint64_t*)0x7fff001fed30 = v12503;

    // 0x141319ffb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t898;
    *(uint8_t*)0x7fff001fedf6 = t899;
    *(uint8_t*)0x7fff001fedf5 = t900;
    *(uint8_t*)0x7fff001fedf4 = t901;
    *(uint8_t*)0x7fff001fedf3 = t902;
    *(uint8_t*)0x7fff001fedf2 = t903;
    *(uint8_t*)0x7fff001fedf1 = t904;
    *(uint64_t*)0x7fff001fedf0 = v12520;

    // 0x14131a002: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t905;
    *(uint8_t*)0x7fff001fed3e = t906;
    *(uint8_t*)0x7fff001fed3d = t907;
    *(uint8_t*)0x7fff001fed3c = t908;
    *(uint8_t*)0x7fff001fed3b = t909;
    *(uint8_t*)0x7fff001fed3a = t910;
    *(uint8_t*)0x7fff001fed39 = t911;
    *(uint64_t*)0x7fff001fed38 = v12539;

    // 0x14131a023: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v12576;

    // 0x14131a048: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x14131a088: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x14131a09f: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12355;

    // 0x14131a0d7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x68c4ab347337abb8;

    // 0x14131a0e5: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14131a0ee: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12806;

    // 0x14131a124: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xf3;
    *(uint8_t*)0x7fff001fece6 = 0xf1;
    *(uint8_t*)0x7fff001fece5 = 0x71;
    *(uint8_t*)0x7fff001fece4 = 0x1b;
    *(uint8_t*)0x7fff001fece3 = 0xb2;
    *(uint8_t*)0x7fff001fece2 = 0xe4;
    *(uint8_t*)0x7fff001fece1 = 0xaa;
    *(uint64_t*)0x7fff001fece0 = v12877;

    // 0x14131a1dc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t912;
    *(uint8_t*)0x7fff001fed4e = t913;
    *(uint8_t*)0x7fff001fed4d = t914;
    *(uint8_t*)0x7fff001fed4c = t915;
    *(uint8_t*)0x7fff001fed4b = t916;
    *(uint8_t*)0x7fff001fed4a = t917;
    *(uint8_t*)0x7fff001fed49 = t918;
    *(uint64_t*)0x7fff001fed48 = v13088;

    // 0x14131a225: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t919;
    *(uint8_t*)0x7fff001fed46 = t920;
    *(uint8_t*)0x7fff001fed45 = t921;
    *(uint8_t*)0x7fff001fed44 = t922;
    *(uint8_t*)0x7fff001fed43 = t923;
    *(uint8_t*)0x7fff001fed42 = t924;
    *(uint8_t*)0x7fff001fed41 = t925;
    *(uint64_t*)0x7fff001fed40 = v13170;

    // 0x14131a246: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t926;
    *(uint8_t*)0x7fff001fed56 = t927;
    *(uint8_t*)0x7fff001fed55 = t928;
    *(uint8_t*)0x7fff001fed54 = t929;
    *(uint8_t*)0x7fff001fed53 = t930;
    *(uint8_t*)0x7fff001fed52 = t931;
    *(uint8_t*)0x7fff001fed51 = t932;
    *(uint64_t*)0x7fff001fed50 = v13210;

    // 0x14131a255: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0xfa;

    // 0x14131a273: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13268;

    // 0x14131a2bd: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t933;
    *(uint8_t*)0x7fff001fed0e = t934;
    *(uint8_t*)0x7fff001fed0d = t935;
    *(uint8_t*)0x7fff001fed0c = t936;
    *(uint8_t*)0x7fff001fed0b = t937;
    *(uint8_t*)0x7fff001fed0a = t938;
    *(uint8_t*)0x7fff001fed09 = t939;
    *(uint64_t*)0x7fff001fed08 = v13361;

    // 0x14131a33f: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13513;

    // 0x14131a368: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13566;

    // 0x14131a37d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb62303720ae5f312;

    // 0x14131a380: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14131a3bd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1f5d84f1572571de;

    // 0x14131a3c4: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14131a401: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8daf82d3b5f5076d;

    // 0x14131a407: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14131a469: mov ecx, r13d
    *(bytes<0>*)<sym> = t940;

    // 0x14131a477: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13897;

    // 0x14131a482: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t941;
    *(uint8_t*)0x7fff001fed76 = t942;
    *(uint8_t*)0x7fff001fed75 = t943;
    *(uint8_t*)0x7fff001fed74 = t944;
    *(uint8_t*)0x7fff001fed73 = t945;
    *(uint8_t*)0x7fff001fed72 = t946;
    *(uint8_t*)0x7fff001fed71 = t947;
    *(uint64_t*)0x7fff001fed70 = v13919;

    // 0x14131a547: cmp rsi, r12
    *(bytes<0>*)<sym> = v14007;

    // 0x14131a558: cmp rdi, r12
    *(bytes<0>*)<sym> = v14120;

    // 0x14131a571: cmp r15, r10
    *(bytes<0>*)<sym> = v14136;

    // 0x14131a579: cmp r15, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131a59c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14335;

    // 0x14131a66f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14614;

    // 0x14131a67d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14638;

    // 0x14131a695: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14673;

    // 0x14131a6c6: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14728;

    // 0x14131a6d8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t948;
    *(uint8_t*)0x7fff001fed9e = t949;
    *(uint8_t*)0x7fff001fed9d = t950;
    *(uint8_t*)0x7fff001fed9c = t951;
    *(uint8_t*)0x7fff001fed9b = t952;
    *(uint8_t*)0x7fff001fed9a = t953;
    *(uint8_t*)0x7fff001fed99 = t954;
    *(uint64_t*)0x7fff001fed98 = v14752;

    // 0x14131a755: movzx eax, al
    *(bytes<0>*)<sym> = t955;
    *(bytes<0>*)<sym> = t956;

    // 0x14131a766: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t957;
    *(uint8_t*)0x7fff001fedf6 = t958;
    *(uint8_t*)0x7fff001fedf5 = t959;
    *(uint8_t*)0x7fff001fedf4 = t960;
    *(uint8_t*)0x7fff001fedf3 = t961;
    *(uint8_t*)0x7fff001fedf2 = t962;
    *(uint8_t*)0x7fff001fedf1 = t963;
    *(uint64_t*)0x7fff001fedf0 = v14948;

    // 0x14131a796: mov edx, eax
    *(bytes<0>*)<sym> = t964;

    // 0x14131a7cb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15083;

    // 0x14131a7d2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15102;

    // 0x14131a82c: imul esi, dword ptr [rbp - 0x68], 0xe16e0673
    *(bytes<0>*)<sym> = t965;

    // 0x14131a890: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15321;

    // 0x14131a8ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t966;
    *(uint8_t*)0x7fff001fedee = t967;
    *(uint8_t*)0x7fff001feded = t968;
    *(uint8_t*)0x7fff001fedec = t969;
    *(uint8_t*)0x7fff001fedeb = t970;
    *(uint8_t*)0x7fff001fedea = t971;
    *(uint8_t*)0x7fff001fede9 = t972;
    *(uint64_t*)0x7fff001fede8 = v15363;

    // 0x14131a8dd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15422;

    // 0x14131a946: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfffffffffffff800;

    // 0x14131a94e: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x17cb3ad59c;

    // 0x14131a95f: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t973;
    *(uint8_t*)0x7fff001fee46 = t974;
    *(uint8_t*)0x7fff001fee45 = t975;
    *(uint8_t*)0x7fff001fee44 = t976;
    *(uint8_t*)0x7fff001fee43 = t977;
    *(uint8_t*)0x7fff001fee42 = t978;
    *(uint8_t*)0x7fff001fee41 = t979;
    *(uint64_t*)0x7fff001fee40 = v15585;

    // 0x14131a962: mov qword ptr [rdi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t980;
    *(uint8_t*)0x7fff001fee4e = t981;
    *(uint8_t*)0x7fff001fee4d = t982;
    *(uint8_t*)0x7fff001fee4c = t983;
    *(uint8_t*)0x7fff001fee4b = t984;
    *(uint8_t*)0x7fff001fee4a = t985;
    *(uint8_t*)0x7fff001fee49 = t986;
    *(uint64_t*)0x7fff001fee48 = v14506;

    // 0x14131a96d: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t987;
    *(uint8_t*)0x7fff001fee76 = t988;
    *(uint8_t*)0x7fff001fee75 = t989;
    *(uint8_t*)0x7fff001fee74 = t990;
    *(uint8_t*)0x7fff001fee73 = t991;
    *(uint8_t*)0x7fff001fee72 = t992;
    *(uint8_t*)0x7fff001fee71 = t993;
    *(uint64_t*)0x7fff001fee70 = v15609;

    // 0x14131a975: mov qword ptr [rdi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v15622;

    // 0x14131a980: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v15635;

    // 0x14131a984: mov qword ptr [rdi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t994;
    *(uint8_t*)0x7fff001feece = t995;
    *(uint8_t*)0x7fff001feecd = t996;
    *(uint8_t*)0x7fff001feecc = t997;
    *(uint8_t*)0x7fff001feecb = t998;
    *(uint8_t*)0x7fff001feeca = t999;
    *(uint8_t*)0x7fff001feec9 = t1000;
    *(uint64_t*)0x7fff001feec8 = v14862;

    // 0x14131a98f: mov qword ptr [rdi + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t1001;
    *(uint8_t*)0x7fff001feeee = t1002;
    *(uint8_t*)0x7fff001feeed = t1003;
    *(uint8_t*)0x7fff001feeec = t1004;
    *(uint8_t*)0x7fff001feeeb = t1005;
    *(uint8_t*)0x7fff001feeea = t1006;
    *(uint8_t*)0x7fff001feee9 = t1007;
    *(uint64_t*)0x7fff001feee8 = v15659;

    // 0x14131a99a: mov qword ptr [rdi + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v15672;

    // 0x14131a9a5: mov qword ptr [rdi + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v15685;

    // 0x14131a9ac: mov qword ptr [rdi + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t1008;
    *(uint8_t*)0x7fff001fef2e = t1009;
    *(uint8_t*)0x7fff001fef2d = t1010;
    *(uint8_t*)0x7fff001fef2c = t1011;
    *(uint8_t*)0x7fff001fef2b = t1012;
    *(uint8_t*)0x7fff001fef2a = t1013;
    *(uint8_t*)0x7fff001fef29 = t1014;
    *(uint64_t*)0x7fff001fef28 = v15137;

    // 0x14131a9b3: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t1015;
    *(uint8_t*)0x7fff001fef36 = t1016;
    *(uint8_t*)0x7fff001fef35 = t1017;
    *(uint8_t*)0x7fff001fef34 = t1018;
    *(uint8_t*)0x7fff001fef33 = t1019;
    *(uint8_t*)0x7fff001fef32 = t1020;
    *(uint8_t*)0x7fff001fef31 = t1021;
    *(uint64_t*)0x7fff001fef30 = v15297;

    // 0x14131a9c1: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v15720;

    // 0x14131a9cc: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t1022;
    *(uint8_t*)0x7fff001fef46 = t1023;
    *(uint8_t*)0x7fff001fef45 = t1024;
    *(uint8_t*)0x7fff001fef44 = t1025;
    *(uint8_t*)0x7fff001fef43 = t1026;
    *(uint8_t*)0x7fff001fef42 = t1027;
    *(uint8_t*)0x7fff001fef41 = t1028;
    *(uint64_t*)0x7fff001fef40 = v15733;

    // 0x14131a9d3: mov qword ptr [rdi + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v15398;

    // 0x14131a9de: mov qword ptr [rdi + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v15757;

    // 0x14131aa1a: mov qword ptr [rdi + 0x158], r12
    *(uint64_t*)0x7fff001fef98 = v15860;

    // 0x14131aa4b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t1029;
    *(uint8_t*)0x7fff001fee16 = t1030;
    *(uint8_t*)0x7fff001fee15 = t1031;
    *(uint8_t*)0x7fff001fee14 = t1032;
    *(uint8_t*)0x7fff001fee13 = t1033;
    *(uint8_t*)0x7fff001fee12 = t1034;
    *(uint8_t*)0x7fff001fee11 = t1035;
    *(uint64_t*)0x7fff001fee10 = v15900;

    // 0x14131ab11: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t1036;
    *(uint8_t*)0x7fff001fefb6 = t1037;
    *(uint8_t*)0x7fff001fefb5 = t1038;
    *(uint8_t*)0x7fff001fefb4 = t1039;
    *(uint8_t*)0x7fff001fefb3 = t1040;
    *(uint8_t*)0x7fff001fefb2 = t1041;
    *(uint8_t*)0x7fff001fefb1 = t1042;
    *(uint64_t*)0x7fff001fefb0 = v16127;

    // 0x14131ab64: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v16222;

    // 0x14131ab7c: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1043;
    *(uint8_t*)0x7fff001fefe6 = t1044;
    *(uint8_t*)0x7fff001fefe5 = t1045;
    *(uint8_t*)0x7fff001fefe4 = t1046;
    *(uint8_t*)0x7fff001fefe3 = t1047;
    *(uint8_t*)0x7fff001fefe2 = t1048;
    *(uint8_t*)0x7fff001fefe1 = t1049;
    *(uint64_t*)0x7fff001fefe0 = v16251;

    // 0x14131abb9: mov qword ptr [rdx + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t1050;
    *(uint8_t*)0x7fff001fefee = t1051;
    *(uint8_t*)0x7fff001fefed = t1052;
    *(uint8_t*)0x7fff001fefec = t1053;
    *(uint8_t*)0x7fff001fefeb = t1054;
    *(uint8_t*)0x7fff001fefea = t1055;
    *(uint8_t*)0x7fff001fefe9 = t1056;
    *(uint64_t*)0x7fff001fefe8 = v16306;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v16499;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1057;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v2644;
    *(uint8_t*)0x7fff001ff0e6 = v2645;
    *(uint8_t*)0x7fff001ff0e5 = v2646;
    *(uint8_t*)0x7fff001ff0e4 = v2647;
    *(uint8_t*)0x7fff001ff0e3 = v2648;
    *(uint8_t*)0x7fff001ff0e2 = v2649;
    *(uint8_t*)0x7fff001ff0e1 = v2650;
    *(uint8_t*)0x7fff001ff0e0 = v2651;
    *(uint8_t*)0x7fff001ff0df = v16138;
    *(uint8_t*)0x7fff001ff0de = v16139;
    *(uint8_t*)0x7fff001ff0dd = v16140;
    *(uint8_t*)0x7fff001ff0dc = v16141;
    *(uint8_t*)0x7fff001ff0db = v16142;
    *(uint8_t*)0x7fff001ff0da = v16143;
    *(uint8_t*)0x7fff001ff0d9 = v16144;
    *(uint128_t*)0x7fff001ff0d8 = v16585;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1058;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0d7 = v9822;
    *(uint8_t*)0x7fff001ff0d6 = v9823;
    *(uint8_t*)0x7fff001ff0d5 = v9824;
    *(uint8_t*)0x7fff001ff0d4 = v9825;
    *(uint8_t*)0x7fff001ff0d3 = v9826;
    *(uint8_t*)0x7fff001ff0d2 = v9827;
    *(uint8_t*)0x7fff001ff0d1 = v9828;
    *(uint8_t*)0x7fff001ff0d0 = v9829;
    *(uint8_t*)0x7fff001ff0cf = v9811;
    *(uint8_t*)0x7fff001ff0ce = v9812;
    *(uint8_t*)0x7fff001ff0cd = v9813;
    *(uint8_t*)0x7fff001ff0cc = v9814;
    *(uint8_t*)0x7fff001ff0cb = v9815;
    *(uint8_t*)0x7fff001ff0ca = v9816;
    *(uint8_t*)0x7fff001ff0c9 = v9817;
    *(uint128_t*)0x7fff001ff0c8 = v16616;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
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
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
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
    *(bytes<0>*)<sym> = t1059;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2494;
    *(uint8_t*)0x7fff001ff076 = v2495;
    *(uint8_t*)0x7fff001ff075 = v2496;
    *(uint8_t*)0x7fff001ff074 = v2497;
    *(uint8_t*)0x7fff001ff073 = v2498;
    *(uint8_t*)0x7fff001ff072 = v2499;
    *(uint8_t*)0x7fff001ff071 = v2500;
    *(uint8_t*)0x7fff001ff070 = v2501;
    *(uint8_t*)0x7fff001ff06f = v15736;
    *(uint8_t*)0x7fff001ff06e = v15737;
    *(uint8_t*)0x7fff001ff06d = v15738;
    *(uint8_t*)0x7fff001ff06c = v15739;
    *(uint8_t*)0x7fff001ff06b = v15740;
    *(uint8_t*)0x7fff001ff06a = v15741;
    *(uint8_t*)0x7fff001ff069 = v15742;
    *(uint128_t*)0x7fff001ff068 = v16797;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1060;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v15723;
    *(uint8_t*)0x7fff001ff066 = v15724;
    *(uint8_t*)0x7fff001ff065 = v15725;
    *(uint8_t*)0x7fff001ff064 = v15726;
    *(uint8_t*)0x7fff001ff063 = v15727;
    *(uint8_t*)0x7fff001ff062 = v15728;
    *(uint8_t*)0x7fff001ff061 = v15729;
    *(uint8_t*)0x7fff001ff060 = v15730;
    *(uint8_t*)0x7fff001ff05f = v15710;
    *(uint8_t*)0x7fff001ff05e = v15711;
    *(uint8_t*)0x7fff001ff05d = v15712;
    *(uint8_t*)0x7fff001ff05c = v15713;
    *(uint8_t*)0x7fff001ff05b = v15714;
    *(uint8_t*)0x7fff001ff05a = v15715;
    *(uint8_t*)0x7fff001ff059 = v15716;
    *(uint128_t*)0x7fff001ff058 = v16828;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1061;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v15699;
    *(uint8_t*)0x7fff001ff056 = v15700;
    *(uint8_t*)0x7fff001ff055 = v15701;
    *(uint8_t*)0x7fff001ff054 = v15702;
    *(uint8_t*)0x7fff001ff053 = v15703;
    *(uint8_t*)0x7fff001ff052 = v15704;
    *(uint8_t*)0x7fff001ff051 = v15705;
    *(uint8_t*)0x7fff001ff04f = v15688;
    *(uint8_t*)0x7fff001ff04e = v15689;
    *(uint8_t*)0x7fff001ff04d = v15690;
    *(uint8_t*)0x7fff001ff04c = v15691;
    *(uint8_t*)0x7fff001ff04b = v15692;
    *(uint8_t*)0x7fff001ff04a = v15693;
    *(uint8_t*)0x7fff001ff049 = v15694;
    *(uint128_t*)0x7fff001ff048 = v16859;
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
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x40;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x3d;
    *(uint128_t*)0x7fff001ff028 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1062;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v15662;
    *(uint8_t*)0x7fff001ff016 = v15663;
    *(uint8_t*)0x7fff001ff015 = v15664;
    *(uint8_t*)0x7fff001ff014 = v15665;
    *(uint8_t*)0x7fff001ff013 = v15666;
    *(uint8_t*)0x7fff001ff012 = v15667;
    *(uint8_t*)0x7fff001ff011 = v15668;
    *(uint8_t*)0x7fff001ff010 = v15669;
    *(uint8_t*)0x7fff001ff00f = v2285;
    *(uint8_t*)0x7fff001ff00e = v2286;
    *(uint8_t*)0x7fff001ff00d = v2287;
    *(uint8_t*)0x7fff001ff00c = v2288;
    *(uint8_t*)0x7fff001ff00b = v2289;
    *(uint8_t*)0x7fff001ff00a = v2290;
    *(uint8_t*)0x7fff001ff009 = v2291;
    *(uint128_t*)0x7fff001ff008 = v16980;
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
    *(uint128_t*)0x7fff001feff8 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1063;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v15649;
    *(uint8_t*)0x7fff001feff6 = v15650;
    *(uint8_t*)0x7fff001feff5 = v15651;
    *(uint8_t*)0x7fff001feff4 = v15652;
    *(uint8_t*)0x7fff001feff3 = v15653;
    *(uint8_t*)0x7fff001feff2 = v15654;
    *(uint8_t*)0x7fff001feff1 = v15655;
    *(uint8_t*)0x7fff001feff0 = v15656;
    *(uint8_t*)0x7fff001fefef = v2214;
    *(uint8_t*)0x7fff001fefee = v2215;
    *(uint8_t*)0x7fff001fefed = v2216;
    *(uint8_t*)0x7fff001fefec = v2217;
    *(uint8_t*)0x7fff001fefeb = v2218;
    *(uint8_t*)0x7fff001fefea = v2219;
    *(uint8_t*)0x7fff001fefe9 = v2220;
    *(uint128_t*)0x7fff001fefe8 = v17041;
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
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1064;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2143;
    *(uint8_t*)0x7fff001fefa6 = v2144;
    *(uint8_t*)0x7fff001fefa5 = v2145;
    *(uint8_t*)0x7fff001fefa4 = v2146;
    *(uint8_t*)0x7fff001fefa3 = v2147;
    *(uint8_t*)0x7fff001fefa2 = v2148;
    *(uint8_t*)0x7fff001fefa1 = v2149;
    *(uint8_t*)0x7fff001fef9f = v15612;
    *(uint8_t*)0x7fff001fef9e = v15613;
    *(uint8_t*)0x7fff001fef9d = v15614;
    *(uint8_t*)0x7fff001fef9c = v15615;
    *(uint8_t*)0x7fff001fef9b = v15616;
    *(uint8_t*)0x7fff001fef9a = v15617;
    *(uint8_t*)0x7fff001fef99 = v15618;
    *(uint128_t*)0x7fff001fef98 = v17192;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1065;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v15599;
    *(uint8_t*)0x7fff001fef76 = v15600;
    *(uint8_t*)0x7fff001fef75 = v15601;
    *(uint8_t*)0x7fff001fef74 = v15602;
    *(uint8_t*)0x7fff001fef73 = v15603;
    *(uint8_t*)0x7fff001fef72 = v15604;
    *(uint8_t*)0x7fff001fef71 = v15605;
    *(uint8_t*)0x7fff001fef6f = v15588;
    *(uint8_t*)0x7fff001fef6e = v15589;
    *(uint8_t*)0x7fff001fef6d = v15590;
    *(uint8_t*)0x7fff001fef6c = v15591;
    *(uint8_t*)0x7fff001fef6b = v15592;
    *(uint8_t*)0x7fff001fef6a = v15593;
    *(uint8_t*)0x7fff001fef69 = v15594;
    *(uint128_t*)0x7fff001fef68 = v17283;

    // 0x1400f0cbb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef6f = t1066;
    *(uint8_t*)0x7fff001fef6e = t1067;
    *(uint8_t*)0x7fff001fef6d = t1068;
    *(uint8_t*)0x7fff001fef6c = t1069;
    *(uint8_t*)0x7fff001fef6b = t1070;
    *(uint8_t*)0x7fff001fef6a = t1071;
    *(uint8_t*)0x7fff001fef69 = t1072;
    *(uint64_t*)0x7fff001fef68 = v17338;

    // 0x1400f0ccc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff10f = t1073;
    *(uint8_t*)0x7fff001ff10e = t1074;
    *(uint8_t*)0x7fff001ff10d = t1075;
    *(uint8_t*)0x7fff001ff10c = t1076;
    *(uint8_t*)0x7fff001ff10b = t1077;
    *(uint8_t*)0x7fff001ff10a = t1078;
    *(uint8_t*)0x7fff001ff109 = t1079;
    *(uint64_t*)0x7fff001ff108 = v17359;

    // 0x1427b66a5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb94e6009a964aad0;

    // 0x1427b66be: cmp rdx, rcx
    *(bytes<0>*)<sym> = t1080;

    // 0x1427b66cc: mov edi, edx
    *(bytes<0>*)<sym> = t1081;

    // 0x1427b66ce: and edi, ebx
    *(bytes<0>*)<sym> = t1082;

    // 0x1427b67cb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb98479a4231e2685;

    // 0x1427b68ac: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fef6f = t1083;
    *(uint8_t*)0x7fff001fef6e = t1084;
    *(uint8_t*)0x7fff001fef6d = t1085;
    *(uint8_t*)0x7fff001fef6c = t1086;
    *(uint8_t*)0x7fff001fef6b = t1087;
    *(uint8_t*)0x7fff001fef6a = t1088;
    *(uint8_t*)0x7fff001fef69 = t1089;
    *(uint64_t*)0x7fff001fef68 = v18220;

    // 0x1427b68b0: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001ff057 = t1090;
    *(uint8_t*)0x7fff001ff056 = t1091;
    *(uint8_t*)0x7fff001ff055 = t1092;
    *(uint8_t*)0x7fff001ff054 = t1093;
    *(uint8_t*)0x7fff001ff053 = t1094;
    *(uint8_t*)0x7fff001ff052 = t1095;
    *(uint8_t*)0x7fff001ff051 = t1096;
    *(uint64_t*)0x7fff001ff050 = v18298;

    // 0x1427b68c2: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001ff06f = t1097;
    *(uint8_t*)0x7fff001ff06e = t1098;
    *(uint8_t*)0x7fff001ff06d = t1099;
    *(uint8_t*)0x7fff001ff06c = t1100;
    *(uint8_t*)0x7fff001ff06b = t1101;
    *(uint8_t*)0x7fff001ff06a = t1102;
    *(uint8_t*)0x7fff001ff069 = t1103;
    *(uint64_t*)0x7fff001ff068 = v18342;

    // 0x1427b68d0: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001ff0bf = t1104;
    *(uint8_t*)0x7fff001ff0be = t1105;
    *(uint8_t*)0x7fff001ff0bd = t1106;
    *(uint8_t*)0x7fff001ff0bc = t1107;
    *(uint8_t*)0x7fff001ff0bb = t1108;
    *(uint8_t*)0x7fff001ff0ba = t1109;
    *(uint8_t*)0x7fff001ff0b9 = t1110;
    *(uint64_t*)0x7fff001ff0b8 = v18369;

    // 0x1427b68e8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff107 = t1111;
    *(uint8_t*)0x7fff001ff106 = t1112;
    *(uint8_t*)0x7fff001ff105 = t1113;
    *(uint8_t*)0x7fff001ff104 = t1114;
    *(uint8_t*)0x7fff001ff103 = t1115;
    *(uint8_t*)0x7fff001ff102 = t1116;
    *(uint8_t*)0x7fff001ff101 = t1117;
    *(uint64_t*)0x7fff001ff100 = v18398;

    // 0x140397514: call 0x14038d18e
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x1;
    *(uint8_t*)0x7fff001fef63 = 0x40;
    *(uint8_t*)0x7fff001fef62 = 0x39;
    *(uint8_t*)0x7fff001fef61 = 0x75;
    *(uint64_t*)0x7fff001fef60 = 0x140397519;
```
