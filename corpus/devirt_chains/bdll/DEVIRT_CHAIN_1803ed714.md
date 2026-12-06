# Devirtualized pseudocode — chain bdll_1803ed714

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ed714` |
| seed | `0xd0fb5b5f2e676e91` |
| insns_emulated | `4000` |
| expected_insns | `939` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18112cec7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3551 |
| raw mem_writes | 4590 |
| stmts after lifting | 8141 |
| constant-only writes before fold | 4978 |
| constant-only writes after fold  | 4978 |
| byte-stores coalesced | 451 |
| stmts killed by DCE | 4267 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xe9de9b5367c04969
   rcx = 0xc
   rdx = 0x4b627da20c33757e
   r12 = 0xe713bd16c2b6ab51
   r13 = 0x1
   rsp = 0x7fff001fecf8
   rip = 0x18112cecb
```

## CSE common sub-expressions

```
    t1 = (v3347 & v3345)
    t2 = (0x8 + v3343)
    t3 = (v3345 & v3356)
    t4 = (v3365 >> 0x28)
    t5 = zext<?>(v3382)
    t6 = (v3383 << 0x28)
    t7 = (v3358 + v3400)
    t8 = (v3408 + v3391)
    t9 = (v3416 - v2792)
   t10 = zext<?>(v3640)
   t11 = zext<?>(v3643)
   t12 = zext<?>(v3651)
   t13 = zext<?>(v3656)
   t14 = (v3664 >> 0x15)
   t15 = zext<?>(v3673)
   t16 = zext<?>(v3676)
   t17 = zext<?>(v3692)
   t18 = (v3693 << 0x15)
   t19 = (v3657 | v3703)
   t20 = zext<?>(v3717)
   t21 = (v3725 >> 0x2a)
   t22 = zext<?>(v3734)
   t23 = zext<?>(v3737)
   t24 = zext<?>(v3753)
   t25 = (v3754 << 0x2a)
   t26 = (v3710 & v3771)
   t27 = (v3773 | v3764)
   t28 = zext<?>(v3787)
   t29 = (v3795 >> 0x3f)
   t30 = concat(0x3ffffffff, (((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0))
   t31 = concat(0x3ffffffff, ((((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3797)))
   t32 = zext<?>(v3822)
   t33 = (v3823 << 0x3f)
   t34 = ((extract<0:0>((v3780 >> 0x3f)) == 0) ? v3780 : (v3780 & (v3780 - 0x8000000000000000)))
   t35 = (v3833 | v3825)
   t36 = (v3846 & v3842)
   t37 = (v3356 & v3842)
   t38 = (v3343 >> 0x25)
   t39 = zext<?>(v3877)
   t40 = (v3878 << 0x25)
   t41 = (v3886 | v3855)
   t42 = (v3893 - v3835)
   t43 = (v3941 - v3914)
   t44 = (v3933 + v3943)
   t45 = zext<?>(v3967)
   t46 = zext<?>(v3970)
   t47 = zext<?>(v3978)
   t48 = (v3986 >> 0x1e)
   t49 = zext<?>(v4006)
   t50 = zext<?>(v4009)
   t51 = zext<?>(v4025)
   t52 = zext<?>(v4034)
   t53 = (v4026 << 0x1e)
   t54 = (v3979 | v4042)
   t55 = (v4056 >> 0x3c)
   t56 = concat(extract<63:8>(v4058), (extract<7:0>(v4058) + zext<?>(v4067)))
   t57 = (v4217 & v4049)
   t58 = zext<?>(v4227)
   t59 = (v4228 << 0x3c)
   t60 = (v4219 - v3914)
   t61 = (v4237 + v4230)
   t62 = concat(extract<63:8>(v4857), 0x1)
   t63 = concat(extract<63:8>(v4857), 0x0)
   t64 = (v6552 - v6550)
   t65 = (v6572 - v6550)
   t66 = (v6595 + v6587)
   t67 = (v7258 - v7260)
   t68 = (v7276 - v7260)
   t69 = (v7787 * v7785)
   t70 = (v7793 >> 0x20)
   t71 = (v7802 >> 0x3c)
   t72 = (v7795 >> (zext<64>(extract<7:0>(v7804)) & 0x3f))
   t73 = concat(extract<63:8>(v8048), 0x1)
   t74 = zext<?>(v10009)
   t75 = zext<?>(v10012)
   t76 = (v10020 >> 0x19)
   t77 = concat(0x0, ((v10040 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v10048)
   t79 = (v10057 << 0x19)
   t80 = (v10013 | v10059)
   t81 = (v10073 >> 0x32)
   t82 = concat(0x0, ((v10094 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v10098)
   t84 = zext<?>(v10106)
   t85 = (v10115 & v10066)
   t86 = (v10107 << 0x32)
   t87 = (v10117 | v10124)
   t88 = zext<?>(v10140)
   t89 = zext<?>(v10143)
   t90 = zext<?>(v10151)
   t91 = (v10159 >> 0x1f)
   t92 = zext<?>(v10168)
   t93 = zext<?>(v10171)
   t94 = zext<?>(v10187)
   t95 = zext<?>(v10196)
   t96 = (v10188 << 0x1f)
   t97 = (v10152 | v10204)
   t98 = (v10218 >> 0x3e)
   t99 = concat(extract<63:8>(v10220), (extract<7:0>(v10220) + zext<?>(v10229)))
  t100 = (v10243 & v10211)
  t101 = zext<?>(v10253)
  t102 = (v10254 << 0x3e)
  t103 = (v10245 | v10256)
  t104 = (v10272 + v10290)
  t105 = -(v10292)
  t106 = (v10300 + v8583)
  t107 = (v10308 + 0xfffffffffffffed8)
  t108 = (v10324 + v10316)
  t109 = (v10367 * v10405)
  t110 = (0xfff + v10407)
  t111 = (v10411 >> 0x3f)
  t112 = (v10386 + v10405)
  t113 = (v10420 >> 0x3f)
  t114 = zext<?>(v10429)
  t115 = concat(extract<63:8>(v10430), (extract<7:0>(v10422) & extract<7:0>(v10413)))
  t116 = concat(extract<63:8>(v10430), ((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413)))
  t117 = (v10448 ^ v10446)
  t118 = (v10450 * v10446)
  t119 = (v10461 >> 0x3c)
  t120 = (v10470 >> 0x20)
  t121 = (v10472 >> (zext<64>(extract<7:0>(v10463)) & 0x3f))
  t122 = (v10488 ^ v10486)
  t123 = (v10490 * v10486)
  t124 = (v10501 >> 0x3c)
  t125 = (v10510 >> 0x20)
  t126 = (v10512 >> (zext<64>(extract<7:0>(v10503)) & 0x3f))
  t127 = (v10479 ^ v10457)
  t128 = (v10526 * v10446)
  t129 = (v10519 ^ v10497)
  t130 = (v10537 * v10486)
  t131 = (v10544 ^ v10533)
  t132 = (v10555 ^ v10548)
  t133 = (v10566 ^ v10564)
  t134 = (v10568 * v10564)
  t135 = (v10579 >> 0x3c)
  t136 = (v10588 >> 0x20)
  t137 = (v10590 >> (zext<64>(extract<7:0>(v10581)) & 0x3f))
  t138 = (v10597 ^ v10575)
  t139 = (v10604 * v10564)
  t140 = (v10611 ^ v10533)
  t141 = (v10622 ^ v10615)
  t142 = (v10633 ^ v10631)
  t143 = (v10635 * v10631)
  t144 = (v10646 >> 0x3c)
  t145 = (v10655 >> 0x20)
  t146 = (v10657 >> (zext<64>(extract<7:0>(v10648)) & 0x3f))
  t147 = (v10624 | v10557)
  t148 = (v10664 ^ v10642)
  t149 = (v10678 * v10631)
  t150 = (v10685 ^ v10533)
  t151 = (v10696 ^ v10689)
  t152 = (v10263 - v10131)
  t153 = (v10698 | v10671)
  t154 = concat(extract<63:8>(v10430), ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))
  t155 = concat(extract<63:8>(v10557), ((v10722 == 0) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v10557), (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413)))))
  t157 = concat(0x1ff0, (0x54 ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))))
  t158 = concat(0x1ff0, ((0x54 ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))) & extract<7:0>(v10422)))
  t159 = zext<?>(v10753)
  t160 = (v10767 + v10407)
  t161 = (v10775 >> 0x3f)
  t162 = (v10790 >> 0x3f)
  t163 = (v10405 ^ v10799)
  t164 = (v10803 * v10799)
  t165 = (v10814 >> 0x3c)
  t166 = (v10823 >> 0x20)
  t167 = (v10825 >> (zext<64>(extract<7:0>(v10816)) & 0x3f))
  t168 = zext<?>(v10839)
  t169 = concat(extract<63:8>(v10840), (extract<7:0>(v10792) & extract<7:0>(v10783)))
  t170 = concat(extract<63:8>(v10840), ((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783)))
  t171 = (v10832 ^ v10810)
  t172 = (v10856 * v10799)
  t173 = (v10869 ^ v10867)
  t174 = (v10871 * v10867)
  t175 = (v10882 >> 0x3c)
  t176 = (v10891 >> 0x20)
  t177 = (v10893 >> (zext<64>(extract<7:0>(v10884)) & 0x3f))
  t178 = (v10900 ^ v10878)
  t179 = (v10907 * v10867)
  t180 = (v10914 ^ v10863)
  t181 = (v10927 ^ v10925)
  t182 = (v10929 * v10925)
  t183 = (v10940 >> 0x3c)
  t184 = (v10949 >> 0x20)
  t185 = (v10951 >> (zext<64>(extract<7:0>(v10942)) & 0x3f))
  t186 = (v10965 ^ v10918)
  t187 = (v10958 ^ v10936)
  t188 = (v10974 * v10925)
  t189 = (v10981 ^ v10863)
  t190 = (v10992 ^ v10985)
  t191 = (v10994 | v10967)
  t192 = (v11010 ^ v11008)
  t193 = (v11012 * v11008)
  t194 = (v11023 >> 0x3c)
  t195 = (v11032 >> 0x20)
  t196 = (v11034 >> (zext<64>(extract<7:0>(v11025)) & 0x3f))
  t197 = (v11041 ^ v11019)
  t198 = (v11048 * v11008)
  t199 = (v11055 ^ v10863)
  t200 = (v11066 ^ v11059)
  t201 = concat(extract<63:8>(v10754), (((0x54 ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))) & extract<7:0>(v10422)) ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))))
  t202 = (v11068 | v11001)
  t203 = concat(extract<63:8>(v10840), ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))
  t204 = concat(extract<63:8>(v11086), ((v11091 == 0) ? 0x1 : 0x0))
  t205 = concat(extract<63:8>(v11086), (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783)))))
  t206 = concat(0x7fff001ff0, (0x54 ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))))
  t207 = concat(0x7fff001ff0, ((0x54 ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))) & extract<7:0>(v10792)))
  t208 = concat(0x7fff001ff0, (((0x54 ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))) & extract<7:0>(v10792)) ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))))
  t209 = concat(0x7fff001ff0, ((((0x54 ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))) & extract<7:0>(v10792)) ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))) | (((0x54 ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))) & extract<7:0>(v10422)) ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413)))))))
  t210 = zext<?>(v11137)
  t211 = (v11138 * v10326)
  t212 = (v11144 - v10131)
  t213 = (v11146 + v10272)
  t214 = (v10713 + v10131)
  t215 = (v11154 - v10713)
  t216 = (v11172 + v11164)
  t217 = (v11174 + v11140)
  t218 = concat(0x0, (((0x54 ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))) & extract<7:0>(v10422)) ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))))
  t219 = concat(0x35125c557488a3, (((0x54 ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))) & extract<7:0>(v10792)) ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))))
  t220 = (v12629 - v12631)
  t221 = (v12641 + v12631)
  t222 = (v12653 - v12645)
  t223 = -(v12645)
  t224 = zext<?>(v12813)
  t225 = (v12814 - v12645)
  t226 = (v12946 ^ v12973)
  t227 = -(v12982)
  t228 = -(v12975)
  t229 = (v13008 - v13004)
  t230 = (v13018 + v13010)
  t231 = (v12973 ^ v12965)
  t232 = (v13028 + v13010)
  t233 = (v13004 + v12975)
  t234 = (v13260 + v13239)
  t235 = (v13270 + v13239)
  t236 = (v13313 + v13321)
  t237 = (v13428 - v12975)
  t238 = (v12984 - v13447)
  t239 = (v13426 >> 0x3b)
  t240 = (v13479 + v13501)
  t241 = (v12975 + v13493)
  t242 = (v13430 - v13493)
  t243 = (v13589 - v13591)
  t244 = (v13603 + v13591)
  t245 = (v13615 - v13607)
  t246 = -(v13607)
  t247 = (v13501 - v13607)
  t248 = (v13251 + v8940)
  t249 = (v13919 + v13927)
  t250 = (v13929 + v13915)
  t251 = (v14346 * v14344)
  t252 = (v14352 >> 0x20)
  t253 = (v14361 >> 0x3c)
  t254 = (v14354 >> (zext<64>(extract<7:0>(v14363)) & 0x3f))
  t255 = zext<?>(v16586)
  t256 = zext<?>(v16589)
  t257 = zext<?>(v16597)
  t258 = zext<?>(v16602)
  t259 = (v16610 >> 0x1c)
  t260 = zext<?>(v16619)
  t261 = zext<?>(v16622)
  t262 = zext<?>(v16638)
  t263 = (v16639 << 0x1c)
  t264 = (v16603 | v16649)
  t265 = zext<?>(v16663)
  t266 = (v16671 >> 0x38)
  t267 = concat(extract<63:8>(v16673), (extract<7:0>(v16673) + zext<?>(v16682)))
  t268 = zext<?>(v16697)
  t269 = (v16698 << 0x38)
  t270 = (v16656 & v16707)
  t271 = (v16709 - v15892)
  t272 = (v16716 + v16700)
  t273 = zext<?>(v16740)
  t274 = zext<?>(v16743)
  t275 = zext<?>(v16751)
  t276 = (v16759 >> 0x19)
  t277 = zext<?>(v16768)
  t278 = zext<?>(v16771)
  t279 = zext<?>(v16787)
  t280 = zext<?>(v16796)
  t281 = (v16788 << 0x19)
  t282 = (v16752 | v16804)
  t283 = (v16818 >> 0x32)
  t284 = concat(extract<63:16>(v16820), (extract<15:0>(v16820) + zext<?>(v16829)))
  t285 = (v16843 & v16811)
  t286 = zext<?>(v16853)
  t287 = (v16854 << 0x32)
  t288 = (v16845 - v15892)
  t289 = (v16863 + v16856)
  t290 = (v16734 + v15892)
  t291 = (v16871 - v16734)
  t292 = (v16900 - v16734)
  t293 = (v16949 + v16941)
  t294 = (v17388 ^ v17386)
  t295 = (v17390 * v17386)
  t296 = (v17401 >> 0x3c)
  t297 = (v17410 >> 0x20)
  t298 = (v17412 >> (zext<64>(extract<7:0>(v17403)) & 0x3f))
  t299 = (v17428 ^ v17426)
  t300 = (v17430 * v17426)
  t301 = (v17441 >> 0x3c)
  t302 = (v17450 >> 0x20)
  t303 = (v17452 >> (zext<64>(extract<7:0>(v17443)) & 0x3f))
  t304 = (v17419 ^ v17397)
  t305 = (v17466 * v17386)
  t306 = (v17459 ^ v17437)
  t307 = (v17477 * v17426)
  t308 = (v17490 ^ v17488)
  t309 = (v17492 * v17488)
  t310 = (v17503 >> 0x3c)
  t311 = (v17512 >> 0x20)
  t312 = (v17514 >> (zext<64>(extract<7:0>(v17505)) & 0x3f))
  t313 = (v17521 ^ v17499)
  t314 = (v17528 * v17488)
  t315 = (v17535 ^ v17484)
  t316 = (v17548 ^ v17546)
  t317 = (v17550 * v17546)
  t318 = (v17561 >> 0x3c)
  t319 = (v17570 >> 0x20)
  t320 = (v17572 >> (zext<64>(extract<7:0>(v17563)) & 0x3f))
  t321 = (v17586 ^ v17539)
  t322 = (v17579 ^ v17557)
  t323 = (v17595 * v17546)
  t324 = (v17602 ^ v17484)
  t325 = (v17613 ^ v17606)
  t326 = (v17473 ^ v17484)
  t327 = (v17686 + v17668)
  t328 = (v17615 | v17588)
  t329 = concat(0x0, ((v17708 == 1) ? 0x1 : 0x0))
  t330 = (v16584 ^ v17712)
  t331 = (v17714 * v17712)
  t332 = (v17725 >> 0x3c)
  t333 = (v17734 >> 0x20)
  t334 = (v17736 >> (zext<64>(extract<7:0>(v17727)) & 0x3f))
  t335 = (v17743 ^ v17721)
  t336 = (v17750 * v17712)
  t337 = (v17757 ^ v17484)
  t338 = concat(0x0, ((v17776 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v17799)
  t340 = (v17688 * v17807)
  t341 = (v18044 - v18005)
  t342 = (v18046 + 0x20dde)
  t343 = (v18062 + v18005)
  t344 = (v18269 - v18261)
  t345 = (v18279 + v18271)
  t346 = (v18512 - v18301)
  t347 = (v18709 - v18301)
  t348 = (v18798 + v18748)
  t349 = (v18978 - v18970)
  t350 = (v19196 - v18301)
  t351 = (v19230 + v19222)
  t352 = (v18970 + v15154)
  t353 = (v19256 + v19248)
  t354 = (v19300 - v19302)
  t355 = concat(extract<63:8>(v19340), 0x1)
  t356 = concat(extract<63:8>(v19340), 0xc7)
  t357 = (v19379 - v19302)
  t358 = -(v19584)
  t359 = (v19621 - v19619)
  t360 = (v19654 - v19619)
  t361 = (v19735 - v19733)
  t362 = -(v19759)
  t363 = (v20026 + v17668)
  t364 = (v20028 * v19907)
  t365 = (v20036 + v20065)
  t366 = (v20075 - v20067)
  t367 = (v20242 - v20240)
  t368 = -(v20067)
  t369 = (v20295 + v20293)
  t370 = (v20313 + v20305)
  t371 = (v20580 + v19270)
  t372 = (v20814 * v20812)
  t373 = (v20820 >> 0x20)
  t374 = (v20829 >> 0x3c)
  t375 = (v20822 >> (zext<64>(extract<7:0>(v20831)) & 0x3f))
  t376 = (v22062 * v22049)
  t377 = (v22193 ^ v22178)
  t378 = (v22195 * v22178)
  t379 = (v22206 >> 0x3c)
  t380 = (v22215 >> 0x20)
  t381 = (v22217 >> (zext<64>(extract<7:0>(v22208)) & 0x3f))
  t382 = (v22180 ^ v22231)
  t383 = (v22233 * v22231)
  t384 = (v22244 >> 0x3c)
  t385 = (v22253 >> 0x20)
  t386 = (v22255 >> (zext<64>(extract<7:0>(v22246)) & 0x3f))
  t387 = (v22224 ^ v22202)
  t388 = (v22269 * v22178)
  t389 = (v22262 ^ v22240)
  t390 = (v22280 * v22231)
  t391 = (v22287 ^ v22276)
  t392 = (v22309 ^ v22291)
  t393 = (v22318 + v22311)
  t394 = (v22320 ^ v20871)
  t395 = zext<?>(v23001)
  t396 = zext<?>(v23004)
  t397 = zext<?>(v23014)
  t398 = zext<?>(v23017)
  t399 = zext<?>(v23032)
  t400 = zext<?>(v23037)
  t401 = zext<?>(v23047)
  t402 = zext<?>(v23056)
  t403 = (v23064 >> 0x18)
  t404 = zext<?>(v23073)
  t405 = zext<?>(v23076)
  t406 = (v23084 >> 0x18)
  t407 = zext<?>(v23106)
  t408 = zext<?>(v23109)
  t409 = concat(0x0, (((~(v23133) & ~(v23137)) == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v23141)
  t411 = zext<?>(v23144)
  t412 = zext<?>(v23147)
  t413 = zext<?>(v23163)
  t414 = (v23164 << 0x18)
  t415 = (v23057 | v23174)
  t416 = zext<?>(v23188)
  t417 = (v22997 >> 0x30)
  t418 = (v23203 >> 0x30)
  t419 = concat(extract<63:16>(v23196), ((extract<15:0>(v23196) + extract<15:0>(v23207)) + zext<?>(v23216)))
  t420 = concat(0x0, (((~(v23239) & ~(v23243)) == 1) ? 0x1 : 0x0))
  t421 = concat(0x0, ((v23259 == 1) ? 0x1 : 0x0))
  t422 = zext<?>(v23263)
  t423 = zext<?>(v23271)
  t424 = zext<?>(v23279)
  t425 = (v23280 << 0x30)
  t426 = (v23181 & v23295)
  t427 = (v23297 - v23304)
  t428 = (v23306 + v23288)
  t429 = (0x8 + v23322)
  t430 = (v23326 & v23324)
  t431 = (v23350 >> 0x26)
  t432 = zext<?>(v23367)
  t433 = (v23368 << 0x26)
  t434 = (v23376 | v23328)
  t435 = (v23403 - v23383)
  t436 = (v23405 + v23394)
  t437 = (v23421 - v23383)
  t438 = (v23453 + v23445)
  t439 = zext<?>(v23463)
  t440 = zext<?>(v23536)
  t441 = zext<?>(v23543)
  t442 = zext<?>(v23552)
  t443 = zext<?>(v23560)
  t444 = concat(0x0, (((~(v23599) & ~(v23603)) == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v23607)
  t446 = zext<?>(v23616)
  t447 = zext<?>(v23619)
  t448 = zext<?>(v23635)
  t449 = zext<?>(v23644)
  t450 = (v23636 << 0x18)
  t451 = (v23561 | v23652)
  t452 = concat(0x0, (extract<15:0>(v23207) + zext<?>(v23677)))
  t453 = concat(0x0, (((~(v23700) & ~(v23704)) == 1) ? 0x1 : 0x0))
  t454 = concat(0x0, ((v23720 == 1) ? 0x1 : 0x0))
  t455 = zext<?>(v23724)
  t456 = zext<?>(v23732)
  t457 = zext<?>(v23740)
  t458 = (v23659 & v23749)
  t459 = (v23741 << 0x30)
  t460 = (v23751 - v23304)
  t461 = (v23765 + v23758)
  t462 = concat(extract<63:8>(v23833), v18732)
  t463 = concat(extract<63:8>(v23845), (v18732 >> 0x2))
  t464 = concat(extract<63:8>(v23874), (v18732 & 0x7))
  t465 = concat(extract<63:8>(v23835), (v18732 & 0x7))
  t466 = concat(extract<63:8>(v23890), (v18732 >> 0x3))
  t467 = zext<?>(v23899)
  t468 = concat(extract<63:8>(v23900), ((v18732 >> 0x3) & 0x7))
  t469 = concat(extract<63:8>(v23874), 0x0)
  t470 = concat(extract<63:8>(v23833), (v18732 & 0x7))
  t471 = zext<?>(v23961)
  t472 = zext<?>(v23984)
  t473 = concat(extract<63:8>(v23890), ((v18732 >> 0x3) << 0x3))
  t474 = concat(extract<63:8>(v23890), (((v18732 >> 0x3) << 0x3) | (v18732 & 0x7)))
  t475 = concat(extract<63:8>(v23962), ((v18732 >> 0x3) & 0x7))
  t476 = concat(extract<63:8>(v23985), ((v18732 >> 0x3) & 0x7))
  t477 = concat(extract<63:8>(v24026), (v18732 >> 0x6))
  t478 = concat(extract<63:8>(v23464), 0x0)
  t479 = concat(extract<63:8>(v24026), 0x0)
  t480 = concat(extract<63:8>(v23835), 0x1)
  t481 = concat(extract<63:8>(v23835), 0x0)
  t482 = concat(extract<63:8>(v24026), 0x1)
  t483 = concat(0x0, (v18732 >> 0x6))
  t484 = concat(0x0, ((v18732 >> 0x6) << 0x6))
  t485 = concat(extract<63:8>(v23890), ((((v18732 >> 0x3) << 0x3) | (v18732 & 0x7)) & 0x3f))
  t486 = concat(extract<63:8>(v23890), (((((v18732 >> 0x3) << 0x3) | (v18732 & 0x7)) & 0x3f) | ((v18732 >> 0x6) << 0x6)))
  t487 = extract<63:56>(v2059)
  t488 = extract<55:48>(v2059)
  t489 = extract<47:40>(v2059)
  t490 = extract<39:32>(v2059)
  t491 = extract<31:24>(v2059)
  t492 = extract<23:16>(v2059)
  t493 = extract<15:8>(v2059)
  t494 = extract<63:56>(v2050)
  t495 = extract<55:48>(v2050)
  t496 = extract<47:40>(v2050)
  t497 = extract<39:32>(v2050)
  t498 = extract<31:24>(v2050)
  t499 = extract<23:16>(v2050)
  t500 = extract<15:8>(v2050)
  t501 = extract<63:56>(v2056)
  t502 = extract<55:48>(v2056)
  t503 = extract<47:40>(v2056)
  t504 = extract<39:32>(v2056)
  t505 = extract<31:24>(v2056)
  t506 = extract<23:16>(v2056)
  t507 = extract<15:8>(v2056)
  t508 = extract<63:56>(v2048)
  t509 = extract<55:48>(v2048)
  t510 = extract<47:40>(v2048)
  t511 = extract<39:32>(v2048)
  t512 = extract<31:24>(v2048)
  t513 = extract<23:16>(v2048)
  t514 = extract<15:8>(v2048)
  t515 = extract<63:56>(v2049)
  t516 = extract<55:48>(v2049)
  t517 = extract<47:40>(v2049)
  t518 = extract<39:32>(v2049)
  t519 = extract<31:24>(v2049)
  t520 = extract<23:16>(v2049)
  t521 = extract<15:8>(v2049)
  t522 = extract<63:56>(v2055)
  t523 = extract<55:48>(v2055)
  t524 = extract<47:40>(v2055)
  t525 = extract<39:32>(v2055)
  t526 = extract<31:24>(v2055)
  t527 = extract<23:16>(v2055)
  t528 = extract<15:8>(v2055)
  t529 = extract<63:56>(v2054)
  t530 = extract<55:48>(v2054)
  t531 = extract<47:40>(v2054)
  t532 = extract<39:32>(v2054)
  t533 = extract<31:24>(v2054)
  t534 = extract<23:16>(v2054)
  t535 = extract<15:8>(v2054)
  t536 = extract<63:56>(v2051)
  t537 = extract<55:48>(v2051)
  t538 = extract<47:40>(v2051)
  t539 = extract<39:32>(v2051)
  t540 = extract<31:24>(v2051)
  t541 = extract<23:16>(v2051)
  t542 = extract<15:8>(v2051)
  t543 = extract<63:56>(v2247)
  t544 = extract<55:48>(v2247)
  t545 = extract<47:40>(v2247)
  t546 = extract<39:32>(v2247)
  t547 = extract<31:24>(v2247)
  t548 = extract<23:16>(v2247)
  t549 = extract<15:8>(v2247)
  t550 = extract<63:56>(v2058)
  t551 = extract<55:48>(v2058)
  t552 = extract<47:40>(v2058)
  t553 = extract<39:32>(v2058)
  t554 = extract<31:24>(v2058)
  t555 = extract<23:16>(v2058)
  t556 = extract<15:8>(v2058)
  t557 = extract<63:56>(v2053)
  t558 = extract<55:48>(v2053)
  t559 = extract<47:40>(v2053)
  t560 = extract<39:32>(v2053)
  t561 = extract<31:24>(v2053)
  t562 = extract<23:16>(v2053)
  t563 = extract<15:8>(v2053)
  t564 = extract<63:56>(v2057)
  t565 = extract<55:48>(v2057)
  t566 = extract<47:40>(v2057)
  t567 = extract<39:32>(v2057)
  t568 = extract<31:24>(v2057)
  t569 = extract<23:16>(v2057)
  t570 = extract<15:8>(v2057)
  t571 = (v3358 - v3349)
  t572 = (extract<31:0>(v3367) + zext<?>(v3376))
  t573 = extract<31:0>(v3343)
  t574 = (v3640 & 0x1fffff)
  t575 = extract<31:0>((0x8 + v3343))
  t576 = (v3651 & 0x1fffff)
  t577 = extract<31:0>(v3666)
  t578 = (v3673 & 0x1fffff)
  t579 = (v3656 - v3643)
  t580 = (extract<31:0>(v3666) + zext<?>(v3686))
  t581 = (v3692 & 0x1fffff)
  t582 = extract<31:0>(v3727)
  t583 = (v3734 & 0x1fffff)
  t584 = (v3717 - v3676)
  t585 = (extract<31:0>(v3727) + zext<?>(v3747))
  t586 = (v3753 & 0x1fffff)
  t587 = (v3737 - v3787)
  t588 = ((((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3797))
  t589 = zext<?>(v3821)
  t590 = (v3855 - v3848)
  t591 = (extract<31:0>(v3862) + zext<?>(v3871))
  t592 = extract<31:0>(v3844)
  t593 = (v3967 & 0x3fffffff)
  t594 = (v3651 & 0x3fffffff)
  t595 = extract<63:56>(v3844)
  t596 = extract<55:48>(v3844)
  t597 = extract<47:40>(v3844)
  t598 = extract<39:32>(v3844)
  t599 = extract<31:24>(v3844)
  t600 = extract<23:16>(v3844)
  t601 = extract<15:8>(v3844)
  t602 = extract<31:0>(v3999)
  t603 = (v4006 & 0x3fffffff)
  t604 = (v3978 - v3970)
  t605 = (extract<31:0>(v3999) + zext<?>(v4019))
  t606 = (0x3fffffff & v4025)
  t607 = (v4034 - v4009)
  t608 = extract<63:56>(v4086)
  t609 = extract<55:48>(v4086)
  t610 = extract<47:40>(v4086)
  t611 = extract<39:32>(v4086)
  t612 = extract<31:24>(v4086)
  t613 = extract<23:16>(v4086)
  t614 = extract<15:8>(v4086)
  t615 = extract<63:56>(v4099)
  t616 = extract<55:48>(v4099)
  t617 = extract<47:40>(v4099)
  t618 = extract<39:32>(v4099)
  t619 = extract<31:24>(v4099)
  t620 = extract<23:16>(v4099)
  t621 = extract<15:8>(v4099)
  t622 = extract<63:56>(v4112)
  t623 = extract<55:48>(v4112)
  t624 = extract<47:40>(v4112)
  t625 = extract<39:32>(v4112)
  t626 = extract<31:24>(v4112)
  t627 = extract<23:16>(v4112)
  t628 = extract<15:8>(v4112)
  t629 = extract<63:56>(v4125)
  t630 = extract<55:48>(v4125)
  t631 = extract<47:40>(v4125)
  t632 = extract<39:32>(v4125)
  t633 = extract<31:24>(v4125)
  t634 = extract<23:16>(v4125)
  t635 = extract<15:8>(v4125)
  t636 = extract<63:56>(v4138)
  t637 = extract<55:48>(v4138)
  t638 = extract<47:40>(v4138)
  t639 = extract<39:32>(v4138)
  t640 = extract<31:24>(v4138)
  t641 = extract<23:16>(v4138)
  t642 = extract<15:8>(v4138)
  t643 = extract<63:56>(v4151)
  t644 = extract<55:48>(v4151)
  t645 = extract<47:40>(v4151)
  t646 = extract<39:32>(v4151)
  t647 = extract<31:24>(v4151)
  t648 = extract<23:16>(v4151)
  t649 = extract<15:8>(v4151)
  t650 = extract<63:56>(v4177)
  t651 = extract<55:48>(v4177)
  t652 = extract<47:40>(v4177)
  t653 = extract<39:32>(v4177)
  t654 = extract<31:24>(v4177)
  t655 = extract<23:16>(v4177)
  t656 = extract<15:8>(v4177)
  t657 = (extract<7:0>(v4058) + zext<?>(v4067))
  t658 = zext<?>(v4226)
  t659 = extract<63:56>(v4253)
  t660 = extract<55:48>(v4253)
  t661 = extract<47:40>(v4253)
  t662 = extract<39:32>(v4253)
  t663 = extract<31:24>(v4253)
  t664 = extract<23:16>(v4253)
  t665 = extract<15:8>(v4253)
  t666 = extract<63:56>(v6850)
  t667 = extract<55:48>(v6850)
  t668 = extract<47:40>(v6850)
  t669 = extract<39:32>(v6850)
  t670 = extract<31:24>(v6850)
  t671 = extract<23:16>(v6850)
  t672 = extract<15:8>(v6850)
  t673 = extract<63:56>(v6975)
  t674 = extract<55:48>(v6975)
  t675 = extract<47:40>(v6975)
  t676 = extract<39:32>(v6975)
  t677 = extract<31:24>(v6975)
  t678 = extract<23:16>(v6975)
  t679 = extract<15:8>(v6975)
  t680 = extract<63:56>(v7354)
  t681 = extract<55:48>(v7354)
  t682 = extract<47:40>(v7354)
  t683 = extract<39:32>(v7354)
  t684 = extract<31:24>(v7354)
  t685 = extract<23:16>(v7354)
  t686 = extract<15:8>(v7354)
  t687 = extract<63:56>(v7617)
  t688 = extract<55:48>(v7617)
  t689 = extract<47:40>(v7617)
  t690 = extract<39:32>(v7617)
  t691 = extract<31:24>(v7617)
  t692 = extract<23:16>(v7617)
  t693 = extract<15:8>(v7617)
  t694 = extract<63:56>(v7621)
  t695 = extract<55:48>(v7621)
  t696 = extract<47:40>(v7621)
  t697 = extract<39:32>(v7621)
  t698 = extract<31:24>(v7621)
  t699 = extract<23:16>(v7621)
  t700 = extract<15:8>(v7621)
  t701 = extract<63:56>(v7641)
  t702 = extract<55:48>(v7641)
  t703 = extract<47:40>(v7641)
  t704 = extract<39:32>(v7641)
  t705 = extract<31:24>(v7641)
  t706 = extract<23:16>(v7641)
  t707 = extract<15:8>(v7641)
  t708 = extract<63:56>(v7637)
  t709 = extract<55:48>(v7637)
  t710 = extract<47:40>(v7637)
  t711 = extract<39:32>(v7637)
  t712 = extract<31:24>(v7637)
  t713 = extract<23:16>(v7637)
  t714 = extract<15:8>(v7637)
  t715 = extract<63:56>(v7595)
  t716 = extract<55:48>(v7595)
  t717 = extract<47:40>(v7595)
  t718 = extract<39:32>(v7595)
  t719 = extract<31:24>(v7595)
  t720 = extract<23:16>(v7595)
  t721 = extract<15:8>(v7595)
  t722 = extract<63:56>(v7651)
  t723 = extract<55:48>(v7651)
  t724 = extract<47:40>(v7651)
  t725 = extract<39:32>(v7651)
  t726 = extract<31:24>(v7651)
  t727 = extract<23:16>(v7651)
  t728 = extract<15:8>(v7651)
  t729 = extract<63:56>(v7629)
  t730 = extract<55:48>(v7629)
  t731 = extract<47:40>(v7629)
  t732 = extract<39:32>(v7629)
  t733 = extract<31:24>(v7629)
  t734 = extract<23:16>(v7629)
  t735 = extract<15:8>(v7629)
  t736 = extract<63:56>(v7841)
  t737 = extract<55:48>(v7841)
  t738 = extract<47:40>(v7841)
  t739 = extract<39:32>(v7841)
  t740 = extract<31:24>(v7841)
  t741 = extract<23:16>(v7841)
  t742 = extract<15:8>(v7841)
  t743 = extract<63:56>(v7811)
  t744 = extract<55:48>(v7811)
  t745 = extract<47:40>(v7811)
  t746 = extract<39:32>(v7811)
  t747 = extract<31:24>(v7811)
  t748 = extract<23:16>(v7811)
  t749 = extract<15:8>(v7811)
  t750 = extract<63:56>(v7835)
  t751 = extract<55:48>(v7835)
  t752 = extract<47:40>(v7835)
  t753 = extract<39:32>(v7835)
  t754 = extract<31:24>(v7835)
  t755 = extract<23:16>(v7835)
  t756 = extract<15:8>(v7835)
  t757 = extract<63:56>(v7804)
  t758 = extract<55:48>(v7804)
  t759 = extract<47:40>(v7804)
  t760 = extract<39:32>(v7804)
  t761 = extract<31:24>(v7804)
  t762 = extract<23:16>(v7804)
  t763 = extract<15:8>(v7804)
  t764 = extract<63:56>(v7856)
  t765 = extract<55:48>(v7856)
  t766 = extract<47:40>(v7856)
  t767 = extract<39:32>(v7856)
  t768 = extract<31:24>(v7856)
  t769 = extract<23:16>(v7856)
  t770 = extract<15:8>(v7856)
  t771 = extract<63:56>(v7853)
  t772 = extract<55:48>(v7853)
  t773 = extract<47:40>(v7853)
  t774 = extract<39:32>(v7853)
  t775 = extract<31:24>(v7853)
  t776 = extract<23:16>(v7853)
  t777 = extract<15:8>(v7853)
  t778 = extract<63:56>(v7623)
  t779 = extract<55:48>(v7623)
  t780 = extract<47:40>(v7623)
  t781 = extract<39:32>(v7623)
  t782 = extract<31:24>(v7623)
  t783 = extract<23:16>(v7623)
  t784 = extract<15:8>(v7623)
  t785 = extract<63:56>(v8048)
  t786 = extract<55:48>(v8048)
  t787 = extract<47:40>(v8048)
  t788 = extract<39:32>(v8048)
  t789 = extract<31:24>(v8048)
  t790 = extract<23:16>(v8048)
  t791 = extract<15:8>(v8048)
  t792 = extract<63:56>(v7844)
  t793 = extract<55:48>(v7844)
  t794 = extract<47:40>(v7844)
  t795 = extract<39:32>(v7844)
  t796 = extract<31:24>(v7844)
  t797 = extract<23:16>(v7844)
  t798 = extract<15:8>(v7844)
  t799 = extract<63:56>(v7850)
  t800 = extract<55:48>(v7850)
  t801 = extract<47:40>(v7850)
  t802 = extract<39:32>(v7850)
  t803 = extract<31:24>(v7850)
  t804 = extract<23:16>(v7850)
  t805 = extract<15:8>(v7850)
  t806 = extract<63:56>(v7838)
  t807 = extract<55:48>(v7838)
  t808 = extract<47:40>(v7838)
  t809 = extract<39:32>(v7838)
  t810 = extract<31:24>(v7838)
  t811 = extract<23:16>(v7838)
  t812 = extract<15:8>(v7838)
  t813 = extract<63:56>(v8608)
  t814 = extract<55:48>(v8608)
  t815 = extract<47:40>(v8608)
  t816 = extract<39:32>(v8608)
  t817 = extract<31:24>(v8608)
  t818 = extract<23:16>(v8608)
  t819 = extract<15:8>(v8608)
  t820 = extract<63:56>(v8621)
  t821 = extract<55:48>(v8621)
  t822 = extract<47:40>(v8621)
  t823 = extract<39:32>(v8621)
  t824 = extract<31:24>(v8621)
  t825 = extract<23:16>(v8621)
  t826 = extract<15:8>(v8621)
  t827 = extract<63:56>(v8634)
  t828 = extract<55:48>(v8634)
  t829 = extract<47:40>(v8634)
  t830 = extract<39:32>(v8634)
  t831 = extract<31:24>(v8634)
  t832 = extract<23:16>(v8634)
  t833 = extract<15:8>(v8634)
  t834 = extract<63:56>(v8836)
  t835 = extract<55:48>(v8836)
  t836 = extract<47:40>(v8836)
  t837 = extract<39:32>(v8836)
  t838 = extract<31:24>(v8836)
  t839 = extract<23:16>(v8836)
  t840 = extract<15:8>(v8836)
  t841 = extract<63:56>(v8849)
  t842 = extract<55:48>(v8849)
  t843 = extract<47:40>(v8849)
  t844 = extract<39:32>(v8849)
  t845 = extract<31:24>(v8849)
  t846 = extract<23:16>(v8849)
  t847 = extract<15:8>(v8849)
  t848 = extract<63:56>(v8862)
  t849 = extract<55:48>(v8862)
  t850 = extract<47:40>(v8862)
  t851 = extract<39:32>(v8862)
  t852 = extract<31:24>(v8862)
  t853 = extract<23:16>(v8862)
  t854 = extract<15:8>(v8862)
  t855 = extract<63:56>(v8875)
  t856 = extract<55:48>(v8875)
  t857 = extract<47:40>(v8875)
  t858 = extract<39:32>(v8875)
  t859 = extract<31:24>(v8875)
  t860 = extract<23:16>(v8875)
  t861 = extract<15:8>(v8875)
  t862 = extract<63:56>(v8901)
  t863 = extract<55:48>(v8901)
  t864 = extract<47:40>(v8901)
  t865 = extract<39:32>(v8901)
  t866 = extract<31:24>(v8901)
  t867 = extract<23:16>(v8901)
  t868 = extract<15:8>(v8901)
  t869 = extract<63:56>(v8914)
  t870 = extract<55:48>(v8914)
  t871 = extract<47:40>(v8914)
  t872 = extract<39:32>(v8914)
  t873 = extract<31:24>(v8914)
  t874 = extract<23:16>(v8914)
  t875 = extract<15:8>(v8914)
  t876 = extract<63:56>(v8940)
  t877 = extract<55:48>(v8940)
  t878 = extract<47:40>(v8940)
  t879 = extract<39:32>(v8940)
  t880 = extract<31:24>(v8940)
  t881 = extract<23:16>(v8940)
  t882 = extract<15:8>(v8940)
  t883 = extract<31:0>((0x8 + v10007))
  t884 = (0x1ffffff & v10009)
  t885 = (v10012 - 0x8)
  t886 = (extract<31:0>(v10024) + extract<31:0>(v10046))
  t887 = (v10048 & 0x1ffffff)
  t888 = (extract<31:0>(v10096) & extract<31:0>(v10046))
  t889 = (v10098 + extract<31:0>(v10075))
  t890 = extract<31:0>(v10022)
  t891 = (v10140 & 0x7fffffff)
  t892 = (v10009 & 0x7fffffff)
  t893 = extract<31:0>(v10161)
  t894 = (v10168 & 0x7fffffff)
  t895 = (v10151 - v10143)
  t896 = (extract<31:0>(v10161) + zext<?>(v10181))
  t897 = (0x7fffffff & v10187)
  t898 = (v10196 - v10171)
  t899 = (extract<7:0>(v10220) + zext<?>(v10229))
  t900 = zext<?>(v10252)
  t901 = extract<63:56>(v10326)
  t902 = extract<55:48>(v10326)
  t903 = extract<47:40>(v10326)
  t904 = extract<39:32>(v10326)
  t905 = extract<31:24>(v10326)
  t906 = extract<23:16>(v10326)
  t907 = extract<15:8>(v10326)
  t908 = extract<31:0>(v10422)
  t909 = extract<31:0>(v10746)
  t910 = extract<31:0>(v10792)
  t911 = ((((0x54 ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))) & extract<7:0>(v10792)) ^ (((v11091 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10792) & extract<7:0>(v10783)) ^ extract<7:0>(v10783))))) | (((0x54 ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))) & extract<7:0>(v10422)) ^ (((v10722 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v10422) & extract<7:0>(v10413)) ^ extract<7:0>(v10413))))))
  t912 = zext<?>(v11136)
  t913 = extract<63:56>(v11540)
  t914 = extract<55:48>(v11540)
  t915 = extract<47:40>(v11540)
  t916 = extract<39:32>(v11540)
  t917 = extract<31:24>(v11540)
  t918 = extract<23:16>(v11540)
  t919 = extract<15:8>(v11540)
  t920 = (extract<31:0>(v12811) & 0x8dbaac4d)
  t921 = extract<63:56>(v12903)
  t922 = extract<55:48>(v12903)
  t923 = extract<47:40>(v12903)
  t924 = extract<39:32>(v12903)
  t925 = extract<31:24>(v12903)
  t926 = extract<23:16>(v12903)
  t927 = extract<15:8>(v12903)
  t928 = extract<63:56>(v13109)
  t929 = extract<55:48>(v13109)
  t930 = extract<47:40>(v13109)
  t931 = extract<39:32>(v13109)
  t932 = extract<31:24>(v13109)
  t933 = extract<23:16>(v13109)
  t934 = extract<15:8>(v13109)
  t935 = extract<63:56>(v13568)
  t936 = extract<55:48>(v13568)
  t937 = extract<47:40>(v13568)
  t938 = extract<39:32>(v13568)
  t939 = extract<31:24>(v13568)
  t940 = extract<23:16>(v13568)
  t941 = extract<15:8>(v13568)
  t942 = extract<63:56>(v13725)
  t943 = extract<55:48>(v13725)
  t944 = extract<47:40>(v13725)
  t945 = extract<39:32>(v13725)
  t946 = extract<31:24>(v13725)
  t947 = extract<23:16>(v13725)
  t948 = extract<15:8>(v13725)
  t949 = extract<63:56>(v13937)
  t950 = extract<55:48>(v13937)
  t951 = extract<47:40>(v13937)
  t952 = extract<39:32>(v13937)
  t953 = extract<31:24>(v13937)
  t954 = extract<23:16>(v13937)
  t955 = extract<15:8>(v13937)
  t956 = extract<63:56>(v14176)
  t957 = extract<55:48>(v14176)
  t958 = extract<47:40>(v14176)
  t959 = extract<39:32>(v14176)
  t960 = extract<31:24>(v14176)
  t961 = extract<23:16>(v14176)
  t962 = extract<15:8>(v14176)
  t963 = extract<63:56>(v14180)
  t964 = extract<55:48>(v14180)
  t965 = extract<47:40>(v14180)
  t966 = extract<39:32>(v14180)
  t967 = extract<31:24>(v14180)
  t968 = extract<23:16>(v14180)
  t969 = extract<15:8>(v14180)
  t970 = extract<63:56>(v14200)
  t971 = extract<55:48>(v14200)
  t972 = extract<47:40>(v14200)
  t973 = extract<39:32>(v14200)
  t974 = extract<31:24>(v14200)
  t975 = extract<23:16>(v14200)
  t976 = extract<15:8>(v14200)
  t977 = extract<63:56>(v14196)
  t978 = extract<55:48>(v14196)
  t979 = extract<47:40>(v14196)
  t980 = extract<39:32>(v14196)
  t981 = extract<31:24>(v14196)
  t982 = extract<23:16>(v14196)
  t983 = extract<15:8>(v14196)
  t984 = extract<63:56>(v14154)
  t985 = extract<55:48>(v14154)
  t986 = extract<47:40>(v14154)
  t987 = extract<39:32>(v14154)
  t988 = extract<31:24>(v14154)
  t989 = extract<23:16>(v14154)
  t990 = extract<15:8>(v14154)
  t991 = extract<63:56>(v14210)
  t992 = extract<55:48>(v14210)
  t993 = extract<47:40>(v14210)
  t994 = extract<39:32>(v14210)
  t995 = extract<31:24>(v14210)
  t996 = extract<23:16>(v14210)
  t997 = extract<15:8>(v14210)
  t998 = extract<63:56>(v14188)
  t999 = extract<55:48>(v14188)
  t1000 = extract<47:40>(v14188)
  t1001 = extract<39:32>(v14188)
  t1002 = extract<31:24>(v14188)
  t1003 = extract<23:16>(v14188)
  t1004 = extract<15:8>(v14188)
  t1005 = extract<63:56>(v14400)
  t1006 = extract<55:48>(v14400)
  t1007 = extract<47:40>(v14400)
  t1008 = extract<39:32>(v14400)
  t1009 = extract<31:24>(v14400)
  t1010 = extract<23:16>(v14400)
  t1011 = extract<15:8>(v14400)
  t1012 = extract<63:56>(v14370)
  t1013 = extract<55:48>(v14370)
  t1014 = extract<47:40>(v14370)
  t1015 = extract<39:32>(v14370)
  t1016 = extract<31:24>(v14370)
  t1017 = extract<23:16>(v14370)
  t1018 = extract<15:8>(v14370)
  t1019 = extract<63:56>(v14394)
  t1020 = extract<55:48>(v14394)
  t1021 = extract<47:40>(v14394)
  t1022 = extract<39:32>(v14394)
  t1023 = extract<31:24>(v14394)
  t1024 = extract<23:16>(v14394)
  t1025 = extract<15:8>(v14394)
  t1026 = extract<63:56>(v14363)
  t1027 = extract<55:48>(v14363)
  t1028 = extract<47:40>(v14363)
  t1029 = extract<39:32>(v14363)
  t1030 = extract<31:24>(v14363)
  t1031 = extract<23:16>(v14363)
  t1032 = extract<15:8>(v14363)
  t1033 = extract<63:56>(v14415)
  t1034 = extract<55:48>(v14415)
  t1035 = extract<47:40>(v14415)
  t1036 = extract<39:32>(v14415)
  t1037 = extract<31:24>(v14415)
  t1038 = extract<23:16>(v14415)
  t1039 = extract<15:8>(v14415)
  t1040 = extract<63:56>(v14412)
  t1041 = extract<55:48>(v14412)
  t1042 = extract<47:40>(v14412)
  t1043 = extract<39:32>(v14412)
  t1044 = extract<31:24>(v14412)
  t1045 = extract<23:16>(v14412)
  t1046 = extract<15:8>(v14412)
  t1047 = extract<63:56>(v14182)
  t1048 = extract<55:48>(v14182)
  t1049 = extract<47:40>(v14182)
  t1050 = extract<39:32>(v14182)
  t1051 = extract<31:24>(v14182)
  t1052 = extract<23:16>(v14182)
  t1053 = extract<15:8>(v14182)
  t1054 = extract<63:56>(v14607)
  t1055 = extract<55:48>(v14607)
  t1056 = extract<47:40>(v14607)
  t1057 = extract<39:32>(v14607)
  t1058 = extract<31:24>(v14607)
  t1059 = extract<23:16>(v14607)
  t1060 = extract<15:8>(v14607)
  t1061 = extract<63:56>(v14403)
  t1062 = extract<55:48>(v14403)
  t1063 = extract<47:40>(v14403)
  t1064 = extract<39:32>(v14403)
  t1065 = extract<31:24>(v14403)
  t1066 = extract<23:16>(v14403)
  t1067 = extract<15:8>(v14403)
  t1068 = extract<63:56>(v14409)
  t1069 = extract<55:48>(v14409)
  t1070 = extract<47:40>(v14409)
  t1071 = extract<39:32>(v14409)
  t1072 = extract<31:24>(v14409)
  t1073 = extract<23:16>(v14409)
  t1074 = extract<15:8>(v14409)
  t1075 = extract<63:56>(v14397)
  t1076 = extract<55:48>(v14397)
  t1077 = extract<47:40>(v14397)
  t1078 = extract<39:32>(v14397)
  t1079 = extract<31:24>(v14397)
  t1080 = extract<23:16>(v14397)
  t1081 = extract<15:8>(v14397)
  t1082 = extract<63:56>(v15167)
  t1083 = extract<55:48>(v15167)
  t1084 = extract<47:40>(v15167)
  t1085 = extract<39:32>(v15167)
  t1086 = extract<31:24>(v15167)
  t1087 = extract<23:16>(v15167)
  t1088 = extract<15:8>(v15167)
  t1089 = extract<63:56>(v15180)
  t1090 = extract<55:48>(v15180)
  t1091 = extract<47:40>(v15180)
  t1092 = extract<39:32>(v15180)
  t1093 = extract<31:24>(v15180)
  t1094 = extract<23:16>(v15180)
  t1095 = extract<15:8>(v15180)
  t1096 = extract<63:56>(v15313)
  t1097 = extract<55:48>(v15313)
  t1098 = extract<47:40>(v15313)
  t1099 = extract<39:32>(v15313)
  t1100 = extract<31:24>(v15313)
  t1101 = extract<23:16>(v15313)
  t1102 = extract<15:8>(v15313)
  t1103 = extract<63:56>(v15343)
  t1104 = extract<55:48>(v15343)
  t1105 = extract<47:40>(v15343)
  t1106 = extract<39:32>(v15343)
  t1107 = extract<31:24>(v15343)
  t1108 = extract<23:16>(v15343)
  t1109 = extract<15:8>(v15343)
  t1110 = extract<63:56>(v15356)
  t1111 = extract<55:48>(v15356)
  t1112 = extract<47:40>(v15356)
  t1113 = extract<39:32>(v15356)
  t1114 = extract<31:24>(v15356)
  t1115 = extract<23:16>(v15356)
  t1116 = extract<15:8>(v15356)
  t1117 = extract<63:56>(v15369)
  t1118 = extract<55:48>(v15369)
  t1119 = extract<47:40>(v15369)
  t1120 = extract<39:32>(v15369)
  t1121 = extract<31:24>(v15369)
  t1122 = extract<23:16>(v15369)
  t1123 = extract<15:8>(v15369)
  t1124 = extract<63:56>(v15395)
  t1125 = extract<55:48>(v15395)
  t1126 = extract<47:40>(v15395)
  t1127 = extract<39:32>(v15395)
  t1128 = extract<31:24>(v15395)
  t1129 = extract<23:16>(v15395)
  t1130 = extract<15:8>(v15395)
  t1131 = extract<63:56>(v15408)
  t1132 = extract<55:48>(v15408)
  t1133 = extract<47:40>(v15408)
  t1134 = extract<39:32>(v15408)
  t1135 = extract<31:24>(v15408)
  t1136 = extract<23:16>(v15408)
  t1137 = extract<15:8>(v15408)
  t1138 = extract<63:56>(v15460)
  t1139 = extract<55:48>(v15460)
  t1140 = extract<47:40>(v15460)
  t1141 = extract<39:32>(v15460)
  t1142 = extract<31:24>(v15460)
  t1143 = extract<23:16>(v15460)
  t1144 = extract<15:8>(v15460)
  t1145 = extract<31:0>(v16584)
  t1146 = (v16586 & 0xfffffff)
  t1147 = extract<31:0>((0x8 + v16584))
  t1148 = (v16597 & 0xfffffff)
  t1149 = extract<31:0>(v16612)
  t1150 = (v16619 & 0xfffffff)
  t1151 = (v16602 - v16589)
  t1152 = (extract<31:0>(v16612) + zext<?>(v16632))
  t1153 = (v16638 & 0xfffffff)
  t1154 = (v16663 - v16622)
  t1155 = (extract<7:0>(v16673) + zext<?>(v16682))
  t1156 = zext<?>(v16696)
  t1157 = (v16740 & 0x1ffffff)
  t1158 = (v16597 & 0x1ffffff)
  t1159 = extract<31:0>(v16761)
  t1160 = (v16768 & 0x1ffffff)
  t1161 = (v16751 - v16743)
  t1162 = (extract<31:0>(v16761) + zext<?>(v16781))
  t1163 = (0x1ffffff & v16787)
  t1164 = (v16796 - v16771)
  t1165 = (extract<15:0>(v16820) + zext<?>(v16829))
  t1166 = zext<?>(v16852)
  t1167 = extract<63:56>(v16922)
  t1168 = extract<55:48>(v16922)
  t1169 = extract<47:40>(v16922)
  t1170 = extract<39:32>(v16922)
  t1171 = extract<31:24>(v16922)
  t1172 = extract<23:16>(v16922)
  t1173 = extract<15:8>(v16922)
  t1174 = extract<63:56>(v17668)
  t1175 = extract<55:48>(v17668)
  t1176 = extract<47:40>(v17668)
  t1177 = extract<39:32>(v17668)
  t1178 = extract<31:24>(v17668)
  t1179 = extract<23:16>(v17668)
  t1180 = extract<15:8>(v17668)
  t1181 = (v17761 - v17768)
  t1182 = (extract<31:0>(v17797) & extract<31:0>(v17710))
  t1183 = extract<63:56>(v17800)
  t1184 = extract<55:48>(v17800)
  t1185 = extract<47:40>(v17800)
  t1186 = extract<39:32>(v17800)
  t1187 = extract<31:24>(v17799)
  t1188 = extract<23:16>(v17799)
  t1189 = extract<15:8>(v17799)
  t1190 = extract<63:56>(v18301)
  t1191 = extract<55:48>(v18301)
  t1192 = extract<47:40>(v18301)
  t1193 = extract<39:32>(v18301)
  t1194 = extract<31:24>(v18301)
  t1195 = extract<23:16>(v18301)
  t1196 = extract<15:8>(v18301)
  t1197 = extract<63:56>(v19270)
  t1198 = extract<55:48>(v19270)
  t1199 = extract<47:40>(v19270)
  t1200 = extract<39:32>(v19270)
  t1201 = extract<31:24>(v19270)
  t1202 = extract<23:16>(v19270)
  t1203 = extract<15:8>(v19270)
  t1204 = extract<63:56>(v19340)
  t1205 = extract<55:48>(v19340)
  t1206 = extract<47:40>(v19340)
  t1207 = extract<39:32>(v19340)
  t1208 = extract<31:24>(v19340)
  t1209 = extract<23:16>(v19340)
  t1210 = extract<15:8>(v19340)
  t1211 = extract<63:56>(v19443)
  t1212 = extract<55:48>(v19443)
  t1213 = extract<47:40>(v19443)
  t1214 = extract<39:32>(v19443)
  t1215 = extract<31:24>(v19443)
  t1216 = extract<23:16>(v19443)
  t1217 = extract<15:8>(v19443)
  t1218 = extract<63:56>(v19600)
  t1219 = extract<55:48>(v19600)
  t1220 = extract<47:40>(v19600)
  t1221 = extract<39:32>(v19600)
  t1222 = extract<31:24>(v19600)
  t1223 = extract<23:16>(v19600)
  t1224 = extract<15:8>(v19600)
  t1225 = extract<63:56>(v19635)
  t1226 = extract<55:48>(v19635)
  t1227 = extract<47:40>(v19635)
  t1228 = extract<39:32>(v19635)
  t1229 = extract<31:24>(v19635)
  t1230 = extract<23:16>(v19635)
  t1231 = extract<15:8>(v19635)
  t1232 = extract<63:56>(v19679)
  t1233 = extract<55:48>(v19679)
  t1234 = extract<47:40>(v19679)
  t1235 = extract<39:32>(v19679)
  t1236 = extract<31:24>(v19679)
  t1237 = extract<23:16>(v19679)
  t1238 = extract<15:8>(v19679)
  t1239 = extract<63:56>(v19757)
  t1240 = extract<55:48>(v19757)
  t1241 = extract<47:40>(v19757)
  t1242 = extract<39:32>(v19757)
  t1243 = extract<31:24>(v19757)
  t1244 = extract<23:16>(v19757)
  t1245 = extract<15:8>(v19757)
  t1246 = extract<63:56>(v19783)
  t1247 = extract<55:48>(v19783)
  t1248 = extract<47:40>(v19783)
  t1249 = extract<39:32>(v19783)
  t1250 = extract<31:24>(v19783)
  t1251 = extract<23:16>(v19783)
  t1252 = extract<15:8>(v19783)
  t1253 = extract<63:56>(v20256)
  t1254 = extract<55:48>(v20256)
  t1255 = extract<47:40>(v20256)
  t1256 = extract<39:32>(v20256)
  t1257 = extract<31:24>(v20256)
  t1258 = extract<23:16>(v20256)
  t1259 = extract<15:8>(v20256)
  t1260 = extract<63:56>(v20327)
  t1261 = extract<55:48>(v20327)
  t1262 = extract<47:40>(v20327)
  t1263 = extract<39:32>(v20327)
  t1264 = extract<31:24>(v20327)
  t1265 = extract<23:16>(v20327)
  t1266 = extract<15:8>(v20327)
  t1267 = extract<63:56>(v20644)
  t1268 = extract<55:48>(v20644)
  t1269 = extract<47:40>(v20644)
  t1270 = extract<39:32>(v20644)
  t1271 = extract<31:24>(v20644)
  t1272 = extract<23:16>(v20644)
  t1273 = extract<15:8>(v20644)
  t1274 = extract<63:56>(v20648)
  t1275 = extract<55:48>(v20648)
  t1276 = extract<47:40>(v20648)
  t1277 = extract<39:32>(v20648)
  t1278 = extract<31:24>(v20648)
  t1279 = extract<23:16>(v20648)
  t1280 = extract<15:8>(v20648)
  t1281 = extract<63:56>(v20668)
  t1282 = extract<55:48>(v20668)
  t1283 = extract<47:40>(v20668)
  t1284 = extract<39:32>(v20668)
  t1285 = extract<31:24>(v20668)
  t1286 = extract<23:16>(v20668)
  t1287 = extract<15:8>(v20668)
  t1288 = extract<63:56>(v20664)
  t1289 = extract<55:48>(v20664)
  t1290 = extract<47:40>(v20664)
  t1291 = extract<39:32>(v20664)
  t1292 = extract<31:24>(v20664)
  t1293 = extract<23:16>(v20664)
  t1294 = extract<15:8>(v20664)
  t1295 = extract<63:56>(v20622)
  t1296 = extract<55:48>(v20622)
  t1297 = extract<47:40>(v20622)
  t1298 = extract<39:32>(v20622)
  t1299 = extract<31:24>(v20622)
  t1300 = extract<23:16>(v20622)
  t1301 = extract<15:8>(v20622)
  t1302 = extract<63:56>(v20678)
  t1303 = extract<55:48>(v20678)
  t1304 = extract<47:40>(v20678)
  t1305 = extract<39:32>(v20678)
  t1306 = extract<31:24>(v20678)
  t1307 = extract<23:16>(v20678)
  t1308 = extract<15:8>(v20678)
  t1309 = extract<63:56>(v20656)
  t1310 = extract<55:48>(v20656)
  t1311 = extract<47:40>(v20656)
  t1312 = extract<39:32>(v20656)
  t1313 = extract<31:24>(v20656)
  t1314 = extract<23:16>(v20656)
  t1315 = extract<15:8>(v20656)
  t1316 = extract<63:56>(v20868)
  t1317 = extract<55:48>(v20868)
  t1318 = extract<47:40>(v20868)
  t1319 = extract<39:32>(v20868)
  t1320 = extract<31:24>(v20868)
  t1321 = extract<23:16>(v20868)
  t1322 = extract<15:8>(v20868)
  t1323 = extract<63:56>(v20838)
  t1324 = extract<55:48>(v20838)
  t1325 = extract<47:40>(v20838)
  t1326 = extract<39:32>(v20838)
  t1327 = extract<31:24>(v20838)
  t1328 = extract<23:16>(v20838)
  t1329 = extract<15:8>(v20838)
  t1330 = extract<63:56>(v20862)
  t1331 = extract<55:48>(v20862)
  t1332 = extract<47:40>(v20862)
  t1333 = extract<39:32>(v20862)
  t1334 = extract<31:24>(v20862)
  t1335 = extract<23:16>(v20862)
  t1336 = extract<15:8>(v20862)
  t1337 = extract<63:56>(v20831)
  t1338 = extract<55:48>(v20831)
  t1339 = extract<47:40>(v20831)
  t1340 = extract<39:32>(v20831)
  t1341 = extract<31:24>(v20831)
  t1342 = extract<23:16>(v20831)
  t1343 = extract<15:8>(v20831)
  t1344 = extract<63:56>(v20883)
  t1345 = extract<55:48>(v20883)
  t1346 = extract<47:40>(v20883)
  t1347 = extract<39:32>(v20883)
  t1348 = extract<31:24>(v20883)
  t1349 = extract<23:16>(v20883)
  t1350 = extract<15:8>(v20883)
  t1351 = extract<63:56>(v20880)
  t1352 = extract<55:48>(v20880)
  t1353 = extract<47:40>(v20880)
  t1354 = extract<39:32>(v20880)
  t1355 = extract<31:24>(v20880)
  t1356 = extract<23:16>(v20880)
  t1357 = extract<15:8>(v20880)
  t1358 = extract<63:56>(v20650)
  t1359 = extract<55:48>(v20650)
  t1360 = extract<47:40>(v20650)
  t1361 = extract<39:32>(v20650)
  t1362 = extract<31:24>(v20650)
  t1363 = extract<23:16>(v20650)
  t1364 = extract<15:8>(v20650)
  t1365 = extract<63:56>(v21075)
  t1366 = extract<55:48>(v21075)
  t1367 = extract<47:40>(v21075)
  t1368 = extract<39:32>(v21075)
  t1369 = extract<31:24>(v21075)
  t1370 = extract<23:16>(v21075)
  t1371 = extract<15:8>(v21075)
  t1372 = extract<63:56>(v20871)
  t1373 = extract<55:48>(v20871)
  t1374 = extract<47:40>(v20871)
  t1375 = extract<39:32>(v20871)
  t1376 = extract<31:24>(v20871)
  t1377 = extract<23:16>(v20871)
  t1378 = extract<15:8>(v20871)
  t1379 = extract<63:56>(v20877)
  t1380 = extract<55:48>(v20877)
  t1381 = extract<47:40>(v20877)
  t1382 = extract<39:32>(v20877)
  t1383 = extract<31:24>(v20877)
  t1384 = extract<23:16>(v20877)
  t1385 = extract<15:8>(v20877)
  t1386 = extract<63:56>(v20865)
  t1387 = extract<55:48>(v20865)
  t1388 = extract<47:40>(v20865)
  t1389 = extract<39:32>(v20865)
  t1390 = extract<31:24>(v20865)
  t1391 = extract<23:16>(v20865)
  t1392 = extract<15:8>(v20865)
  t1393 = extract<63:56>(v22049)
  t1394 = extract<55:48>(v22049)
  t1395 = extract<47:40>(v22049)
  t1396 = extract<39:32>(v22049)
  t1397 = extract<31:24>(v22049)
  t1398 = extract<23:16>(v22049)
  t1399 = extract<15:8>(v22049)
  t1400 = extract<63:56>(v22068)
  t1401 = extract<55:48>(v22068)
  t1402 = extract<47:40>(v22068)
  t1403 = extract<39:32>(v22068)
  t1404 = extract<31:24>(v22068)
  t1405 = extract<23:16>(v22068)
  t1406 = extract<15:8>(v22068)
  t1407 = extract<63:56>(v22291)
  t1408 = extract<55:48>(v22291)
  t1409 = extract<47:40>(v22291)
  t1410 = extract<39:32>(v22291)
  t1411 = extract<31:24>(v22291)
  t1412 = extract<23:16>(v22291)
  t1413 = extract<15:8>(v22291)
  t1414 = extract<63:56>(v22328)
  t1415 = extract<55:48>(v22328)
  t1416 = extract<47:40>(v22328)
  t1417 = extract<39:32>(v22328)
  t1418 = extract<31:24>(v22328)
  t1419 = extract<23:16>(v22328)
  t1420 = extract<15:8>(v22328)
  t1421 = extract<63:56>(v22386)
  t1422 = extract<55:48>(v22386)
  t1423 = extract<47:40>(v22386)
  t1424 = extract<39:32>(v22386)
  t1425 = extract<31:24>(v22386)
  t1426 = extract<23:16>(v22386)
  t1427 = extract<15:8>(v22386)
  t1428 = extract<63:56>(v22399)
  t1429 = extract<55:48>(v22399)
  t1430 = extract<47:40>(v22399)
  t1431 = extract<39:32>(v22399)
  t1432 = extract<31:24>(v22399)
  t1433 = extract<23:16>(v22399)
  t1434 = extract<15:8>(v22399)
  t1435 = extract<63:56>(v22412)
  t1436 = extract<55:48>(v22412)
  t1437 = extract<47:40>(v22412)
  t1438 = extract<39:32>(v22412)
  t1439 = extract<31:24>(v22412)
  t1440 = extract<23:16>(v22412)
  t1441 = extract<15:8>(v22412)
  t1442 = extract<63:56>(v22425)
  t1443 = extract<55:48>(v22425)
  t1444 = extract<47:40>(v22425)
  t1445 = extract<39:32>(v22425)
  t1446 = extract<31:24>(v22425)
  t1447 = extract<23:16>(v22425)
  t1448 = extract<15:8>(v22425)
  t1449 = extract<63:56>(v22438)
  t1450 = extract<55:48>(v22438)
  t1451 = extract<47:40>(v22438)
  t1452 = extract<39:32>(v22438)
  t1453 = extract<31:24>(v22438)
  t1454 = extract<23:16>(v22438)
  t1455 = extract<15:8>(v22438)
  t1456 = extract<63:56>(v22451)
  t1457 = extract<55:48>(v22451)
  t1458 = extract<47:40>(v22451)
  t1459 = extract<39:32>(v22451)
  t1460 = extract<31:24>(v22451)
  t1461 = extract<23:16>(v22451)
  t1462 = extract<15:8>(v22451)
  t1463 = extract<63:56>(v22477)
  t1464 = extract<55:48>(v22477)
  t1465 = extract<47:40>(v22477)
  t1466 = extract<39:32>(v22477)
  t1467 = extract<31:24>(v22477)
  t1468 = extract<23:16>(v22477)
  t1469 = extract<15:8>(v22477)
  t1470 = extract<31:0>(v22997)
  t1471 = (v23001 & 0xffffff)
  t1472 = extract<31:0>(v23012)
  t1473 = (v23014 & 0xffffff)
  t1474 = extract<31:24>(v23017)
  t1475 = extract<23:16>(v23017)
  t1476 = extract<15:8>(v23017)
  t1477 = extract<7:0>(v23017)
  t1478 = extract<31:0>((v22997 + v23012))
  t1479 = (v23032 & 0xffffff)
  t1480 = (v23032 + 0x80)
  t1481 = (v23047 & 0xffffff)
  t1482 = extract<31:0>(v23066)
  t1483 = (v23073 & 0xffffff)
  t1484 = extract<31:0>(v23088)
  t1485 = (v23106 & 0xffffff)
  t1486 = extract<31:24>(v23109)
  t1487 = extract<23:16>(v23109)
  t1488 = extract<15:8>(v23109)
  t1489 = (v23004 - v23037)
  t1490 = extract<31:0>((v23139 + v23088))
  t1491 = extract<31:0>((v23142 + v23066))
  t1492 = (v23144 & 0xffffff)
  t1493 = (v23056 - v23037)
  t1494 = ((extract<31:0>(v23066) + v23141) + zext<?>(v23157))
  t1495 = (v23163 & 0xffffff)
  t1496 = (v23188 - v23147)
  t1497 = (v23076 - v23147)
  t1498 = (v23141 & 0xffffff)
  t1499 = (extract<31:0>(v23261) & extract<31:0>(v23139))
  t1500 = (v23263 | extract<31:0>(v23245))
  t1501 = (v23271 + extract<31:0>(v23222))
  t1502 = (v23328 - 0x8)
  t1503 = (extract<31:0>(v23352) + zext<?>(v23361))
  t1504 = zext<?>(v18732)
  t1505 = extract<31:0>(v23205)
  t1506 = (v23536 + 0x80)
  t1507 = (v23536 & 0xffffff)
  t1508 = (v23543 & 0xffffff)
  t1509 = (v23017 - v23552)
  t1510 = extract<31:0>(v23605)
  t1511 = extract<31:0>((v23608 + v23088))
  t1512 = (v23616 & 0xffffff)
  t1513 = (v23560 - v23552)
  t1514 = ((extract<31:0>(v23088) + v23607) + zext<?>(v23629))
  t1515 = (0xffffff & v23635)
  t1516 = (v23644 - v23619)
  t1517 = (v23109 - v23619)
  t1518 = (v23607 & 0xffffff)
  t1519 = (extract<31:0>(v23722) & extract<31:0>(v23605))
  t1520 = (v23724 | extract<31:0>(v23706))
  t1521 = (v23732 + extract<31:0>(v23683))
  t1522 = extract<31:0>(v23892)
  t1523 = extract<31:0>(v23953)
  t1524 = extract<31:0>(v23972)
  t1525 = extract<63:56>(v23464)
  t1526 = extract<55:48>(v23464)
  t1527 = extract<47:40>(v23464)
  t1528 = extract<39:32>(v23464)
  t1529 = extract<31:24>(v23463)
  t1530 = extract<23:16>(v23463)
  t1531 = extract<15:8>(v23463)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816e4356: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181672887: mov rbp, rsp
    rbp = v2770;

    // 0x181672891: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x181672899: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1816728a1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1816728b6: mov rdx, rax
    rdx = v2800;

    // 0x1816728cc: mov rbx, rdi
    rbx = v2826;

    // 0x1816728e9: mov r8, rdi
    r8 = v2858;

    // 0x1816728f6: mov rax, rsi
    rax = v2864;

    // 0x18167290d: mov r15, r8
    r15 = v2860;

    // 0x181672921: mov r8, r9
    r8 = v2794;

    // 0x181672924: xor r8, rax
    r8 = v2917;

    // 0x18167292b: mov rcx, r8
    rcx = v2928;

    // 0x181672932: mov r11, r8
    r11 = v2928;

    // 0x18167293c: add rdx, rdi
    rdx = v2909;

    // 0x181672954: mov rdi, r9
    rdi = v2794;

    // 0x181672957: xor rdi, rax
    rdi = v2987;

    // 0x18167295e: mov rcx, rdi
    rcx = v2998;

    // 0x181672965: mov r8, rdi
    r8 = v2998;

    // 0x181672990: mov r8, r9
    r8 = v2794;

    // 0x181672993: mov r13, r9
    r13 = v2794;

    // 0x18167299a: xor r8, rax
    r8 = v3054;

    // 0x1816729a1: mov rcx, r8
    rcx = v3078;

    // 0x1816729a8: mov r9, r8
    r9 = v3078;

    // 0x1816729df: mov r8, r13
    r8 = v3058;

    // 0x1816729e2: xor r8, rdi
    r8 = v3161;

    // 0x1816729e9: mov rcx, r8
    rcx = v3172;

    // 0x1816729f0: mov r9, r8
    r9 = v3172;

    // 0x181672a1b: mov rdi, rcx
    rdi = v3233;

    // 0x181672a2c: mov rdx, r14
    rdx = v2796;

    // 0x181672a59: mov rcx, rdi
    rcx = v3240;

    // 0x181672a60: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181672a83: mov r13, rdi
    r13 = v3339;

    // 0x181672a86: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x181672a95: mov r8, r15
    r8 = v3343;

    // 0x181672a98: and r8, rcx
    r8 = t1;

    // 0x181672a9b: lea rdi, [r15 + 8]
    rdi = t2;

    // 0x181672a9f: and rcx, rdi
    rcx = t3;

    // 0x181672aa2: mov r9, r15
    r9 = v3343;

    // 0x181672aa5: shr r9, 0x28
    r9 = t4;

    // 0x181672aac: adc r9d, 0
    r9 = t5;

    // 0x181672ab0: shl r9, 0x28
    r9 = t6;

    // 0x181672ac1: add rcx, r8
    rcx = t7;

    // 0x181672ac4: add rcx, r9
    rcx = t8;

    // 0x181672ac7: sub rcx, r10
    rcx = t9;

    // 0x181672aca: sub rcx, rax
    rcx = v3424;

    // 0x181672af0: sub r8, rax
    r8 = v3485;

    // 0x181672af6: add r11, rax
    r11 = v3501;

    // 0x181672af9: sub r8, rcx
    r8 = v3493;

    // 0x181672afc: add r11, rcx
    r11 = v3509;

    // 0x181672b03: add r11, r8
    r11 = v3525;

    // 0x181672b27: mov rcx, rbx
    rcx = v2828;

    // 0x181672b2a: or rcx, r13
    rcx = v3583;

    // 0x181672b2d: imul r14, rcx
    r14 = v3575;

    // 0x181672b3e: mov r13, r10
    r13 = v2792;

    // 0x181672b55: mov esi, r15d
    rsi = t10;

    // 0x181672b58: and esi, r8d
    rsi = t11;

    // 0x181672b5b: lea eax, [r15 + 8]
    rax = t12;

    // 0x181672b5f: mov ecx, eax
    rcx = t12;

    // 0x181672b61: and ecx, r8d
    rcx = t13;

    // 0x181672b64: mov r9, r15
    r9 = v3343;

    // 0x181672b67: shr r9, 0x15
    r9 = t14;

    // 0x181672b6b: mov ebx, r9d
    rbx = t15;

    // 0x181672b6e: and ebx, r8d
    rbx = t16;

    // 0x181672b73: adc r9d, 0
    r9 = t17;

    // 0x181672b77: mov esi, r9d
    rsi = t17;

    // 0x181672b7a: shl r9, 0x15
    r9 = t18;

    // 0x181672b7e: or rcx, r9
    rcx = t19;

    // 0x181672b81: and esi, r8d
    rsi = t20;

    // 0x181672b84: mov r9, r15
    r9 = v3343;

    // 0x181672b87: shr r9, 0x2a
    r9 = t21;

    // 0x181672b8b: mov r10d, r9d
    r10 = t22;

    // 0x181672b8e: and r10d, r8d
    r10 = t23;

    // 0x181672b93: adc r9d, 0
    r9 = t24;

    // 0x181672b97: mov esi, r9d
    rsi = t24;

    // 0x181672b9a: shl r9, 0x2a
    r9 = t25;

    // 0x181672ba8: and rcx, rbx
    rcx = t26;

    // 0x181672bab: or rcx, r9
    rcx = t27;

    // 0x181672bae: and esi, r8d
    rsi = t28;

    // 0x181672bb1: mov r9, r15
    r9 = v3343;

    // 0x181672bb4: shr r9, 0x3f
    r9 = t29;

    // 0x181672bbb: seta bl
    rbx = t30;

    // 0x181672bbe: xor bl, r9b
    rbx = t31;

    // 0x181672bc1: movzx esi, bl
    rsi = t32;

    // 0x181672bc4: shl rsi, 0x3f
    rsi = t33;

    // 0x181672bc8: btr rcx, 0x3f
    rcx = t34;

    // 0x181672bcd: or rcx, rsi
    rcx = t35;

    // 0x181672bda: mov r10, r15
    r10 = v3343;

    // 0x181672bdd: mov r9, r15
    r9 = v3343;

    // 0x181672be0: and r9, rsi
    r9 = t36;

    // 0x181672be3: and rdi, rsi
    rdi = t37;

    // 0x181672be6: shr r15, 0x25
    r15 = t38;

    // 0x181672bed: adc r15d, 0
    r15 = t39;

    // 0x181672bf1: shl r15, 0x25
    r15 = t40;

    // 0x181672bf5: or r15, rdi
    r15 = t41;

    // 0x181672bf8: sub r15, rcx
    r15 = t42;

    // 0x181672bfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v2860;

    // 0x181672c03: add r15, rcx
    r15 = v3835;

    // 0x181672c20: mov rsi, r13
    rsi = v3606;

    // 0x181672c23: sub rsi, r15
    rsi = t43;

    // 0x181672c26: add rcx, rsi
    rcx = t44;

    // 0x181672c29: mov r13, qword ptr [rbp - 0x18]
    r13 = v3341;

    // 0x181672c36: mov edi, r10d
    rdi = t45;

    // 0x181672c39: and edi, esi
    rdi = t46;

    // 0x181672c3b: and eax, esi
    rax = t47;

    // 0x181672c3d: mov r9, r10
    r9 = v3844;

    // 0x181672c44: shr r9, 0x1e
    r9 = t48;

    // 0x181672c48: mov ebx, r9d
    rbx = t49;

    // 0x181672c4b: and ebx, esi
    rbx = t50;

    // 0x181672c4f: adc r9d, 0
    r9 = t51;

    // 0x181672c53: and esi, r9d
    rsi = t52;

    // 0x181672c56: shl r9, 0x1e
    r9 = t53;

    // 0x181672c5a: or rax, r9
    rax = t54;

    // 0x181672c5d: mov rdi, r10
    rdi = v3844;

    // 0x181672c60: shr rdi, 0x3c
    rdi = t55;

    // 0x181672c66: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x181672c71: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x181672c7a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181672c86: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181672c95: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x181672ca4: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x181672cb3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181672cd1: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181672ce7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2957;

    // 0x181672cfd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3619;

    // 0x181672d08: adc dil, 0
    rdi = t56;

    // 0x181672d16: and r11, rax
    r11 = t57;

    // 0x181672d19: movzx eax, dil
    rax = t58;

    // 0x181672d1d: shl rax, 0x3c
    rax = t59;

    // 0x181672d21: sub r11, r15
    r11 = t60;

    // 0x181672d24: add r11, rax
    r11 = t61;

    // 0x181672d27: lea rax, [r15 + rcx]
    rax = v3914;

    // 0x181672d2f: sub r11, rcx
    r11 = v4245;

    // 0x181672d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v3255;

    // 0x181672d64: add rdi, rax
    rdi = v4278;

    // 0x181672d98: sub rax, rcx
    rax = v4364;

    // 0x181672dac: add rdi, rcx
    rdi = v4390;

    // 0x181672daf: mov rax, qword ptr [rbp - 8]
    rax = v3472;

    // 0x181672db7: add rdi, rdx
    rdi = v4398;

    // 0x181672dc2: mov rax, r9
    rax = v4198;

    // 0x181672dc8: mov r14, rsi
    r14 = v4194;

    // 0x181672de2: mov rdx, r9
    rdx = v4198;

    // 0x181672ded: mov rax, rsi
    rax = v4194;

    // 0x181672e1b: or r8, rcx
    r8 = v4578;

    // 0x181672e20: mov rcx, r9
    rcx = v4198;

    // 0x181672e88: or r8, rcx
    r8 = v4776;

    // 0x181672e8b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4198;

    // 0x181672e93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4194;

    // 0x181672eb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4253;

    // 0x181672ec5: sete dl
    rdx = t62;

    // 0x181672ec8: and dl, r9b
    rdx = t63;

    // 0x181672ed1: or dl, cl
    rdx = t63;

    // 0x181672eec: btr r8, 0x3f
    r8 = v4783;

    // 0x181672ef1: or r8, rax
    r8 = v4953;

    // 0x181672ef4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4177;

    // 0x181672ef8: sub rcx, r8
    rcx = v4970;

    // 0x181672efb: mov r15, qword ptr [rbp - 0x10]
    r15 = v2860;

    // 0x181672f03: mov rax, r11
    rax = v4859;

    // 0x181672f06: sub rax, r8
    rax = v4986;

    // 0x181672f11: sub rax, rcx
    rax = v4988;

    // 0x181672f14: mov rdx, rcx
    rdx = v4982;

    // 0x181672f21: mov r13, qword ptr [rbp - 0x58]
    r13 = v3255;

    // 0x181672f28: sub rcx, r8
    rcx = v5032;

    // 0x181672f2b: sub rcx, rdx
    rcx = v5039;

    // 0x181672f2e: add rdx, r8
    rdx = v4963;

    // 0x181672f31: mov r12, qword ptr [rbp - 0x18]
    r12 = v3341;

    // 0x181672f39: add rdx, rax
    rdx = v5065;

    // 0x181672f3c: sub rcx, rax
    rcx = v5047;

    // 0x181672f56: mov r14, qword ptr [rbp - 0x60]
    r14 = v2794;

    // 0x181672f5a: mov rsi, r14
    rsi = v5097;

    // 0x181672f5d: xor rsi, rax
    rsi = v5095;

    // 0x181672f64: mov rcx, rsi
    rcx = v5108;

    // 0x181672f6b: mov rdi, rsi
    rdi = v5108;

    // 0x181672f7a: add r8, rdx
    r8 = v5069;

    // 0x181672f9f: mov rdx, r14
    rdx = v5097;

    // 0x181672fa2: xor rdx, rdi
    rdx = v5177;

    // 0x181672fa9: mov rcx, rdx
    rcx = v5188;

    // 0x181672fb0: mov rsi, rdx
    rsi = v5188;

    // 0x181672fc7: mov r10, r14
    r10 = v5097;

    // 0x181672fca: xor r10, r9
    r10 = v5224;

    // 0x181672fd1: mov rcx, r10
    rcx = v5235;

    // 0x181672fd8: mov rdx, r10
    rdx = v5235;

    // 0x181672ffa: mov r9, r14
    r9 = v5097;

    // 0x181672ffd: xor r9, rdi
    r9 = v5286;

    // 0x181673004: mov rcx, r9
    rcx = v5297;

    // 0x18167300b: mov r10, r9
    r10 = v5297;

    // 0x18167304e: sub rsi, rax
    rsi = v5375;

    // 0x18167306d: mov r9, r14
    r9 = v5097;

    // 0x181673070: xor r9, rdi
    r9 = v5411;

    // 0x181673077: mov rcx, r9
    rcx = v5422;

    // 0x18167307e: mov r10, r9
    r10 = v5422;

    // 0x1816730a8: mov r15, rdi
    r15 = v5493;

    // 0x1816730b5: mov r9, r14
    r9 = v5097;

    // 0x1816730b8: xor r9, rdi
    r9 = v5497;

    // 0x1816730bf: mov rcx, r9
    rcx = v5508;

    // 0x1816730c6: mov r10, r9
    r10 = v5508;

    // 0x1816730e4: add rsi, rax
    rsi = v5362;

    // 0x1816730e7: sub r10, rsi
    r10 = v5568;

    // 0x1816730fb: add rdi, rsi
    rdi = v5575;

    // 0x181673108: mov rsi, r11
    rsi = v4859;

    // 0x18167310b: xor rsi, rdx
    rsi = v5613;

    // 0x181673112: mov rcx, rsi
    rcx = v5624;

    // 0x181673119: mov rax, rsi
    rax = v5624;

    // 0x181673130: mov r10, r11
    r10 = v4859;

    // 0x181673133: xor r10, r9
    r10 = v5660;

    // 0x18167313a: mov rcx, r10
    rcx = v5671;

    // 0x181673141: mov rsi, r10
    rsi = v5671;

    // 0x181673163: mov r9, r11
    r9 = v4859;

    // 0x181673166: xor r9, rdx
    r9 = v5722;

    // 0x18167316d: mov rcx, r9
    rcx = v5733;

    // 0x181673174: mov r10, r9
    r10 = v5733;

    // 0x1816731a2: mov r10, r12
    r10 = v5063;

    // 0x1816731b5: sub r15, rdi
    r15 = v5809;

    // 0x1816731d6: mov rbx, r11
    rbx = v4859;

    // 0x1816731e0: mov r9, r11
    r9 = v4859;

    // 0x1816731e3: xor r9, rsi
    r9 = v5845;

    // 0x1816731ea: mov rcx, r9
    rcx = v5869;

    // 0x1816731f1: mov r11, r9
    r11 = v5869;

    // 0x181673205: mov r12, qword ptr [rbp - 0x38]
    r12 = v4412;

    // 0x181673241: mov rsi, rbx
    rsi = v5847;

    // 0x181673244: xor rsi, rdx
    rsi = v5961;

    // 0x18167324b: mov rcx, rsi
    rcx = v5972;

    // 0x181673252: mov r8, rsi
    r8 = v5972;

    // 0x18167326a: mov rax, r8
    rax = v6012;

    // 0x18167326d: sub rax, rdi
    rax = v6030;

    // 0x181673270: sub rax, r15
    rax = v6032;

    // 0x18167328a: mov rsi, r14
    rsi = v5097;

    // 0x18167328d: xor rsi, rax
    rsi = v6058;

    // 0x181673294: mov rcx, rsi
    rcx = v6069;

    // 0x18167329b: mov r9, rsi
    r9 = v6069;

    // 0x1816732b2: mov rbx, r14
    rbx = v5097;

    // 0x1816732b5: xor rbx, r11
    rbx = v6105;

    // 0x1816732bc: mov rcx, rbx
    rcx = v6116;

    // 0x1816732c3: mov rsi, rbx
    rsi = v6116;

    // 0x1816732e5: mov r11, r14
    r11 = v5097;

    // 0x1816732e8: xor r11, rax
    r11 = v6167;

    // 0x1816732ef: mov rcx, r11
    rcx = v6178;

    // 0x1816732f6: mov rbx, r11
    rbx = v6178;

    // 0x181673328: mov r8, r13
    r8 = v5030;

    // 0x18167332e: mov r10, qword ptr [rbp - 8]
    r10 = v3472;

    // 0x181673339: add rsi, rdi
    rsi = v5605;

    // 0x181673346: sub rax, rsi
    rax = v6270;

    // 0x181673367: mov r10, r14
    r10 = v5097;

    // 0x18167336a: mov r13, r14
    r13 = v5097;

    // 0x18167336d: xor r13, r11
    r13 = v6313;

    // 0x181673374: mov rcx, r13
    rcx = v6326;

    // 0x18167337b: mov r14, r13
    r14 = v6326;

    // 0x1816733b3: mov rbx, r10
    rbx = v6315;

    // 0x1816733b6: xor rbx, r11
    rbx = v6401;

    // 0x1816733bd: mov rcx, rbx
    rcx = v6412;

    // 0x1816733c4: mov r14, rbx
    r14 = v6412;

    // 0x1816733d8: sub r14, rdi
    r14 = v6452;

    // 0x1816733db: sub r14, r15
    r14 = v6459;

    // 0x1816733de: sub r14, rdx
    r14 = v6467;

    // 0x1816733e1: sub r14, rax
    r14 = v6475;

    // 0x1816733f1: add rsi, qword ptr [rbp - 0x88]
    rsi = v4073;

    // 0x1816733f8: add rsi, rax
    rsi = v6501;

    // 0x18167340c: add rbx, rcx
    rbx = v6519;

    // 0x181673416: mov r11, qword ptr [rbp - 0x68]
    r11 = v3844;

    // 0x18167341a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4086;

    // 0x18167341e: sub rdi, r11
    rdi = t64;

    // 0x181673421: mov r14, qword ptr [rbp - 0x10]
    r14 = v5539;

    // 0x181673425: mov rax, r14
    rax = v6562;

    // 0x181673439: sub rcx, r11
    rcx = t65;

    // 0x18167343c: sub rcx, rax
    rcx = v6579;

    // 0x181673449: add rdx, rcx
    rdx = t66;

    // 0x18167344c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5819;

    // 0x181673457: add rdx, rax
    rdx = v6566;

    // 0x18167345a: mov rcx, rdi
    rcx = v6554;

    // 0x18167345d: sub rcx, rdx
    rcx = v6619;

    // 0x181673464: add rcx, rdx
    rcx = v6611;

    // 0x181673480: add r8, rdi
    r8 = v6647;

    // 0x181673483: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5385;

    // 0x18167348b: sub rdi, r8
    rdi = v6643;

    // 0x181673498: add rax, rdi
    rax = v6671;

    // 0x1816734a3: sub rdi, rax
    rdi = v6663;

    // 0x1816734b0: add rax, rdi
    rax = v6704;

    // 0x1816734bb: sub rdi, rax
    rdi = v6696;

    // 0x1816734c8: add rax, rdi
    rax = v6737;

    // 0x1816734cb: mov r10, r12
    r10 = v5954;

    // 0x1816734d6: sub rdi, rax
    rdi = v6729;

    // 0x1816734e3: add r15, rdi
    r15 = v6772;

    // 0x1816734e6: mov rax, qword ptr [rbp - 0x38]
    rax = v6280;

    // 0x1816734ee: sub rdi, r15
    rdi = v6764;

    // 0x1816734fb: add r12, rdi
    r12 = v6796;

    // 0x181673509: or r13, rax
    r13 = v6782;

    // 0x18167350c: mov rax, rcx
    rax = v6633;

    // 0x181673516: add rax, rcx
    rax = v6633;

    // 0x181673519: add rax, r11
    rax = v6550;

    // 0x18167351c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x181673531: mov rax, qword ptr [rbp - 0x58]
    rax = v3255;

    // 0x181673540: or rdi, qword ptr [rbp - 0xe8]
    rdi = v2826;

    // 0x181673547: or rdi, r9
    rdi = v6904;

    // 0x18167354a: mov r12, r14
    r12 = v6562;

    // 0x18167354d: or rdi, r14
    rdi = v6911;

    // 0x181673550: mov rax, qword ptr [rbp - 0xb8]
    rax = v4125;

    // 0x181673557: mov r14, qword ptr [rbp - 0x78]
    r14 = v4198;

    // 0x18167355b: sub rax, r14
    rax = v6927;

    // 0x18167355e: or rdi, r13
    rdi = v6920;

    // 0x181673561: or rdi, r10
    rdi = v6939;

    // 0x181673564: imul rdi, rax
    rdi = v6931;

    // 0x181673568: mov rax, qword ptr [rbp - 0xc0]
    rax = v4099;

    // 0x18167356f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4859;

    // 0x181673576: sub rax, rcx
    rax = v6957;

    // 0x181673579: mov rbx, r12
    rbx = v6918;

    // 0x181673580: add rdi, r14
    rdi = v6953;

    // 0x181673583: sub r14, rcx
    r14 = v6929;

    // 0x181673586: sub r14, rbx
    r14 = v6983;

    // 0x18167358d: add r14, rbx
    r14 = v6971;

    // 0x181673590: add rcx, r14
    rcx = v7003;

    // 0x181673593: sub rax, r14
    rax = v6961;

    // 0x18167359a: add rcx, rax
    rcx = v7027;

    // 0x18167359d: add rax, r14
    rax = v7003;

    // 0x1816735a7: add rax, rcx
    rax = v7031;

    // 0x1816735ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3619;

    // 0x1816735b5: mov rax, qword ptr [rbp - 0x28]
    rax = v4194;

    // 0x1816735b9: sub rcx, rax
    rcx = v7078;

    // 0x1816735c0: add rcx, rax
    rcx = v7080;

    // 0x1816735c3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4112;

    // 0x1816735ca: sub rdx, rcx
    rdx = v7102;

    // 0x1816735cd: mov rbx, r12
    rbx = v6918;

    // 0x1816735d4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3844;

    // 0x1816735d8: sub rsi, rcx
    rsi = v7118;

    // 0x1816735db: sub rsi, rbx
    rsi = v7120;

    // 0x1816735e6: sub rdx, r14
    rdx = v7104;

    // 0x1816735e9: add r14, rcx
    r14 = v7094;

    // 0x1816735ec: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1816735f0: sub rax, rcx
    rax = v7158;

    // 0x1816735f6: sub rax, rbx
    rax = v7168;

    // 0x1816735f9: sub rax, rsi
    rax = v7176;

    // 0x181673600: add r14, rdx
    r14 = v7192;

    // 0x181673603: sub rax, rdx
    rax = v7184;

    // 0x181673617: add r11, r14
    r11 = v7196;

    // 0x18167361a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x18167362c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4138;

    // 0x181673633: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4151;

    // 0x18167363a: sub rax, rcx
    rax = t67;

    // 0x18167363d: mov rdi, r12
    rdi = v6918;

    // 0x181673644: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4164;

    // 0x18167364b: sub rsi, rcx
    rsi = t68;

    // 0x18167364e: sub rsi, rdi
    rsi = v7278;

    // 0x181673655: add rsi, rdi
    rsi = v7272;

    // 0x181673658: add rcx, rsi
    rcx = v7260;

    // 0x18167365b: sub rax, rsi
    rax = v7262;

    // 0x181673662: add rcx, rax
    rcx = v7306;

    // 0x181673665: add rax, rsi
    rax = v7298;

    // 0x18167366f: add rax, rcx
    rax = v7326;

    // 0x181673679: or r12, qword ptr [rbp - 0x20]
    r12 = v5385;

    // 0x18167367d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2794;

    // 0x181673681: mov rax, qword ptr [rbp - 0x48]
    rax = v4963;

    // 0x181673685: sub rdi, rax
    rdi = v7380;

    // 0x18167368c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4988;

    // 0x181673690: sub rcx, r12
    rcx = v7396;

    // 0x181673697: or r13, r10
    r13 = v6747;

    // 0x18167369a: add rax, r12
    rax = v7392;

    // 0x18167369d: sub rdi, r12
    rdi = v7384;

    // 0x1816736a0: add rax, rcx
    rax = v7406;

    // 0x1816736a3: sub rdi, rcx
    rdi = v7425;

    // 0x1816736aa: add rdi, rax
    rdi = v7433;

    // 0x1816736d0: add r8, qword ptr [rbp - 0xf0]
    r8 = v3299;

    // 0x1816736d7: add r8, qword ptr [rbp - 8]
    r8 = v7501;

    // 0x1816736db: add r8, qword ptr [rbp - 0x30]
    r8 = v7509;

    // 0x1816736df: add r8, qword ptr [rbp - 0x40]
    r8 = v7517;

    // 0x1816736e3: add r8, r15
    r8 = v7525;

    // 0x1816736e6: add r8, qword ptr [rbp - 0xa0]
    r8 = v7533;

    // 0x181673701: mov r12, rdx
    r12 = v7234;

    // 0x18167370b: pop rbp
    rbp = v2057;

    // 0x1803c1532: mov rsp, r12
    rsp = v7567;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6850;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7059;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7226;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6975;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7354;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7453;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180019c50: mov r15, r8
    r15 = v7601;

    // 0x180019c53: mov rbp, rdx
    rbp = v7611;

    // 0x180019c56: mov rsi, rcx
    rsi = v7609;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5141;

    // 0x180019c6b: mov rdi, r9
    rdi = v7623;

    // 0x180019c6e: imul rdi, rdx
    rdi = t69;

    // 0x180019c72: mov r8, rdi
    r8 = v7789;

    // 0x180019c75: shr r8, 0x20
    r8 = t70;

    // 0x180019c79: mov rcx, rdi
    rcx = v7789;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t71;

    // 0x180019c80: shr r8, cl
    r8 = t72;

    // 0x180019e8d: pop rbx
    rbx = v7629;

    // 0x180019e8e: pop rbp
    rbp = v7651;

    // 0x180019e8f: pop rdi
    rdi = v7595;

    // 0x180019e90: pop rsi
    rsi = v7637;

    // 0x180019e91: pop r12
    r12 = v7631;

    // 0x180019e93: pop r13
    r13 = v7641;

    // 0x180019e95: pop r14
    r14 = v7621;

    // 0x180019e97: pop r15
    r15 = v7617;

    // 0x180390143: pop rax
    rax = v7649;

    // 0x18039025e: pop rbx
    rbx = v7835;

    // 0x18039025f: pop rax
    rax = v7924;

    // 0x1803901b4: pop rax
    rax = v8051;

    // 0x180d19773: mov rax, qword ptr [r12]
    rax = v8478;

    // 0x180aa56c1: mov rbp, rsp
    rbp = v8571;

    // 0x180aa56cb: mov rsi, r12
    rsi = v8474;

    // 0x180aa56ce: mov rax, qword ptr [r12]
    rax = v8511;

    // 0x180aa56d9: mov rax, qword ptr [r12 + 8]
    rax = v7841;

    // 0x180aa56e2: mov rax, qword ptr [r12 + 0x38]
    rax = v7811;

    // 0x180aa56ee: mov rax, qword ptr [r12 + 0x78]
    rax = v7804;

    // 0x180aa56fa: mov r12, qword ptr [r12 + 0xc0]
    r12 = v8199;

    // 0x180aa5702: mov r10, qword ptr [rsi + 0x198]
    r10 = v8532;

    // 0x180aa5739: mov rdi, rdx
    rdi = v8691;

    // 0x180aa575e: imul rdx, rdi
    rdx = v8737;

    // 0x180aa577e: imul rax, rdx
    rax = v8787;

    // 0x180aa5791: mov rax, qword ptr [rsi + 0x80]
    rax = v7785;

    // 0x180aa579f: mov rax, qword ptr [rsi + 0xa0]
    rax = v7856;

    // 0x180aa57ad: mov rax, qword ptr [rsi + 0xb8]
    rax = v7853;

    // 0x180aa57b8: mov rax, qword ptr [rsi + 0xc8]
    rax = v7623;

    // 0x180aa57c6: mov rax, qword ptr [rsi + 0xf0]
    rax = v8048;

    // 0x180aa57d4: mov rax, qword ptr [rsi + 0xf8]
    rax = v7847;

    // 0x180aa57e2: mov rax, qword ptr [rsi + 0x120]
    rax = v7844;

    // 0x180aa57f0: mov rax, qword ptr [rsi + 0x138]
    rax = v7850;

    // 0x180aa57fb: mov rax, qword ptr [rsi + 0x170]
    rax = v8212;

    // 0x180aa5806: mov rax, qword ptr [rsi + 0x178]
    rax = v7838;

    // 0x180aa5829: mov rdx, rsi
    rdx = v8955;

    // 0x180aa582c: xor rdx, rax
    rdx = v8957;

    // 0x180aa5833: mov rcx, rdx
    rcx = v8968;

    // 0x180aa583a: mov rdi, rdx
    rdi = v8968;

    // 0x180aa5851: mov r9, rsi
    r9 = v8955;

    // 0x180aa5854: xor r9, r8
    r9 = v9004;

    // 0x180aa585b: mov rcx, r9
    rcx = v9015;

    // 0x180aa5862: mov rdx, r9
    rdx = v9015;

    // 0x180aa5884: mov r8, rsi
    r8 = v8955;

    // 0x180aa5887: xor r8, rax
    r8 = v9066;

    // 0x180aa588e: mov rcx, r8
    rcx = v9077;

    // 0x180aa5895: mov r9, r8
    r9 = v9077;

    // 0x180aa58d0: mov rdi, rsi
    rdi = v8955;

    // 0x180aa58d3: xor rdi, rax
    rdi = v9149;

    // 0x180aa58da: mov rcx, rdi
    rcx = v9160;

    // 0x180aa58e1: mov r9, rdi
    r9 = v9160;

    // 0x180aa592c: setne bl
    rbx = t73;

    // 0x180aa592f: mov r8, rsi
    r8 = v8955;

    // 0x180aa5936: mov r11, rsi
    r11 = v8955;

    // 0x180aa59df: imul rdx, rax
    rdx = v9245;

    // 0x180aa59e3: mov r8, qword ptr [rbp - 0x30]
    r8 = v8708;

    // 0x180aa59f3: imul rdi, qword ptr [rbp - 0x18]
    rdi = v9585;

    // 0x180aa5a39: mov r14, r10
    r14 = v8649;

    // 0x180aa5a44: mov rax, r8
    rax = v9575;

    // 0x180aa5a67: add rdx, rdi
    rdx = v9732;

    // 0x180aa5a85: mov rdx, r8
    rdx = v9575;

    // 0x180aa5aa6: add rax, rdi
    rax = v9785;

    // 0x180aa5ae4: mov r9, rsi
    r9 = v9849;

    // 0x180aa5af9: mov r8, r10
    r8 = v9750;

    // 0x180aa5b35: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8608;

    // 0x180aa5b39: lea eax, [rsi + 8]
    rax = t74;

    // 0x180aa5b3c: and ecx, eax
    rcx = t75;

    // 0x180aa5b3e: mov rdx, rsi
    rdx = v10007;

    // 0x180aa5b41: mov r8, rsi
    r8 = v10007;

    // 0x180aa5b44: shr rdx, 0x19
    rdx = t76;

    // 0x180aa5b4d: setb sil
    rsi = t77;

    // 0x180aa5b51: add edx, esi
    rdx = t78;

    // 0x180aa5b53: mov rdi, rdx
    rdi = v10049;

    // 0x180aa5b56: shl rdi, 0x19
    rdi = t79;

    // 0x180aa5b5a: or rcx, rdi
    rcx = t80;

    // 0x180aa5b5d: mov rdi, r8
    rdi = v10022;

    // 0x180aa5b60: shr rdi, 0x32
    rdi = t81;

    // 0x180aa5b6d: sete r9b
    r9 = t82;

    // 0x180aa5b71: and r9d, esi
    r9 = t83;

    // 0x180aa5b74: add r9d, edi
    r9 = t84;

    // 0x180aa5b81: and r15, rcx
    r15 = t85;

    // 0x180aa5b84: shl r9, 0x32
    r9 = t86;

    // 0x180aa5b88: or r15, r9
    r15 = t87;

    // 0x180aa5b90: mov edx, r8d
    rdx = t88;

    // 0x180aa5b93: and edx, ecx
    rdx = t89;

    // 0x180aa5b95: and eax, ecx
    rax = t90;

    // 0x180aa5b97: mov rsi, r8
    rsi = v10022;

    // 0x180aa5b9a: shr rsi, 0x1f
    rsi = t91;

    // 0x180aa5b9e: mov edi, esi
    rdi = t92;

    // 0x180aa5ba0: and edi, ecx
    rdi = t93;

    // 0x180aa5ba4: adc esi, 0
    rsi = t94;

    // 0x180aa5ba7: and ecx, esi
    rcx = t95;

    // 0x180aa5ba9: shl rsi, 0x1f
    rsi = t96;

    // 0x180aa5bad: or rax, rsi
    rax = t97;

    // 0x180aa5bb0: mov rdx, r8
    rdx = v10022;

    // 0x180aa5bb3: shr rdx, 0x3e
    rdx = t98;

    // 0x180aa5bb9: adc dl, 0
    rdx = t99;

    // 0x180aa5bc6: and r11, rax
    r11 = t100;

    // 0x180aa5bc9: movzx eax, dl
    rax = t101;

    // 0x180aa5bcc: shl rax, 0x3e
    rax = t102;

    // 0x180aa5bd0: or r11, rax
    r11 = t103;

    // 0x180aa5be4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8849;

    // 0x180aa5be8: add rax, rcx
    rax = t104;

    // 0x180aa5beb: neg rax
    rax = t105;

    // 0x180aa5bee: add rax, rbp
    rax = t106;

    // 0x180aa5bf1: add rax, -0x128
    rax = t107;

    // 0x180aa5c01: add rcx, rax
    rcx = t108;

    // 0x180aa5c47: mov r8, qword ptr [rbp - 0x68]
    r8 = v8940;

    // 0x180aa5c4b: imul rdi, r8
    rdi = t109;

    // 0x180aa5c4f: lea rcx, [rdi + 0xfff]
    rcx = t110;

    // 0x180aa5c56: shr rcx, 0x3f
    rcx = t111;

    // 0x180aa5c5a: lea r10, [rdx + r8]
    r10 = t112;

    // 0x180aa5c5e: shr r10, 0x3f
    r10 = t113;

    // 0x180aa5c62: mov ebx, r10d
    rbx = t114;

    // 0x180aa5c65: and bl, cl
    rbx = t115;

    // 0x180aa5c67: xor bl, cl
    rbx = t116;

    // 0x180aa5c73: mov r14, r8
    r14 = v10405;

    // 0x180aa5c76: xor r14, r9
    r14 = t117;

    // 0x180aa5c79: imul r14, r9
    r14 = t118;

    // 0x180aa5c7d: mov rcx, r14
    rcx = v10457;

    // 0x180aa5c80: shr rcx, 0x3c
    rcx = t119;

    // 0x180aa5c84: mov rsi, r14
    rsi = v10457;

    // 0x180aa5c87: shr rsi, 0x20
    rsi = t120;

    // 0x180aa5c8b: shr rsi, cl
    rsi = t121;

    // 0x180aa5c98: mov rdx, r8
    rdx = v10405;

    // 0x180aa5c9b: xor rdx, r13
    rdx = t122;

    // 0x180aa5c9e: imul rdx, r13
    rdx = t123;

    // 0x180aa5ca2: mov rcx, rdx
    rcx = v10497;

    // 0x180aa5ca5: shr rcx, 0x3c
    rcx = t124;

    // 0x180aa5ca9: mov rax, rdx
    rax = v10497;

    // 0x180aa5cac: shr rax, 0x20
    rax = t125;

    // 0x180aa5cb0: shr rax, cl
    rax = t126;

    // 0x180aa5cb3: xor rsi, r14
    rsi = t127;

    // 0x180aa5cb6: imul rsi, r9
    rsi = t128;

    // 0x180aa5cba: xor rax, rdx
    rax = t129;

    // 0x180aa5cbd: imul rax, r13
    rax = t130;

    // 0x180aa5cc1: xor rax, rsi
    rax = t131;

    // 0x180aa5cce: xor r9, rax
    r9 = t132;

    // 0x180aa5cdb: mov rdx, r8
    rdx = v10405;

    // 0x180aa5cde: xor rdx, rax
    rdx = t133;

    // 0x180aa5ce1: imul rdx, rax
    rdx = t134;

    // 0x180aa5ce5: mov rcx, rdx
    rcx = v10575;

    // 0x180aa5ce8: shr rcx, 0x3c
    rcx = t135;

    // 0x180aa5cec: mov r13, rdx
    r13 = v10575;

    // 0x180aa5cef: shr r13, 0x20
    r13 = t136;

    // 0x180aa5cf3: shr r13, cl
    r13 = t137;

    // 0x180aa5cf6: xor r13, rdx
    r13 = t138;

    // 0x180aa5cf9: imul r13, rax
    r13 = t139;

    // 0x180aa5cfd: xor r13, rsi
    r13 = t140;

    // 0x180aa5d0a: xor r14, r13
    r14 = t141;

    // 0x180aa5d17: mov rdx, r8
    rdx = v10405;

    // 0x180aa5d1a: xor rdx, rax
    rdx = t142;

    // 0x180aa5d1d: imul rdx, rax
    rdx = t143;

    // 0x180aa5d21: mov rcx, rdx
    rcx = v10642;

    // 0x180aa5d24: shr rcx, 0x3c
    rcx = t144;

    // 0x180aa5d28: mov r13, rdx
    r13 = v10642;

    // 0x180aa5d2b: shr r13, 0x20
    r13 = t145;

    // 0x180aa5d2f: shr r13, cl
    r13 = t146;

    // 0x180aa5d32: or r14, r9
    r14 = t147;

    // 0x180aa5d35: xor r13, rdx
    r13 = t148;

    // 0x180aa5d38: imul r13, rax
    r13 = t149;

    // 0x180aa5d3c: xor r13, rsi
    r13 = t150;

    // 0x180aa5d49: xor rax, r13
    rax = t151;

    // 0x180aa5d4c: sub r11, r15
    r11 = t152;

    // 0x180aa5d4f: imul r11, qword ptr [rbp - 0x18]
    r11 = v10705;

    // 0x180aa5d54: or rax, r14
    rax = t153;

    // 0x180aa5d57: not bl
    rbx = t154;

    // 0x180aa5d59: setne r9b
    r9 = t155;

    // 0x180aa5d5d: and r9b, bl
    r9 = t156;

    // 0x180aa5d67: xor al, r9b
    rax = t157;

    // 0x180aa5d6a: and al, r10b
    rax = t158;

    // 0x180aa5d6d: mov ebx, eax
    rbx = t159;

    // 0x180aa5d8a: add r14, rdi
    r14 = t160;

    // 0x180aa5d8d: shr r14, 0x3f
    r14 = t161;

    // 0x180aa5d91: mov rdx, r8
    rdx = v10405;

    // 0x180aa5d94: shr rdx, 0x3f
    rdx = t162;

    // 0x180aa5da2: mov r10, r8
    r10 = v10405;

    // 0x180aa5da5: xor r8, rsi
    r8 = t163;

    // 0x180aa5da8: imul r8, rsi
    r8 = t164;

    // 0x180aa5dac: mov rcx, r8
    rcx = v10810;

    // 0x180aa5daf: shr rcx, 0x3c
    rcx = t165;

    // 0x180aa5db3: mov rax, r8
    rax = v10810;

    // 0x180aa5db6: shr rax, 0x20
    rax = t166;

    // 0x180aa5dba: shr rax, cl
    rax = t167;

    // 0x180aa5dbd: mov edi, edx
    rdi = t168;

    // 0x180aa5dbf: and dil, r14b
    rdi = t169;

    // 0x180aa5dc2: xor dil, r14b
    rdi = t170;

    // 0x180aa5dc5: xor rax, r8
    rax = t171;

    // 0x180aa5dc8: imul rax, rsi
    rax = t172;

    // 0x180aa5dd6: mov r8, r10
    r8 = v10801;

    // 0x180aa5dd9: xor r8, rsi
    r8 = t173;

    // 0x180aa5ddc: imul r8, rsi
    r8 = t174;

    // 0x180aa5de0: mov rcx, r8
    rcx = v10878;

    // 0x180aa5de3: shr rcx, 0x3c
    rcx = t175;

    // 0x180aa5de7: mov r14, r8
    r14 = v10878;

    // 0x180aa5dea: shr r14, 0x20
    r14 = t176;

    // 0x180aa5dee: shr r14, cl
    r14 = t177;

    // 0x180aa5df1: xor r14, r8
    r14 = t178;

    // 0x180aa5df4: imul r14, rsi
    r14 = t179;

    // 0x180aa5df8: xor r14, rax
    r14 = t180;

    // 0x180aa5e05: mov r8, r10
    r8 = v10801;

    // 0x180aa5e08: xor r8, rsi
    r8 = t181;

    // 0x180aa5e0b: imul r8, rsi
    r8 = t182;

    // 0x180aa5e0f: mov rcx, r8
    rcx = v10936;

    // 0x180aa5e12: shr rcx, 0x3c
    rcx = t183;

    // 0x180aa5e16: mov r13, r8
    r13 = v10936;

    // 0x180aa5e19: shr r13, 0x20
    r13 = t184;

    // 0x180aa5e1d: shr r13, cl
    r13 = t185;

    // 0x180aa5e2a: xor rcx, r14
    rcx = t186;

    // 0x180aa5e2d: xor r13, r8
    r13 = t187;

    // 0x180aa5e30: imul r13, rsi
    r13 = t188;

    // 0x180aa5e34: xor r13, rax
    r13 = t189;

    // 0x180aa5e41: xor r14, r13
    r14 = t190;

    // 0x180aa5e44: or r14, rcx
    r14 = t191;

    // 0x180aa5e51: mov r8, r10
    r8 = v10801;

    // 0x180aa5e54: xor r8, rsi
    r8 = t192;

    // 0x180aa5e57: imul r8, rsi
    r8 = t193;

    // 0x180aa5e5b: mov rcx, r8
    rcx = v11019;

    // 0x180aa5e5e: shr rcx, 0x3c
    rcx = t194;

    // 0x180aa5e62: mov r13, r8
    r13 = v11019;

    // 0x180aa5e65: shr r13, 0x20
    r13 = t195;

    // 0x180aa5e69: shr r13, cl
    r13 = t196;

    // 0x180aa5e6c: xor r13, r8
    r13 = t197;

    // 0x180aa5e6f: imul r13, rsi
    r13 = t198;

    // 0x180aa5e73: xor r13, rax
    r13 = t199;

    // 0x180aa5e80: xor rax, r13
    rax = t200;

    // 0x180aa5e83: xor bl, r9b
    rbx = t201;

    // 0x180aa5e89: or rax, r14
    rax = t202;

    // 0x180aa5e8c: not dil
    rdi = t203;

    // 0x180aa5e8f: setne al
    rax = t204;

    // 0x180aa5e92: and al, dil
    rax = t205;

    // 0x180aa5e95: xor r12b, al
    r12 = t206;

    // 0x180aa5e98: and r12b, dl
    r12 = t207;

    // 0x180aa5e9b: xor r12b, al
    r12 = t208;

    // 0x180aa5ea2: or r12b, bl
    r12 = t209;

    // 0x180aa5ea5: movzx eax, r12b
    rax = t210;

    // 0x180aa5ea9: imul rax, qword ptr [rbp - 0x48]
    rax = t211;

    // 0x180aa5eae: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8849;

    // 0x180aa5eb2: sub rcx, r15
    rcx = t212;

    // 0x180aa5eb5: add rcx, qword ptr [rbp - 8]
    rcx = t213;

    // 0x180aa5eb9: lea rdx, [r11 + r15]
    rdx = t214;

    // 0x180aa5ebd: sub rcx, r11
    rcx = t215;

    // 0x180aa5eca: add rsi, rcx
    rsi = t216;

    // 0x180aa5ecd: add rsi, rax
    rsi = t217;

    // 0x180aa5ed0: mov r10, qword ptr [rbp - 0x38]
    r10 = v9684;

    // 0x180aa5ee6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9682;

    // 0x180aa5f0a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8691;

    // 0x180aa5f0e: imul rdx, rbx
    rdx = v11228;

    // 0x180aa5f12: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8708;

    // 0x180aa5f3d: mov r9, qword ptr [rbp - 0x80]
    r9 = v8927;

    // 0x180aa5f41: mov r8, r9
    r8 = v11288;

    // 0x180aa5f44: xor r8, rdi
    r8 = v11286;

    // 0x180aa5f4b: mov rcx, r8
    rcx = v11299;

    // 0x180aa5f52: mov rdx, r8
    rdx = v11299;

    // 0x180aa5f60: add rax, rsi
    rax = v11278;

    // 0x180aa5f74: mov r8, r9
    r8 = v11288;

    // 0x180aa5f77: mov r11, r9
    r11 = v11288;

    // 0x180aa5f7a: xor r8, rdi
    r8 = v11351;

    // 0x180aa5f81: mov rcx, r8
    rcx = v11364;

    // 0x180aa5f88: mov rsi, r8
    rsi = v11364;

    // 0x180aa5f9c: mov r10, r11
    r10 = v11355;

    // 0x180aa5f9f: mov r15, r11
    r15 = v11355;

    // 0x180aa5fa2: xor r10, r9
    r10 = v11393;

    // 0x180aa5fa9: mov rcx, r10
    rcx = v11406;

    // 0x180aa5fb0: mov r11, r10
    r11 = v11406;

    // 0x180aa5fe2: mov r9, r15
    r9 = v11397;

    // 0x180aa5fe5: mov r13, r15
    r13 = v11397;

    // 0x180aa5fe8: xor r9, rdi
    r9 = v11473;

    // 0x180aa5fef: mov rcx, r9
    rcx = v11486;

    // 0x180aa5ff6: mov r11, r9
    r11 = v11486;

    // 0x180aa6007: mov r15, qword ptr [rbp - 0x60]
    r15 = v8914;

    // 0x180aa600b: sub r15, r12
    r15 = v11526;

    // 0x180aa600e: imul r15, rbx
    r15 = v11528;

    // 0x180aa6012: add r15, r12
    r15 = v11536;

    // 0x180aa604b: mov r14, r13
    r14 = v11477;

    // 0x180aa604e: xor r14, r11
    r14 = v11601;

    // 0x180aa6055: mov rcx, r14
    rcx = v11612;

    // 0x180aa605c: mov r13, r14
    r13 = v11612;

    // 0x180aa608a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9558;

    // 0x180aa609e: mov r13, qword ptr [rbp - 0x58]
    r13 = v9750;

    // 0x180aa60a2: mov r14, r13
    r14 = v11706;

    // 0x180aa60a5: xor r14, r11
    r14 = v11704;

    // 0x180aa60ac: mov rcx, r14
    rcx = v11717;

    // 0x180aa60b3: mov r8, r14
    r8 = v11717;

    // 0x180aa60c1: imul r10, rdi
    r10 = v11557;

    // 0x180aa60d9: mov rdi, r13
    rdi = v11706;

    // 0x180aa60dc: mov r14, r13
    r14 = v11706;

    // 0x180aa60df: xor rdi, rdx
    rdi = v11771;

    // 0x180aa60e6: mov rcx, rdi
    rcx = v11784;

    // 0x180aa60ed: mov rsi, rdi
    rsi = v11784;

    // 0x180aa610b: mov rdi, r13
    rdi = v11706;

    // 0x180aa610e: xor rdi, rdx
    rdi = v11831;

    // 0x180aa6115: mov rcx, rdi
    rcx = v11842;

    // 0x180aa611c: mov r11, rdi
    r11 = v11842;

    // 0x180aa6157: imul rdx, qword ptr [rbp - 0x28]
    rdx = v11909;

    // 0x180aa616d: mov r8, r13
    r8 = v11706;

    // 0x180aa6170: xor r8, rdi
    r8 = v11930;

    // 0x180aa6177: mov rcx, r8
    rcx = v11941;

    // 0x180aa617e: mov r13, r8
    r13 = v11941;

    // 0x180aa61c1: mov rdi, r14
    rdi = v11775;

    // 0x180aa61c4: xor rdi, rax
    rdi = v12027;

    // 0x180aa61cb: mov rcx, rdi
    rcx = v12038;

    // 0x180aa61d2: mov r8, rdi
    r8 = v12038;

    // 0x180aa61f1: mov rsi, r8
    rsi = v12087;

    // 0x180aa6204: mov r15, r12
    r15 = v11196;

    // 0x180aa6207: xor r15, r11
    r15 = v12123;

    // 0x180aa620e: mov rcx, r15
    rcx = v12134;

    // 0x180aa6215: mov rax, r15
    rax = v12134;

    // 0x180aa623d: mov r15, r12
    r15 = v11196;

    // 0x180aa6240: xor r15, r11
    r15 = v12184;

    // 0x180aa6247: mov rcx, r15
    rcx = v12195;

    // 0x180aa624e: mov rsi, r15
    rsi = v12195;

    // 0x180aa626c: mov r15, r12
    r15 = v11196;

    // 0x180aa626f: xor r15, r11
    r15 = v12242;

    // 0x180aa6276: mov rcx, r15
    rcx = v12253;

    // 0x180aa627d: mov r13, r15
    r13 = v12253;

    // 0x180aa62ae: mov rdi, rsi
    rdi = v12318;

    // 0x180aa62bf: mov r11, r12
    r11 = v11196;

    // 0x180aa62c2: xor r11, rsi
    r11 = v12338;

    // 0x180aa62c9: mov rcx, r11
    rcx = v12349;

    // 0x180aa62d0: mov r15, r11
    r15 = v12349;

    // 0x180aa6306: mov rax, qword ptr [rbp - 0x38]
    rax = v9684;

    // 0x180aa630c: mov cl, byte ptr [rbp - 0x50]
    rcx = t218;

    // 0x180aa6311: mov sil, byte ptr [rbp - 0x10]
    rsi = t219;

    // 0x180aa631b: mov rdi, rbx
    rdi = v12447;

    // 0x180aa631e: or rdi, rax
    rdi = v12472;

    // 0x180aa6321: mov r14, rax
    r14 = v12472;

    // 0x180aa6330: add rax, r8
    rax = v12507;

    // 0x180aa6344: add rax, rcx
    rax = v12509;

    // 0x180aa635e: add r10, r8
    r10 = v12557;

    // 0x180aa6361: add r10, rcx
    r10 = v12565;

    // 0x180aa637d: add rax, r11
    rax = v12583;

    // 0x180aa6380: mov r13, rax
    r13 = v12608;

    // 0x180aa6387: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8608;

    // 0x180aa638b: mov rax, qword ptr [rbp - 0xd0]
    rax = v8836;

    // 0x180aa6392: sub rcx, rax
    rcx = t220;

    // 0x180aa6395: imul rcx, qword ptr [rbp - 0x28]
    rcx = v12633;

    // 0x180aa639a: add rcx, rax
    rcx = t221;

    // 0x180aa639d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8621;

    // 0x180aa63a4: sub rsi, rcx
    rsi = t222;

    // 0x180aa63a7: mov rdx, r9
    rdx = v12069;

    // 0x180aa63b1: mov r8, r12
    r8 = v11196;

    // 0x180aa63be: mov r11, rax
    r11 = v12669;

    // 0x180aa63c1: or r11, r10
    r11 = v12684;

    // 0x180aa63c4: add r10, rax
    r10 = v12684;

    // 0x180aa63ca: add r11, rax
    r11 = v12703;

    // 0x180aa63f6: sub rax, rcx
    rax = t223;

    // 0x180aa63f9: add rax, r15
    rax = v12776;

    // 0x180aa63fc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9682;

    // 0x180aa6411: mov r11, qword ptr [rbp - 0x40]
    r11 = v8849;

    // 0x180aa6415: and r11d, r10d
    r11 = t224;

    // 0x180aa6418: sub rax, rdx
    rax = v12784;

    // 0x180aa641f: sub r11, rcx
    r11 = t225;

    // 0x180aa6422: sub r11, rdx
    r11 = v12833;

    // 0x180aa6425: add rdx, rax
    rdx = v12829;

    // 0x180aa6428: sub r11, rax
    r11 = v12841;

    // 0x180aa642b: lea rax, [rdx + rcx]
    rax = v12645;

    // 0x180aa642f: mov rcx, rsi
    rcx = v12655;

    // 0x180aa6432: sub rcx, rdx
    rcx = v12867;

    // 0x180aa6439: add rax, r11
    rax = v12865;

    // 0x180aa643c: sub rcx, r11
    rcx = v12869;

    // 0x180aa643f: mov r14, qword ptr [rbp - 0x10]
    r14 = v12591;

    // 0x180aa6447: add rcx, rax
    rcx = v12881;

    // 0x180aa644a: mov r12, qword ptr [rbp - 0x70]
    r12 = v8593;

    // 0x180aa648b: mov r13, qword ptr [rbp - 0xe8]
    r13 = v8901;

    // 0x180aa6492: xor r11, r13
    r11 = t226;

    // 0x180aa6495: mov r15, r11
    r15 = v12975;

    // 0x180aa6498: neg r15
    r15 = t227;

    // 0x180aa649b: mov rax, r8
    rax = v12671;

    // 0x180aa649e: sub rax, r11
    rax = t228;

    // 0x180aa64a1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8774;

    // 0x180aa64a5: imul rax, rdx
    rax = v12994;

    // 0x180aa64a9: mov rcx, r15
    rcx = v12984;

    // 0x180aa64ac: sub rcx, rax
    rcx = t229;

    // 0x180aa64af: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8634;

    // 0x180aa64b6: add rsi, rcx
    rsi = t230;

    // 0x180aa64b9: xor r13, r10
    r13 = t231;

    // 0x180aa64bc: add r13, rcx
    r13 = t232;

    // 0x180aa64bf: add rax, r11
    rax = t233;

    // 0x180aa64c2: mov r8, r9
    r8 = v12069;

    // 0x180aa64c5: mov rcx, r9
    rcx = v12069;

    // 0x180aa64cc: add rax, rcx
    rax = v13043;

    // 0x180aa64cf: sub r13, rcx
    r13 = v13035;

    // 0x180aa64d2: sub rsi, rcx
    rsi = v13020;

    // 0x180aa64d5: mov rcx, rsi
    rcx = v13075;

    // 0x180aa64dd: add rax, r13
    rax = v13059;

    // 0x180aa64e0: sub rcx, r13
    rcx = v13083;

    // 0x180aa64e7: add rcx, rax
    rcx = v13089;

    // 0x180aa64ef: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8647;

    // 0x180aa64f6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9613;

    // 0x180aa64fd: sub rcx, rsi
    rcx = v13128;

    // 0x180aa6500: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9532;

    // 0x180aa6514: mov r9, qword ptr [rbp - 0xa8]
    r9 = v11588;

    // 0x180aa651e: or r9, qword ptr [rbp - 0x90]
    r9 = v9558;

    // 0x180aa6525: imul r9, rdi
    r9 = v13142;

    // 0x180aa6529: mov rax, rcx
    rax = v13132;

    // 0x180aa6536: imul rax, rdx
    rax = v13197;

    // 0x180aa653d: mov r13, qword ptr [rbp - 0x100]
    r13 = v8823;

    // 0x180aa6547: mov rdx, rax
    rdx = v13209;

    // 0x180aa654a: sub r13, rsi
    r13 = v13219;

    // 0x180aa654d: mov r9, qword ptr [rbp - 0x68]
    r9 = v8940;

    // 0x180aa6551: sub r9, rsi
    r9 = v13237;

    // 0x180aa6554: lea rcx, [rax + rsi]
    rcx = v13209;

    // 0x180aa6566: mov rax, rdi
    rax = v13251;

    // 0x180aa656c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10386;

    // 0x180aa6576: add rax, r9
    rax = t234;

    // 0x180aa6579: add rsi, r9
    rsi = t235;

    // 0x180aa657c: mov r9, r13
    r9 = v13229;

    // 0x180aa657f: mov rdx, r8
    rdx = v13051;

    // 0x180aa658d: sub rax, r9
    rax = v13278;

    // 0x180aa659a: add rax, r8
    rax = t236;

    // 0x180aa65a1: sub rsi, r9
    rsi = v13286;

    // 0x180aa65a4: add r9, rax
    r9 = v13331;

    // 0x180aa65a7: sub rsi, rax
    rsi = v13335;

    // 0x180aa65aa: add rcx, r9
    rcx = v13247;

    // 0x180aa65ad: mov rax, r13
    rax = v13229;

    // 0x180aa65b0: sub rax, r9
    rax = v13367;

    // 0x180aa65b3: mov r14, qword ptr [rbp - 0x50]
    r14 = v12472;

    // 0x180aa65bb: add rcx, rsi
    rcx = v13359;

    // 0x180aa65be: sub rax, rsi
    rax = v13369;

    // 0x180aa65c1: mov r12, qword ptr [rbp - 0x10]
    r12 = v12591;

    // 0x180aa65c9: add rax, rcx
    rax = v13383;

    // 0x180aa65cc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8593;

    // 0x180aa65d7: mov r8, qword ptr [rbp - 0x40]
    r8 = v8849;

    // 0x180aa65db: mov rax, r8
    rax = v13426;

    // 0x180aa65de: sub rax, r11
    rax = t237;

    // 0x180aa65e1: mov r9, rdx
    r9 = v13296;

    // 0x180aa65e4: or r9, qword ptr [rbp - 0x28]
    r9 = v8774;

    // 0x180aa65e8: imul r9, rax
    r9 = v13430;

    // 0x180aa65ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9682;

    // 0x180aa65f8: mov r13, qword ptr [rbp - 8]
    r13 = v11196;

    // 0x180aa6601: sub r15, r9
    r15 = t238;

    // 0x180aa6604: lea rdx, [r15 + r13]
    rdx = v13479;

    // 0x180aa660c: add r9, rdx
    r9 = v13447;

    // 0x180aa660f: shr r8, cl
    r8 = t239;

    // 0x180aa6612: add r15, r8
    r15 = t240;

    // 0x180aa6615: sub r15, rdx
    r15 = v13508;

    // 0x180aa6618: add r11, r9
    r11 = t241;

    // 0x180aa661b: sub rax, r9
    rax = t242;

    // 0x180aa661e: mov rsi, r14
    rsi = v13377;

    // 0x180aa6625: add r11, r15
    r11 = v13524;

    // 0x180aa6628: sub rax, r15
    rax = v13532;

    // 0x180aa662b: mov r15, r12
    r15 = v13399;

    // 0x180aa6632: add rax, r11
    rax = v13546;

    // 0x180aa6635: mov r12, qword ptr [rbp - 0x70]
    r12 = v8593;

    // 0x180aa6641: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8875;

    // 0x180aa6648: mov rax, qword ptr [rbp - 0x78]
    rax = v8608;

    // 0x180aa664c: sub rcx, rax
    rcx = t243;

    // 0x180aa664f: mov r11, qword ptr [rbp - 0x28]
    r11 = v8774;

    // 0x180aa6653: imul rcx, r11
    rcx = v13593;

    // 0x180aa6657: add rcx, rax
    rcx = t244;

    // 0x180aa665a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8862;

    // 0x180aa6661: sub rdx, rcx
    rdx = t245;

    // 0x180aa6664: mov r14, qword ptr [rbp - 0xa0]
    r14 = v13051;

    // 0x180aa666b: mov rax, r14
    rax = v13625;

    // 0x180aa6672: sub r13, rcx
    r13 = t246;

    // 0x180aa6675: sub r13, rax
    r13 = v13633;

    // 0x180aa667c: sub r8, rcx
    r8 = t247;

    // 0x180aa667f: sub r8, rax
    r8 = v13653;

    // 0x180aa6682: add rax, r13
    rax = v13649;

    // 0x180aa6685: sub r8, r13
    r8 = v13661;

    // 0x180aa6688: add rcx, rax
    rcx = v13607;

    // 0x180aa668b: sub rdx, rax
    rdx = v13617;

    // 0x180aa6692: add rcx, r8
    rcx = v13685;

    // 0x180aa6695: sub rdx, r8
    rdx = v13693;

    // 0x180aa669c: add rdx, rcx
    rdx = v13705;

    // 0x180aa66a7: mov rax, qword ptr [rbp - 0x118]
    rax = v8888;

    // 0x180aa66b1: or rsi, r15
    rsi = v13562;

    // 0x180aa66b4: or rbx, rsi
    rbx = v13754;

    // 0x180aa66bb: add r10, rax
    r10 = v13744;

    // 0x180aa66c6: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9980;

    // 0x180aa66cd: mov rax, qword ptr [rbp - 8]
    rax = v11196;

    // 0x180aa66d1: sub rdx, rax
    rdx = v13791;

    // 0x180aa66d4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8927;

    // 0x180aa66d8: sub rcx, rax
    rcx = v13803;

    // 0x180aa66df: add rax, rdx
    rax = v13813;

    // 0x180aa66e2: sub rcx, rdx
    rcx = v13805;

    // 0x180aa66e5: or rbx, r14
    rbx = v13625;

    // 0x180aa66ec: add rbx, rax
    rbx = v13817;

    // 0x180aa670e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12416;

    // 0x180aa6714: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9652;

    // 0x180aa671b: or rcx, rsi
    rcx = v13899;

    // 0x180aa671e: or rcx, rdx
    rcx = v13901;

    // 0x180aa6721: imul rcx, rax
    rcx = v13865;

    // 0x180aa6725: add rdi, qword ptr [rbp - 0x68]
    rdi = t248;

    // 0x180aa6733: add rdi, rax
    rdi = t249;

    // 0x180aa6736: add rdi, rcx
    rdi = t250;

    // 0x180aa674b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8595;

    // 0x180aa6763: add rcx, rax
    rcx = v13972;

    // 0x180aa6791: imul rax, r11
    rax = v14022;

    // 0x180aa67a6: sub rax, rcx
    rax = v14024;

    // 0x180aa67bb: sub rax, rdx
    rax = v14042;

    // 0x180aa67cf: add rcx, qword ptr [rbp - 0x120]
    rcx = v8804;

    // 0x180aa67d6: add rcx, rdx
    rcx = v14086;

    // 0x180aa67d9: add rcx, rsi
    rcx = v14094;

    // 0x180aa67f4: pop rbp
    rbp = v7838;

    // 0x1803dd894: mov rsp, r12
    rsp = v13576;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7841;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12903;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13109;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13405;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7613;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7856;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13568;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13725;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8048;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13772;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7844;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7850;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13844;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13937;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7655;

    // 0x180019c50: mov r15, r8
    r15 = v14160;

    // 0x180019c53: mov rbp, rdx
    rbp = v14170;

    // 0x180019c56: mov rsi, rcx
    rsi = v14168;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v11540;

    // 0x180019c6b: mov rdi, r9
    rdi = v14182;

    // 0x180019c6e: imul rdi, rdx
    rdi = t251;

    // 0x180019c72: mov r8, rdi
    r8 = v14348;

    // 0x180019c75: shr r8, 0x20
    r8 = t252;

    // 0x180019c79: mov rcx, rdi
    rcx = v14348;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t253;

    // 0x180019c80: shr r8, cl
    r8 = t254;

    // 0x180019e8d: pop rbx
    rbx = v14188;

    // 0x180019e8e: pop rbp
    rbp = v14210;

    // 0x180019e8f: pop rdi
    rdi = v14154;

    // 0x180019e90: pop rsi
    rsi = v14196;

    // 0x180019e91: pop r12
    r12 = v14190;

    // 0x180019e93: pop r13
    r13 = v14200;

    // 0x180019e95: pop r14
    r14 = v14180;

    // 0x180019e97: pop r15
    r15 = v14176;

    // 0x180390143: pop rax
    rax = v14208;

    // 0x18039025e: pop rbx
    rbx = v14394;

    // 0x18039025f: pop rax
    rax = v14483;

    // 0x1803901b4: pop rax
    rax = v14610;

    // 0x180b613ee: mov rax, qword ptr [r12]
    rax = v15037;

    // 0x1807eefd2: mov rbp, rsp
    rbp = v15130;

    // 0x1807eefdc: mov rcx, r12
    rcx = v15033;

    // 0x1807eefdf: mov rax, qword ptr [r12]
    rax = v15070;

    // 0x1807eefea: mov rax, qword ptr [r12 + 8]
    rax = v14400;

    // 0x1807eeff3: mov rax, qword ptr [r12 + 0x38]
    rax = v14370;

    // 0x1807eefff: mov rax, qword ptr [r12 + 0x50]
    rax = v14594;

    // 0x1807ef00b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v14758;

    // 0x1807ef013: mov r12, qword ptr [r12 + 0x198]
    r12 = v15091;

    // 0x1807ef034: mov rax, rdi
    rax = v15206;

    // 0x1807ef037: mov r13, rdi
    r13 = v15206;

    // 0x1807ef051: mov r9, rax
    r9 = v15246;

    // 0x1807ef082: mov rax, qword ptr [rcx + 0x78]
    rax = v14363;

    // 0x1807ef091: mov rax, qword ptr [rcx + 0x80]
    rax = v14344;

    // 0x1807ef09f: mov rax, qword ptr [rcx + 0xb8]
    rax = v14412;

    // 0x1807ef0ad: mov rax, qword ptr [rcx + 0xc8]
    rax = v14182;

    // 0x1807ef0bb: mov rax, qword ptr [rcx + 0xf0]
    rax = v14607;

    // 0x1807ef0c9: mov rax, qword ptr [rcx + 0xf8]
    rax = v14406;

    // 0x1807ef0d7: mov rax, qword ptr [rcx + 0x120]
    rax = v14403;

    // 0x1807ef0e5: mov rax, qword ptr [rcx + 0x138]
    rax = v14409;

    // 0x1807ef10f: mov rax, qword ptr [rcx + 0x170]
    rax = v14771;

    // 0x1807ef11d: mov rax, qword ptr [rcx + 0x178]
    rax = v14397;

    // 0x1807ef179: mov rax, r9
    rax = v15271;

    // 0x1807ef1f1: mov rcx, r11
    rcx = v15229;

    // 0x1807ef1f7: mov rdi, rcx
    rdi = v15670;

    // 0x1807ef297: sub rdi, r13
    rdi = v15836;

    // 0x1807ef2a7: mov r11, qword ptr [rbp - 0x38]
    r11 = v15206;

    // 0x1807ef2ae: add r15, r13
    r15 = v15864;

    // 0x1807ef2b5: add r15, rax
    r15 = v15872;

    // 0x1807ef2bf: mov rax, qword ptr [rsi + r13]
    rax = v15294;

    // 0x1807ef2ca: mov rax, qword ptr [r8 + r13]
    rax = v15294;

    // 0x1807ef2d5: mov rax, qword ptr [r9 + r13]
    rax = v15294;

    // 0x1807ef2e0: mov rax, qword ptr [rbx + r13]
    rax = v15294;

    // 0x1807ef2eb: mov rax, qword ptr [r14 + r13]
    rax = v15294;

    // 0x1807ef315: mov rax, rcx
    rax = v15670;

    // 0x1807ef33c: sub rax, rdi
    rax = v16016;

    // 0x1807ef34f: add rsi, rdi
    rsi = v16042;

    // 0x1807ef35a: add rsi, r8
    rsi = v16050;

    // 0x1807ef37c: mov rsi, rcx
    rsi = v15670;

    // 0x1807ef398: imul rdi, r9
    rdi = v16117;

    // 0x1807ef3bc: mov rdi, rcx
    rdi = v15670;

    // 0x1807ef3cf: imul r8, r9
    r8 = v16181;

    // 0x1807ef403: imul rdx, r9
    rdx = v16232;

    // 0x1807ef445: mov r11, rdi
    r11 = v16211;

    // 0x1807ef4d3: mov r8, qword ptr [rbp - 0x60]
    r8 = v15167;

    // 0x1807ef4d7: mov eax, r8d
    rax = t255;

    // 0x1807ef4da: and eax, r14d
    rax = t256;

    // 0x1807ef4dd: lea edx, [r8 + 8]
    rdx = t257;

    // 0x1807ef4e1: mov r10d, edx
    r10 = t257;

    // 0x1807ef4e4: and r10d, r14d
    r10 = t258;

    // 0x1807ef4e7: mov rcx, r8
    rcx = v16584;

    // 0x1807ef4ea: shr rcx, 0x1c
    rcx = t259;

    // 0x1807ef4ee: mov esi, ecx
    rsi = t260;

    // 0x1807ef4f0: and esi, r14d
    rsi = t261;

    // 0x1807ef4f6: adc ecx, 0
    rcx = t262;

    // 0x1807ef4f9: mov eax, ecx
    rax = t262;

    // 0x1807ef4fb: shl rcx, 0x1c
    rcx = t263;

    // 0x1807ef4ff: or r10, rcx
    r10 = t264;

    // 0x1807ef502: and eax, r14d
    rax = t265;

    // 0x1807ef505: mov rcx, r8
    rcx = v16584;

    // 0x1807ef508: shr rcx, 0x38
    rcx = t266;

    // 0x1807ef50e: adc cl, 0
    rcx = t267;

    // 0x1807ef511: movzx eax, cl
    rax = t268;

    // 0x1807ef514: shl rax, 0x38
    rax = t269;

    // 0x1807ef522: and r10, rcx
    r10 = t270;

    // 0x1807ef525: sub r10, r13
    r10 = t271;

    // 0x1807ef528: add r10, rax
    r10 = t272;

    // 0x1807ef52b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15785;

    // 0x1807ef52f: imul r10, rsi
    r10 = v16724;

    // 0x1807ef538: mov ecx, r8d
    rcx = t273;

    // 0x1807ef53b: and ecx, eax
    rcx = t274;

    // 0x1807ef53d: and edx, eax
    rdx = t275;

    // 0x1807ef53f: mov r9, r8
    r9 = v16584;

    // 0x1807ef542: shr r9, 0x19
    r9 = t276;

    // 0x1807ef546: mov ebx, r9d
    rbx = t277;

    // 0x1807ef549: and ebx, eax
    rbx = t278;

    // 0x1807ef54d: adc r9d, 0
    r9 = t279;

    // 0x1807ef551: and eax, r9d
    rax = t280;

    // 0x1807ef554: shl r9, 0x19
    r9 = t281;

    // 0x1807ef558: or rdx, r9
    rdx = t282;

    // 0x1807ef55b: mov rcx, r8
    rcx = v16584;

    // 0x1807ef55e: shr rcx, 0x32
    rcx = t283;

    // 0x1807ef564: adc cx, 0
    rcx = t284;

    // 0x1807ef572: and rax, rdx
    rax = t285;

    // 0x1807ef575: movzx ecx, cx
    rcx = t286;

    // 0x1807ef578: shl rcx, 0x32
    rcx = t287;

    // 0x1807ef57c: sub rax, r13
    rax = t288;

    // 0x1807ef57f: add rax, rcx
    rax = t289;

    // 0x1807ef582: lea r9, [r10 + r13]
    r9 = t290;

    // 0x1807ef586: sub rax, r10
    rax = t291;

    // 0x1807ef596: mov rdi, qword ptr [rbp - 0x28]
    rdi = v15271;

    // 0x1807ef59d: sub rcx, r10
    rcx = t292;

    // 0x1807ef5a0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15753;

    // 0x1807ef5a8: add r9, rax
    r9 = v16879;

    // 0x1807ef5af: sub rcx, rax
    rcx = v16908;

    // 0x1807ef5bc: add r13, rcx
    r13 = t293;

    // 0x1807ef5ec: imul rcx, rsi
    rcx = v16978;

    // 0x1807ef604: add rsi, rcx
    rsi = v17003;

    // 0x1807ef607: mov rax, qword ptr [rbp - 0x68]
    rax = v15227;

    // 0x1807ef629: mov rsi, qword ptr [rbp - 0x78]
    rsi = v16083;

    // 0x1807ef635: mov rdi, qword ptr [rbp - 0x70]
    rdi = v15961;

    // 0x1807ef643: mov r15, rsi
    r15 = v17087;

    // 0x1807ef650: mov r9, rdi
    r9 = v17100;

    // 0x1807ef67f: or r10, r15
    r10 = v17220;

    // 0x1807ef685: mov r15, rsi
    r15 = v17087;

    // 0x1807ef6de: or r10, rax
    r10 = v17372;

    // 0x1807ef6eb: mov rdi, r8
    rdi = v16584;

    // 0x1807ef6ee: xor rdi, rax
    rdi = t294;

    // 0x1807ef6f1: imul rdi, rax
    rdi = t295;

    // 0x1807ef6f5: mov rcx, rdi
    rcx = v17397;

    // 0x1807ef6f8: shr rcx, 0x3c
    rcx = t296;

    // 0x1807ef6fc: mov r11, rdi
    r11 = v17397;

    // 0x1807ef6ff: shr r11, 0x20
    r11 = t297;

    // 0x1807ef703: shr r11, cl
    r11 = t298;

    // 0x1807ef710: mov r9, r8
    r9 = v16584;

    // 0x1807ef713: xor r9, rdx
    r9 = t299;

    // 0x1807ef716: imul r9, rdx
    r9 = t300;

    // 0x1807ef71a: mov rcx, r9
    rcx = v17437;

    // 0x1807ef71d: shr rcx, 0x3c
    rcx = t301;

    // 0x1807ef721: mov rsi, r9
    rsi = v17437;

    // 0x1807ef724: shr rsi, 0x20
    rsi = t302;

    // 0x1807ef728: shr rsi, cl
    rsi = t303;

    // 0x1807ef72b: xor r11, rdi
    r11 = t304;

    // 0x1807ef72e: imul r11, rax
    r11 = t305;

    // 0x1807ef732: xor rsi, r9
    rsi = t306;

    // 0x1807ef735: imul rsi, rdx
    rsi = t307;

    // 0x1807ef743: mov rdi, r8
    rdi = v16584;

    // 0x1807ef746: xor rdi, rdx
    rdi = t308;

    // 0x1807ef749: imul rdi, rdx
    rdi = t309;

    // 0x1807ef74d: mov rcx, rdi
    rcx = v17499;

    // 0x1807ef750: shr rcx, 0x3c
    rcx = t310;

    // 0x1807ef754: mov rax, rdi
    rax = v17499;

    // 0x1807ef757: shr rax, 0x20
    rax = t311;

    // 0x1807ef75b: shr rax, cl
    rax = t312;

    // 0x1807ef75e: xor rax, rdi
    rax = t313;

    // 0x1807ef761: imul rax, rdx
    rax = t314;

    // 0x1807ef765: xor rax, rsi
    rax = t315;

    // 0x1807ef772: mov rdi, r8
    rdi = v16584;

    // 0x1807ef775: xor rdi, rdx
    rdi = t316;

    // 0x1807ef778: imul rdi, rdx
    rdi = t317;

    // 0x1807ef77c: mov rcx, rdi
    rcx = v17557;

    // 0x1807ef77f: shr rcx, 0x3c
    rcx = t318;

    // 0x1807ef783: mov r9, rdi
    r9 = v17557;

    // 0x1807ef786: shr r9, 0x20
    r9 = t319;

    // 0x1807ef78a: shr r9, cl
    r9 = t320;

    // 0x1807ef797: xor rcx, rax
    rcx = t321;

    // 0x1807ef79a: xor r9, rdi
    r9 = t322;

    // 0x1807ef79d: imul r9, rdx
    r9 = t323;

    // 0x1807ef7a1: xor r9, rsi
    r9 = t324;

    // 0x1807ef7ae: xor rdx, r9
    rdx = t325;

    // 0x1807ef7b1: mov rax, qword ptr [rbp - 0x90]
    rax = v15408;

    // 0x1807ef7bf: sub rax, r10
    rax = v17622;

    // 0x1807ef7c2: mov r15, qword ptr [rbp - 0x10]
    r15 = v15753;

    // 0x1807ef7ca: add rax, r10
    rax = v17379;

    // 0x1807ef7d1: xor r11, rsi
    r11 = t326;

    // 0x1807ef7e5: add rax, r11
    rax = t327;

    // 0x1807ef7ea: or rdx, rcx
    rdx = t328;

    // 0x1807ef7ed: sete dil
    rdi = t329;

    // 0x1807ef7fb: xor r8, rdx
    r8 = t330;

    // 0x1807ef7fe: imul r8, rdx
    r8 = t331;

    // 0x1807ef802: mov rcx, r8
    rcx = v17721;

    // 0x1807ef805: shr rcx, 0x3c
    rcx = t332;

    // 0x1807ef809: mov r11, r8
    r11 = v17721;

    // 0x1807ef80c: shr r11, 0x20
    r11 = t333;

    // 0x1807ef810: shr r11, cl
    r11 = t334;

    // 0x1807ef813: xor r11, r8
    r11 = t335;

    // 0x1807ef816: imul r11, rdx
    r11 = t336;

    // 0x1807ef81a: xor r11, rsi
    r11 = t337;

    // 0x1807ef82a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v16564;

    // 0x1807ef82e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16265;

    // 0x1807ef832: mov rsi, qword ptr [rbp - 0x20]
    rsi = v16240;

    // 0x1807ef839: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16922;

    // 0x1807ef847: sete cl
    rcx = t338;

    // 0x1807ef84a: and ecx, edi
    rcx = t339;

    // 0x1807ef84c: mov r10, rcx
    r10 = v17800;

    // 0x1807ef860: mov r8, r14
    r8 = v17793;

    // 0x1807ef863: xor r8, rdi
    r8 = v17820;

    // 0x1807ef86a: mov rcx, r8
    rcx = v17831;

    // 0x1807ef871: mov rsi, r8
    rsi = v17831;

    // 0x1807ef885: mov r11, r14
    r11 = v17793;

    // 0x1807ef888: xor r11, r9
    r11 = v17860;

    // 0x1807ef88f: mov rcx, r11
    rcx = v17871;

    // 0x1807ef896: mov rdx, r11
    rdx = v17871;

    // 0x1807ef8c8: mov r8, r14
    r8 = v17793;

    // 0x1807ef8cb: xor r8, rsi
    r8 = v17938;

    // 0x1807ef8d2: mov rcx, r8
    rcx = v17949;

    // 0x1807ef8d9: mov r9, r8
    r9 = v17949;

    // 0x1807ef8fa: imul rax, r10
    rax = t340;

    // 0x1807ef90a: mov r10, qword ptr [rbp - 0x18]
    r10 = v15785;

    // 0x1807ef91f: sub rsi, rax
    rsi = t341;

    // 0x1807ef922: add rsi, 0x20dde
    rsi = t342;

    // 0x1807ef929: imul rsi, r8
    rsi = v18054;

    // 0x1807ef941: mov r8, r14
    r8 = v17793;

    // 0x1807ef944: xor r8, rdi
    r8 = v18075;

    // 0x1807ef94b: mov rcx, r8
    rcx = v18097;

    // 0x1807ef952: mov r9, r8
    r9 = v18097;

    // 0x1807ef97c: mov r11, rdi
    r11 = v18168;

    // 0x1807ef989: mov r8, r14
    r8 = v17793;

    // 0x1807ef98c: xor r8, rdi
    r8 = v18172;

    // 0x1807ef993: mov rcx, r8
    rcx = v18183;

    // 0x1807ef99a: mov r9, r8
    r9 = v18183;

    // 0x1807ef9c0: add rsi, rax
    rsi = t343;

    // 0x1807ef9c3: mov rax, r9
    rax = v18243;

    // 0x1807ef9c6: sub rax, rsi
    rax = t344;

    // 0x1807ef9d3: add rcx, rax
    rcx = t345;

    // 0x1807ef9da: add rcx, rsi
    rcx = v18261;

    // 0x1807ef9dd: mov r10, rcx
    r10 = v18293;

    // 0x1807ef9ea: mov r8, qword ptr [rbp - 0x30]
    r8 = v16211;

    // 0x1807ef9ee: mov rsi, r8
    rsi = v18305;

    // 0x1807ef9f8: mov rcx, rsi
    rcx = v18316;

    // 0x1807ef9ff: mov rax, rsi
    rax = v18316;

    // 0x1807efa13: mov r9, r8
    r9 = v18305;

    // 0x1807efa1d: mov rcx, r9
    rcx = v18356;

    // 0x1807efa24: mov r11, r9
    r11 = v18356;

    // 0x1807efa56: mov rdi, r8
    rdi = v18305;

    // 0x1807efa60: mov rcx, rdi
    rcx = v18434;

    // 0x1807efa67: mov r9, rdi
    r9 = v18434;

    // 0x1807efa92: mov r11, r15
    r11 = v17643;

    // 0x1807efaa2: sub rdi, r10
    rdi = t346;

    // 0x1807efab0: mov r14, rdi
    r14 = v18535;

    // 0x1807efac3: mov rsi, r8
    rsi = v18305;

    // 0x1807efacd: mov rcx, rsi
    rcx = v18561;

    // 0x1807efad4: mov rdi, rsi
    rdi = v18561;

    // 0x1807efafd: mov r11, rdx
    r11 = v18632;

    // 0x1807efb0a: mov rdi, r8
    rdi = v18305;

    // 0x1807efb14: mov rcx, rdi
    rcx = v18647;

    // 0x1807efb1b: mov rdx, rdi
    rdx = v18647;

    // 0x1807efb2b: mov r9, r11
    r9 = v18678;

    // 0x1807efb3c: sub rdx, r10
    rdx = t347;

    // 0x1807efb46: mov rdi, r14
    rdi = v18539;

    // 0x1807efb50: sub rdx, r14
    rdx = v18716;

    // 0x1807efb5d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v15894;

    // 0x1807efb64: mov r11, r14
    r11 = v18758;

    // 0x1807efb6e: mov rcx, r11
    rcx = v18769;

    // 0x1807efb75: mov rsi, r11
    rsi = v18769;

    // 0x1807efb89: add r8, rdx
    r8 = t348;

    // 0x1807efb9d: mov r11, r14
    r11 = v18758;

    // 0x1807efba7: mov rcx, r11
    rcx = v18830;

    // 0x1807efbae: mov rdx, r11
    rdx = v18830;

    // 0x1807efbd9: mov rsi, r14
    rsi = v18758;

    // 0x1807efbe3: mov rcx, rsi
    rcx = v18897;

    // 0x1807efbea: mov r11, rsi
    r11 = v18897;

    // 0x1807efc0f: mov r13, qword ptr [rbp - 0x68]
    r13 = v15227;

    // 0x1807efc1d: add rsi, r10
    rsi = v18301;

    // 0x1807efc2a: sub rdi, rsi
    rdi = t349;

    // 0x1807efc2d: mov r12, qword ptr [rbp - 0xe0]
    r12 = v15152;

    // 0x1807efc50: mov rax, r14
    rax = v18758;

    // 0x1807efc53: mov r10, r14
    r10 = v18758;

    // 0x1807efc5d: mov rcx, rax
    rcx = v19029;

    // 0x1807efc64: mov r15, rax
    r15 = v19029;

    // 0x1807efc6e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17045;

    // 0x1807efc72: mov r14, qword ptr [rbp - 0x48]
    r14 = v17072;

    // 0x1807efc76: mov r9, qword ptr [rbp - 0x40]
    r9 = v17649;

    // 0x1807efca6: mov r9, rcx
    r9 = v19116;

    // 0x1807efcb3: mov r15, r10
    r15 = v19020;

    // 0x1807efcb6: mov r11, r10
    r11 = v19020;

    // 0x1807efcc0: mov rcx, r11
    rcx = v19138;

    // 0x1807efcc7: mov r14, r11
    r14 = v19138;

    // 0x1807efcdf: mov rax, r14
    rax = v19178;

    // 0x1807efce2: sub rax, qword ptr [rbp - 0x98]
    rax = t350;

    // 0x1807efce9: sub rax, qword ptr [rbp - 0xa0]
    rax = v19198;

    // 0x1807efcf0: sub rax, r8
    rax = v19206;

    // 0x1807efcf3: sub rax, rdi
    rax = v19214;

    // 0x1807efd00: add rcx, rax
    rcx = t351;

    // 0x1807efd03: add rsi, qword ptr [rbp - 0x88]
    rsi = t352;

    // 0x1807efd0a: add rsi, rdi
    rsi = v19240;

    // 0x1807efd17: add rax, rsi
    rax = t353;

    // 0x1807efd1e: add rax, rcx
    rax = v19258;

    // 0x1807efd29: mov rax, qword ptr [rbp - 0xd8]
    rax = v15920;

    // 0x1807efd30: mov rdi, qword ptr [rbp - 0x60]
    rdi = v15167;

    // 0x1807efd34: sub rax, rdi
    rax = t354;

    // 0x1807efd37: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18990;

    // 0x1807efd3b: or rcx, r9
    rcx = v19123;

    // 0x1807efd3e: mov r11, r9
    r11 = v19123;

    // 0x1807efd49: mov r14, rcx
    r14 = v19314;

    // 0x1807efd4c: add rax, rdi
    rax = v19302;

    // 0x1807efd54: mov al, byte ptr [rbp - 1]
    rax = t355;

    // 0x1807efd5a: or al, cl
    rax = t356;

    // 0x1807efd61: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15180;

    // 0x1807efd68: sub rcx, rdi
    rcx = t357;

    // 0x1807efd6b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v18678;

    // 0x1807efd6f: or rdx, r14
    rdx = v19338;

    // 0x1807efd79: mov r10, qword ptr [rbp - 0xb0]
    r10 = v18214;

    // 0x1807efd80: or rsi, r10
    rsi = v19407;

    // 0x1807efd8b: or rax, rdx
    rax = v19391;

    // 0x1807efd92: add rcx, rdi
    rcx = v19302;

    // 0x1807efd9a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v15313;

    // 0x1807efda1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17793;

    // 0x1807efda5: sub rcx, rdi
    rcx = v19462;

    // 0x1807efdac: add rcx, rdi
    rcx = v19464;

    // 0x1807efdb4: mov rdi, qword ptr [rbp - 0x100]
    rdi = v15330;

    // 0x1807efdbb: mov r9, qword ptr [rbp - 0x70]
    r9 = v15961;

    // 0x1807efdbf: sub rdi, r9
    rdi = v19497;

    // 0x1807efdc6: mov r8, qword ptr [rbp - 0x80]
    r8 = v16265;

    // 0x1807efdca: sub r8, r9
    r8 = v19513;

    // 0x1807efdcd: sub r8, rsi
    r8 = v19515;

    // 0x1807efdd0: sub rdi, rsi
    rdi = v19501;

    // 0x1807efddc: add rcx, r8
    rcx = v19541;

    // 0x1807efddf: sub rdi, r8
    rdi = v19531;

    // 0x1807efde6: add rdi, rcx
    rdi = v19545;

    // 0x1807efdf1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v15343;

    // 0x1807efdf8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v16083;

    // 0x1807efdfc: sub rdx, rcx
    rdx = t358;

    // 0x1807efe03: add rdx, rcx
    rdx = v19584;

    // 0x1807efe0e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v15369;

    // 0x1807efe15: mov rdx, qword ptr [rbp - 0x120]
    rdx = v15356;

    // 0x1807efe1c: sub rdx, rcx
    rdx = t359;

    // 0x1807efe23: add rdx, rcx
    rdx = v19619;

    // 0x1807efe2e: mov rax, r15
    rax = v19127;

    // 0x1807efe31: sub rax, rcx
    rax = t360;

    // 0x1807efe3c: add rax, rcx
    rax = v19619;

    // 0x1807efe47: mov rax, qword ptr [rbp - 0x128]
    rax = v15382;

    // 0x1807efe4e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v15946;

    // 0x1807efe5c: add rcx, rax
    rcx = v19698;

    // 0x1807efe67: mov rax, qword ptr [rbp - 0x130]
    rax = v15395;

    // 0x1807efe6e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v15933;

    // 0x1807efe75: sub rcx, rax
    rcx = t361;

    // 0x1807efe7c: add rcx, rax
    rcx = v19733;

    // 0x1807efe7f: mov rdi, rcx
    rdi = v19749;

    // 0x1807efe82: mov rax, qword ptr [rbp - 0x90]
    rax = v15408;

    // 0x1807efe89: mov rcx, r9
    rcx = v19499;

    // 0x1807efe8c: sub rcx, rax
    rcx = t362;

    // 0x1807efe93: add rcx, rax
    rcx = v19759;

    // 0x1807efe96: mov r8, rcx
    r8 = v19775;

    // 0x1807efea3: mov rsi, qword ptr [rbp - 0x138]
    rsi = v15434;

    // 0x1807efeaa: sub rax, rsi
    rax = v19787;

    // 0x1807efeb2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v15421;

    // 0x1807efeb9: sbb rcx, rdx
    rcx = v19799;

    // 0x1807efec4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v15208;

    // 0x1807efed9: add rax, rsi
    rax = v19789;

    // 0x1807eff05: mov rcx, qword ptr [rbp - 0x148]
    rcx = v15447;

    // 0x1807eff10: mov rdx, rcx
    rdx = v19899;

    // 0x1807eff13: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v17800;

    // 0x1807eff28: mov r15, rdx
    r15 = v19909;

    // 0x1807eff2f: add r15, rsi
    r15 = v19901;

    // 0x1807eff3e: add r14, rdx
    r14 = v19929;

    // 0x1807eff41: mov r13, qword ptr [rbp - 0xc0]
    r13 = v17379;

    // 0x1807eff48: add r13, r14
    r13 = v19939;

    // 0x1807eff4b: mov r11, qword ptr [rbp - 0x20]
    r11 = v18026;

    // 0x1807eff57: sub rdx, r13
    rdx = v19929;

    // 0x1807eff5a: add rdx, rdi
    rdx = v19963;

    // 0x1807eff67: mov rax, r9
    rax = v19822;

    // 0x1807eff7c: add r9, rcx
    r9 = v20016;

    // 0x1807eff89: add r8, qword ptr [rbp - 0xc8]
    r8 = t363;

    // 0x1807eff90: imul r8, rbx
    r8 = t364;

    // 0x1807eff9e: mov rcx, r11
    rcx = v19957;

    // 0x1807effa1: imul rsi, r11
    rsi = v20040;

    // 0x1807effaf: imul rcx, rax
    rcx = v20048;

    // 0x1807effb7: mov rbx, qword ptr [rbp - 0x88]
    rbx = v15154;

    // 0x1807effbe: add r8, rbx
    r8 = t365;

    // 0x1807effcb: sub rax, r8
    rax = t366;

    // 0x1807effeb: add r15, rcx
    r15 = v20107;

    // 0x1807effee: add r9, r14
    r9 = v20018;

    // 0x1807efff1: sub r14, rcx
    r14 = v19939;

    // 0x1807efff4: add r14, qword ptr [rbp - 0x38]
    r14 = v16564;

    // 0x1807efffd: sub rdx, r10
    rdx = v19975;

    // 0x1807f0000: sub rdx, r14
    rdx = v20145;

    // 0x1807f0003: sub r9, r13
    r9 = v20117;

    // 0x1807f0006: sub r9, r10
    r9 = v20161;

    // 0x1807f0009: mov r10, qword ptr [rbp - 0x30]
    r10 = v18678;

    // 0x1807f0011: sub r9, rdx
    r9 = v20169;

    // 0x1807f0014: sub r9, r14
    r9 = v20183;

    // 0x1807f0017: add r14, r15
    r14 = v20109;

    // 0x1807f001a: add r14, rdx
    r14 = v20179;

    // 0x1807f001d: mov r15, qword ptr [rbp - 0x10]
    r15 = v19338;

    // 0x1807f0025: add r14, r9
    r14 = v20217;

    // 0x1807f0030: mov rcx, qword ptr [rbp - 0x158]
    rcx = v15460;

    // 0x1807f0037: mov rdx, qword ptr [rbp - 0x150]
    rdx = v15907;

    // 0x1807f003e: sub rdx, rcx
    rdx = t367;

    // 0x1807f0045: add rdx, rcx
    rdx = v20240;

    // 0x1807f0050: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17793;

    // 0x1807f0054: sub rcx, r8
    rcx = t368;

    // 0x1807f0057: sub rcx, rax
    rcx = v20277;

    // 0x1807f005a: mov rdx, rcx
    rdx = v20285;

    // 0x1807f0067: add rcx, rdx
    rcx = t369;

    // 0x1807f006a: add rax, r8
    rax = v20067;

    // 0x1807f0077: add rdx, rax
    rdx = t370;

    // 0x1807f007e: add rdx, rcx
    rdx = v20315;

    // 0x1807f008c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v18243;

    // 0x1807f00b4: add rcx, rax
    rcx = v20384;

    // 0x1807f00d2: mov rdi, qword ptr [rbp - 0x160]
    rdi = v15193;

    // 0x1807f00e9: add rcx, rax
    rcx = v20441;

    // 0x1807f00f4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v20050;

    // 0x1807f00f8: sub rdx, r11
    rdx = v20468;

    // 0x1807f010d: sub rdx, rax
    rdx = v20470;

    // 0x1807f0121: sub rdx, rcx
    rdx = v20492;

    // 0x1807f0124: mov r8, rdx
    r8 = v20514;

    // 0x1807f013b: add rsi, r11
    rsi = v20538;

    // 0x1807f013e: add rsi, rax
    rsi = v20546;

    // 0x1807f0141: add rsi, rcx
    rsi = v20554;

    // 0x1807f0144: add rsi, rdx
    rsi = v20562;

    // 0x1807f0154: add rax, qword ptr [rbp - 0x50]
    rax = t371;

    // 0x1807f015f: pop rbp
    rbp = v14397;

    // 0x1803d885f: mov rsp, r12
    rsp = v18988;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v19340;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v19443;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19478;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19565;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14172;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14415;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v19600;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v19635;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v19679;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v19714;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v19757;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v19783;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20221;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v20256;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14214;

    // 0x180019c50: mov r15, r8
    r15 = v20628;

    // 0x180019c53: mov rbp, rdx
    rbp = v20638;

    // 0x180019c56: mov rsi, rcx
    rsi = v20636;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v19062;

    // 0x180019c6b: mov rdi, r9
    rdi = v20650;

    // 0x180019c6e: imul rdi, rdx
    rdi = t372;

    // 0x180019c72: mov r8, rdi
    r8 = v20816;

    // 0x180019c75: shr r8, 0x20
    r8 = t373;

    // 0x180019c79: mov rcx, rdi
    rcx = v20816;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t374;

    // 0x180019c80: shr r8, cl
    r8 = t375;

    // 0x180019e8d: pop rbx
    rbx = v20656;

    // 0x180019e8e: pop rbp
    rbp = v20678;

    // 0x180019e8f: pop rdi
    rdi = v20622;

    // 0x180019e90: pop rsi
    rsi = v20664;

    // 0x180019e91: pop r12
    r12 = v20658;

    // 0x180019e93: pop r13
    r13 = v20668;

    // 0x180019e95: pop r14
    r14 = v20648;

    // 0x180019e97: pop r15
    r15 = v20644;

    // 0x180390143: pop rax
    rax = v20676;

    // 0x18039025e: pop rbx
    rbx = v20862;

    // 0x18039025f: pop rax
    rax = v20951;

    // 0x1803901b4: pop rax
    rax = v21078;

    // 0x180aa6835: mov rax, qword ptr [r12]
    rax = v21505;

    // 0x18112c5ed: mov rbp, rsp
    rbp = v21598;

    // 0x18112c5f0: sub rsp, 0x138
    rsp = 0x7fff001fecf8;

    // 0x18112c5f7: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v21226;

    // 0x18112c5ff: mov r9, qword ptr [r12 + 0x170]
    r9 = v21239;

    // 0x18112c607: mov r14, qword ptr [r12 + 0x198]
    r14 = v21559;

    // 0x18112c698: mov r8, r9
    r8 = v21622;

    // 0x18112c69b: xor r8, rax
    r8 = v21779;

    // 0x18112c6a2: mov rcx, r8
    rcx = v21790;

    // 0x18112c6a9: mov rdx, r8
    rdx = v21790;

    // 0x18112c6b6: add rsi, rdi
    rsi = v21819;

    // 0x18112c6ca: mov r8, r9
    r8 = v21622;

    // 0x18112c6cd: xor r8, rdi
    r8 = v21846;

    // 0x18112c6d4: mov rcx, r8
    rcx = v21857;

    // 0x18112c6db: mov rax, r8
    rax = v21857;

    // 0x18112c6f9: mov r8, r9
    r8 = v21622;

    // 0x18112c6fc: mov r10, r9
    r10 = v21622;

    // 0x18112c706: xor r8, rdi
    r8 = v21904;

    // 0x18112c70d: mov rcx, r8
    rcx = v21928;

    // 0x18112c714: mov r9, r8
    r9 = v21928;

    // 0x18112c735: mov r11, rdx
    r11 = v21842;

    // 0x18112c753: mov r9, r14
    r9 = v21624;

    // 0x18112c771: mov rdi, qword ptr [r12 + 0x78]
    rdi = v20831;

    // 0x18112c787: imul r8, rdi
    r8 = t376;

    // 0x18112c78b: mov r13, r8
    r13 = v22064;

    // 0x18112c7a1: mov r8, r10
    r8 = v21908;

    // 0x18112c7a4: xor r8, rax
    r8 = v22086;

    // 0x18112c7ab: mov rcx, r8
    rcx = v22097;

    // 0x18112c7b2: mov r10, r8
    r10 = v22097;

    // 0x18112c7dd: mov r14, rax
    r14 = v22158;

    // 0x18112c7f1: mov r11, r13
    r11 = v22068;

    // 0x18112c7f8: mov rax, r13
    rax = v22068;

    // 0x18112c7fb: xor rax, rdi
    rax = t377;

    // 0x18112c7fe: imul rax, rdi
    rax = t378;

    // 0x18112c802: mov rcx, rax
    rcx = v22202;

    // 0x18112c805: shr rcx, 0x3c
    rcx = t379;

    // 0x18112c809: mov r8, rax
    r8 = v22202;

    // 0x18112c80c: shr r8, 0x20
    r8 = t380;

    // 0x18112c810: shr r8, cl
    r8 = t381;

    // 0x18112c81d: xor r11, r10
    r11 = t382;

    // 0x18112c820: imul r11, r10
    r11 = t383;

    // 0x18112c824: mov rcx, r11
    rcx = v22240;

    // 0x18112c827: shr rcx, 0x3c
    rcx = t384;

    // 0x18112c82b: mov r13, r11
    r13 = v22240;

    // 0x18112c82e: shr r13, 0x20
    r13 = t385;

    // 0x18112c832: shr r13, cl
    r13 = t386;

    // 0x18112c835: xor r8, rax
    r8 = t387;

    // 0x18112c838: imul r8, rdi
    r8 = t388;

    // 0x18112c83c: xor r13, r11
    r13 = t389;

    // 0x18112c83f: imul r13, r10
    r13 = t390;

    // 0x18112c843: xor r13, r8
    r13 = t391;

    // 0x18112c857: xor rax, r13
    rax = t392;

    // 0x18112c864: add rcx, rax
    rcx = t393;

    // 0x18112c867: xor rcx, qword ptr [r12 + 0x120]
    rcx = t394;

    // 0x18112c880: mov rax, r14
    rax = v22165;

    // 0x18112c887: add rax, qword ptr [r12 + 0x50]
    rax = v21062;

    // 0x18112c893: mov rax, qword ptr [r12]
    rax = v21538;

    // 0x18112c89e: mov rax, qword ptr [r12 + 8]
    rax = v20868;

    // 0x18112c8aa: mov rax, qword ptr [r12 + 0x38]
    rax = v20838;

    // 0x18112c8b6: mov rax, qword ptr [r12 + 0xa0]
    rax = v20883;

    // 0x18112c8c5: mov rax, qword ptr [r12 + 0xb8]
    rax = v20880;

    // 0x18112c8d4: mov rax, qword ptr [r12 + 0xc8]
    rax = v20650;

    // 0x18112c8e3: mov rax, qword ptr [r12 + 0xf0]
    rax = v21075;

    // 0x18112c8f2: mov rax, qword ptr [r12 + 0xf8]
    rax = v20874;

    // 0x18112c901: mov rax, qword ptr [r12 + 0x138]
    rax = v20877;

    // 0x18112c910: mov rdi, qword ptr [r12 + 0x80]
    rdi = v20812;

    // 0x18112c933: mov r10, qword ptr [rbp - 0x10]
    r10 = v21637;

    // 0x18112c937: mov rcx, r10
    rcx = v22505;

    // 0x18112c94a: mov r9, qword ptr [rbp - 8]
    r9 = v21762;

    // 0x18112c95c: add rax, rsi
    rax = v22544;

    // 0x18112c98d: mov r13, rax
    r13 = v22605;

    // 0x18112c99c: mov r9, r8
    r9 = v22494;

    // 0x18112ca57: mov rdx, qword ptr [rbp - 0x28]
    rdx = v21624;

    // 0x18112ca6f: mov r13, qword ptr [rbp - 0xa8]
    r13 = v21620;

    // 0x18112ca76: mov rcx, r13
    rcx = v22961;

    // 0x18112ca97: mov rdi, qword ptr [rax + rdx]
    rdi = v18301;

    // 0x18112caa1: mov r10d, edi
    r10 = t395;

    // 0x18112caa4: and r10d, r8d
    r10 = t396;

    // 0x18112caa7: mov rax, qword ptr [rbp - 0x38]
    rax = v22068;

    // 0x18112caab: mov ecx, eax
    rcx = t397;

    // 0x18112caad: and ecx, r8d
    rcx = t398;

    // 0x18112cab3: lea esi, [rdi + rax]
    rsi = t399;

    // 0x18112cab6: mov ecx, esi
    rcx = t399;

    // 0x18112cab8: and ecx, r8d
    rcx = t400;

    // 0x18112cac0: add esi, edx
    rsi = t401;

    // 0x18112cac2: and esi, r8d
    rsi = t402;

    // 0x18112cac5: mov rbx, rdi
    rbx = v22997;

    // 0x18112cac8: shr rbx, 0x18
    rbx = t403;

    // 0x18112cacc: mov r14d, ebx
    r14 = t404;

    // 0x18112cacf: and r14d, r8d
    r14 = t405;

    // 0x18112cad2: mov r11, rax
    r11 = v23012;

    // 0x18112cad5: mov rdx, rax
    rdx = v23012;

    // 0x18112cad8: shr r11, 0x18
    r11 = t406;

    // 0x18112cae3: mov eax, r11d
    rax = t407;

    // 0x18112cae6: and eax, r8d
    rax = t408;

    // 0x18112caf2: seta r9b
    r9 = t409;

    // 0x18112caf6: lea r10d, [r9 + r11]
    r10 = t410;

    // 0x18112cafa: lea eax, [r10 + rbx]
    rax = t411;

    // 0x18112cafe: and eax, r8d
    rax = t412;

    // 0x18112cb03: adc ebx, r10d
    rbx = t413;

    // 0x18112cb06: mov ecx, ebx
    rcx = t413;

    // 0x18112cb08: shl rbx, 0x18
    rbx = t414;

    // 0x18112cb0c: or rsi, rbx
    rsi = t415;

    // 0x18112cb0f: and ecx, r8d
    rcx = t416;

    // 0x18112cb12: shr rdi, 0x30
    rdi = t417;

    // 0x18112cb16: mov rbx, rdx
    rbx = v23086;

    // 0x18112cb19: mov r12, rdx
    r12 = v23086;

    // 0x18112cb1c: shr rbx, 0x30
    rbx = t418;

    // 0x18112cb22: adc di, bx
    rdi = t419;

    // 0x18112cb2a: seta cl
    rcx = t420;

    // 0x18112cb36: sete al
    rax = t421;

    // 0x18112cb39: and eax, r9d
    rax = t422;

    // 0x18112cb3c: or eax, ecx
    rax = t423;

    // 0x18112cb3e: add eax, edi
    rax = t424;

    // 0x18112cb40: shl rax, 0x30
    rax = t425;

    // 0x18112cb4e: and rsi, rcx
    rsi = t426;

    // 0x18112cb58: sub rsi, r14
    rsi = t427;

    // 0x18112cb5b: add rsi, rax
    rsi = t428;

    // 0x18112cb5e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v22386;

    // 0x18112cb65: lea rax, [rdx + 8]
    rax = t429;

    // 0x18112cb73: and rcx, rax
    rcx = t430;

    // 0x18112cb7e: mov rax, rdx
    rax = v23322;

    // 0x18112cb81: shr rax, 0x26
    rax = t431;

    // 0x18112cb89: adc eax, 0
    rax = t432;

    // 0x18112cb8c: shl rax, 0x26
    rax = t433;

    // 0x18112cb90: or rax, rcx
    rax = t434;

    // 0x18112cb9d: mov r10, qword ptr [rbp - 0x28]
    r10 = v21624;

    // 0x18112cba4: mov rdx, r13
    rdx = v22961;

    // 0x18112cba7: mov r9, r13
    r9 = v22961;

    // 0x18112cbaa: sub r9, rax
    r9 = t435;

    // 0x18112cbad: add r9, rcx
    r9 = t436;

    // 0x18112cbb0: mov rcx, r14
    rcx = v23304;

    // 0x18112cbb3: sub rcx, rax
    rcx = t437;

    // 0x18112cbb6: mov rdi, qword ptr [rbp - 8]
    rdi = v21762;

    // 0x18112cbbe: add rax, rcx
    rax = v23383;

    // 0x18112cbc1: sub r9, rcx
    r9 = v23413;

    // 0x18112cbce: add rcx, r9
    rcx = t438;

    // 0x18112cbd1: movzx r13d, byte ptr [rsi + r14]
    r13 = t439;

    // 0x18112cbeb: mov r9, r10
    r9 = v23392;

    // 0x18112cbee: mov rsi, qword ptr [rbp - 0x10]
    rsi = v21637;

    // 0x18112cc09: add r15, rax
    r15 = v23507;

    // 0x18112cc10: mov rax, rcx
    rax = v23470;

    // 0x18112cc13: lea r15d, [rcx + r12]
    r15 = t440;

    // 0x18112cc17: mov ecx, r15d
    rcx = t440;

    // 0x18112cc1f: add r15d, edx
    r15 = t441;

    // 0x18112cc22: and ecx, r8d
    rcx = t442;

    // 0x18112cc25: and r15d, r8d
    r15 = t443;

    // 0x18112cc28: mov rdx, rax
    rdx = v23534;

    // 0x18112cc2b: mov r10, rax
    r10 = v23534;

    // 0x18112cc3e: seta al
    rax = t444;

    // 0x18112cc41: add edx, eax
    rdx = t445;

    // 0x18112cc43: lea esi, [rdx + r11]
    rsi = t446;

    // 0x18112cc47: and esi, r8d
    rsi = t447;

    // 0x18112cc4d: adc r11d, edx
    r11 = t448;

    // 0x18112cc50: and r8d, r11d
    r8 = t449;

    // 0x18112cc53: shl r11, 0x18
    r11 = t450;

    // 0x18112cc57: or r15, r11
    r15 = t451;

    // 0x18112cc5a: mov rcx, r10
    rcx = v23570;

    // 0x18112cc64: adc cx, bx
    rcx = t452;

    // 0x18112cc6c: seta bl
    rbx = t453;

    // 0x18112cc77: sete sil
    rsi = t454;

    // 0x18112cc7b: and esi, eax
    rsi = t455;

    // 0x18112cc7d: or esi, ebx
    rsi = t456;

    // 0x18112cc7f: add esi, ecx
    rsi = t457;

    // 0x18112cc8b: and r15, rax
    r15 = t458;

    // 0x18112cc8e: shl rsi, 0x30
    rsi = t459;

    // 0x18112cc92: sub r15, r14
    r15 = t460;

    // 0x18112cc95: add r15, rsi
    r15 = t461;

    // 0x18112cca2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v21622;

    // 0x18112ccb6: mov eax, r13d
    rax = t439;

    // 0x18112ccc3: lea edx, [r11 + r13]
    rdx = t439;

    // 0x18112ccc7: mov edi, edx
    rdi = t439;

    // 0x18112ccc9: sub dl, cl
    rdx = t462;

    // 0x18112cccb: mov eax, r13d
    rax = t439;

    // 0x18112ccce: shr al, 2
    rax = t463;

    // 0x18112ccd9: imul r15, qword ptr [rbp - 0x40]
    r15 = 0x0;

    // 0x18112ccde: mov ebx, r13d
    rbx = t439;

    // 0x18112cce1: and bl, 7
    rbx = t464;

    // 0x18112cce4: and dil, 7
    rdi = t465;

    // 0x18112cce8: mov r9d, r13d
    r9 = t439;

    // 0x18112cceb: shr r9b, 3
    r9 = t466;

    // 0x18112ccef: mov esi, r9d
    rsi = t467;

    // 0x18112ccf2: and sil, 7
    rsi = t468;

    // 0x18112ccfc: add r9b, al
    r9 = t466;

    // 0x18112cd02: seta bl
    rbx = t469;

    // 0x18112cd05: and dl, 7
    rdx = t470;

    // 0x18112cd0f: add r9b, bl
    r9 = t466;

    // 0x18112cd12: mov r8d, r9d
    r8 = t471;

    // 0x18112cd15: sub r9b, cl
    r9 = t466;

    // 0x18112cd18: sub r9b, r14b
    r9 = t466;

    // 0x18112cd1f: mov r12d, r9d
    r12 = t472;

    // 0x18112cd22: shl r9b, 3
    r9 = t473;

    // 0x18112cd26: or r9b, dl
    r9 = t474;

    // 0x18112cd29: and r8b, 7
    r8 = t475;

    // 0x18112cd2d: and r12b, 7
    r12 = t476;

    // 0x18112cd35: mov edx, r13d
    rdx = t439;

    // 0x18112cd38: shr dl, 6
    rdx = t477;

    // 0x18112cd42: and r13b, r11b
    r13 = t478;

    // 0x18112cd49: shr r13b, 5
    r13 = t478;

    // 0x18112cd50: seta dl
    rdx = t479;

    // 0x18112cd57: sete dil
    rdi = t480;

    // 0x18112cd5b: and dil, bl
    rdi = t481;

    // 0x18112cd5e: or dil, dl
    rdi = t481;

    // 0x18112cd70: sete dl
    rdx = t482;

    // 0x18112cd7d: mov r8, r10
    r8 = v23783;

    // 0x18112cd80: xor r8, rax
    r8 = v24149;

    // 0x18112cd87: mov rcx, r8
    rcx = v24160;

    // 0x18112cd8e: mov rsi, r8
    rsi = v24160;

    // 0x18112cdb1: mov r14, qword ptr [rbp - 0x68]
    r14 = v22494;

    // 0x18112cdb5: mov r8, r14
    r8 = v24220;

    // 0x18112cdb8: xor r8, r10
    r8 = v24218;

    // 0x18112cdbf: mov rcx, r8
    rcx = v24231;

    // 0x18112cdc6: mov rbx, r8
    rbx = v24231;

    // 0x18112cdda: mov r12, r14
    r12 = v24220;

    // 0x18112cddd: xor r12, rsi
    r12 = v24260;

    // 0x18112cde0: imul r12, rsi
    r12 = 0xe713bd16c2b6ab51;

    // 0x18112cde4: mov rcx, r12
    rcx = v24271;

    // 0x18112cdeb: mov rax, r12
    rax = v24271;

    // 0x18112cdff: imul rax, rsi
    rax = 0xe9de9b5367c04969;

    // 0x18112ce1d: mov r10, r14
    r10 = v24220;

    // 0x18112ce20: xor r10, rsi
    r10 = v24338;

    // 0x18112ce27: mov rcx, r10
    rcx = v24349;

    // 0x18112ce2e: mov rbx, r10
    rbx = v24349;

    // 0x18112ce4f: and dl, byte ptr [rbp - 0x48]
    rdx = t479;

    // 0x18112ce52: or dl, byte ptr [rbp - 0x50]
    rdx = t479;

    // 0x18112ce55: add dl, r13b
    rdx = t479;

    // 0x18112ce58: add r11b, byte ptr [rbp - 0x60]
    r11 = t483;

    // 0x18112ce5c: add r11b, dil
    r11 = t483;

    // 0x18112ce5f: sub r11b, dl
    r11 = t483;

    // 0x18112ce62: shl r11b, 6
    r11 = t484;

    // 0x18112ce66: and r9b, 0x3f
    r9 = t485;

    // 0x18112ce6a: or r9b, r11b
    r9 = t486;

    // 0x18112ce7b: imul rdi, qword ptr [rbp - 0x90]
    rdi = 0x0;

    // 0x18112ce83: mov rsi, qword ptr [rbp - 0x28]
    rsi = v21624;

    // 0x18112ce87: mov r13d, dword ptr [rbp - 0x30]
    r13 = 0x1;

    // 0x18112ce9c: sub rdx, rdi
    rdx = v24508;

    // 0x18112ce9f: imul rdx, rsi
    rdx = v24510;

    // 0x18112cea6: sete bl
    rbx = 0x6689e1454ab28600;

    // 0x18112cea9: movabs rsi, 0x131b5923376b4ad9
    rsi = 0x131b5923376b4ad9;

    // 0x18112ceb3: mov r8, r14
    r8 = v24220;

    // 0x18112ceb6: xor r8, rsi
    r8 = v24531;

    // 0x18112ceb9: imul r8, rsi
    r8 = 0xcd26a076e5482bf1;

    // 0x18112cebd: mov rcx, r8
    rcx = v24542;

    // 0x18112cec0: shr rcx, 0x3c
    rcx = 0xc;

    // 0x18112cec4: mov r10, r8
    r10 = v24542;

    // 0x18112cec7: shr r10, 0x20
    r10 = 0xcd26a076;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t494;
    *(uint8_t*)0x7fff001fee7e = t495;
    *(uint8_t*)0x7fff001fee7d = t496;
    *(uint8_t*)0x7fff001fee7c = t497;
    *(uint8_t*)0x7fff001fee7b = t498;
    *(uint8_t*)0x7fff001fee7a = t499;
    *(uint8_t*)0x7fff001fee79 = t500;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t501;
    *(uint8_t*)0x7fff001fee26 = t502;
    *(uint8_t*)0x7fff001fee25 = t503;
    *(uint8_t*)0x7fff001fee24 = t504;
    *(uint8_t*)0x7fff001fee23 = t505;
    *(uint8_t*)0x7fff001fee22 = t506;
    *(uint8_t*)0x7fff001fee21 = t507;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t508;
    *(uint8_t*)0x7fff001feebe = t509;
    *(uint8_t*)0x7fff001feebd = t510;
    *(uint8_t*)0x7fff001feebc = t511;
    *(uint8_t*)0x7fff001feebb = t512;
    *(uint8_t*)0x7fff001feeba = t513;
    *(uint8_t*)0x7fff001feeb9 = t514;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t515;
    *(uint8_t*)0x7fff001feec6 = t516;
    *(uint8_t*)0x7fff001feec5 = t517;
    *(uint8_t*)0x7fff001feec4 = t518;
    *(uint8_t*)0x7fff001feec3 = t519;
    *(uint8_t*)0x7fff001feec2 = t520;
    *(uint8_t*)0x7fff001feec1 = t521;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t522;
    *(uint8_t*)0x7fff001feee6 = t523;
    *(uint8_t*)0x7fff001feee5 = t524;
    *(uint8_t*)0x7fff001feee4 = t525;
    *(uint8_t*)0x7fff001feee3 = t526;
    *(uint8_t*)0x7fff001feee2 = t527;
    *(uint8_t*)0x7fff001feee1 = t528;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t529;
    *(uint8_t*)0x7fff001feefe = t530;
    *(uint8_t*)0x7fff001feefd = t531;
    *(uint8_t*)0x7fff001feefc = t532;
    *(uint8_t*)0x7fff001feefb = t533;
    *(uint8_t*)0x7fff001feefa = t534;
    *(uint8_t*)0x7fff001feef9 = t535;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t536;
    *(uint8_t*)0x7fff001fef0e = t537;
    *(uint8_t*)0x7fff001fef0d = t538;
    *(uint8_t*)0x7fff001fef0c = t539;
    *(uint8_t*)0x7fff001fef0b = t540;
    *(uint8_t*)0x7fff001fef0a = t541;
    *(uint8_t*)0x7fff001fef09 = t542;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t543;
    *(uint8_t*)0x7fff001fef36 = t544;
    *(uint8_t*)0x7fff001fef35 = t545;
    *(uint8_t*)0x7fff001fef34 = t546;
    *(uint8_t*)0x7fff001fef33 = t547;
    *(uint8_t*)0x7fff001fef32 = t548;
    *(uint8_t*)0x7fff001fef31 = t549;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t550;
    *(uint8_t*)0x7fff001fef66 = t551;
    *(uint8_t*)0x7fff001fef65 = t552;
    *(uint8_t*)0x7fff001fef64 = t553;
    *(uint8_t*)0x7fff001fef63 = t554;
    *(uint8_t*)0x7fff001fef62 = t555;
    *(uint8_t*)0x7fff001fef61 = t556;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t557;
    *(uint8_t*)0x7fff001fef7e = t558;
    *(uint8_t*)0x7fff001fef7d = t559;
    *(uint8_t*)0x7fff001fef7c = t560;
    *(uint8_t*)0x7fff001fef7b = t561;
    *(uint8_t*)0x7fff001fef7a = t562;
    *(uint8_t*)0x7fff001fef79 = t563;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t564;
    *(uint8_t*)0x7fff001fefbe = t565;
    *(uint8_t*)0x7fff001fefbd = t566;
    *(uint8_t*)0x7fff001fefbc = t567;
    *(uint8_t*)0x7fff001fefbb = t568;
    *(uint8_t*)0x7fff001fefba = t569;
    *(uint8_t*)0x7fff001fefb9 = t570;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ed72b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816e4367: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816e4378: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181672886: push rbp
    *(uint8_t*)0x7fff001fee37 = t564;
    *(uint8_t*)0x7fff001fee36 = t565;
    *(uint8_t*)0x7fff001fee35 = t566;
    *(uint8_t*)0x7fff001fee34 = t567;
    *(uint8_t*)0x7fff001fee33 = t568;
    *(uint8_t*)0x7fff001fee32 = t569;
    *(uint8_t*)0x7fff001fee31 = t570;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816728c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd4b68a29a051cad;

    // 0x1816728cf: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v2826;

    // 0x1816728e2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd4b68a29a051cae;

    // 0x181672910: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2860;

    // 0x18167293f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2957;

    // 0x181672996: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1816729bc: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x181672a0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7ebca3570f0d7d1;

    // 0x181672a1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3233;

    // 0x181672a65: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3299;

    // 0x181672a7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe49d31c13910ba76;

    // 0x181672aa9: cmp rcx, r8
    *(bytes<0>*)<sym> = t571;

    // 0x181672aac: adc r9d, 0
    *(bytes<0>*)<sym> = t572;

    // 0x181672ad1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3341;

    // 0x181672ae2: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xa9473ec8729b2f8e;

    // 0x181672ae9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3472;

    // 0x181672b13: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3255;

    // 0x181672b41: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x181672b48: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3619;

    // 0x181672b55: mov esi, r15d
    *(bytes<0>*)<sym> = t573;

    // 0x181672b58: and esi, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x181672b5b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t575;

    // 0x181672b61: and ecx, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x181672b6b: mov ebx, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x181672b6e: and ebx, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x181672b71: cmp ecx, esi
    *(bytes<0>*)<sym> = t579;

    // 0x181672b73: adc r9d, 0
    *(bytes<0>*)<sym> = t580;

    // 0x181672b81: and esi, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x181672b8b: mov r10d, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x181672b8e: and r10d, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x181672b91: cmp esi, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x181672b93: adc r9d, 0
    *(bytes<0>*)<sym> = t585;

    // 0x181672bae: and esi, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x181672bb8: cmp r10d, esi
    *(bytes<0>*)<sym> = t587;

    // 0x181672bc1: movzx esi, bl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x181672bea: cmp rdi, r9
    *(bytes<0>*)<sym> = t590;

    // 0x181672bed: adc r15d, 0
    *(bytes<0>*)<sym> = t591;

    // 0x181672c36: mov edi, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x181672c39: and edi, esi
    *(bytes<0>*)<sym> = t593;

    // 0x181672c3b: and eax, esi
    *(bytes<0>*)<sym> = t594;

    // 0x181672c40: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t595;
    *(uint8_t*)0x7fff001fedce = t596;
    *(uint8_t*)0x7fff001fedcd = t597;
    *(uint8_t*)0x7fff001fedcc = t598;
    *(uint8_t*)0x7fff001fedcb = t599;
    *(uint8_t*)0x7fff001fedca = t600;
    *(uint8_t*)0x7fff001fedc9 = t601;
    *(uint64_t*)0x7fff001fedc8 = v3844;

    // 0x181672c48: mov ebx, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x181672c4b: and ebx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x181672c4d: cmp eax, edi
    *(bytes<0>*)<sym> = t604;

    // 0x181672c4f: adc r9d, 0
    *(bytes<0>*)<sym> = t605;

    // 0x181672c53: and esi, r9d
    *(bytes<0>*)<sym> = t606;

    // 0x181672c64: cmp esi, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x181672c6a: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4073;

    // 0x181672c76: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t608;
    *(uint8_t*)0x7fff001fedf6 = t609;
    *(uint8_t*)0x7fff001fedf5 = t610;
    *(uint8_t*)0x7fff001fedf4 = t611;
    *(uint8_t*)0x7fff001fedf3 = t612;
    *(uint8_t*)0x7fff001fedf2 = t613;
    *(uint8_t*)0x7fff001fedf1 = t614;
    *(uint64_t*)0x7fff001fedf0 = v4086;

    // 0x181672c7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t615;
    *(uint8_t*)0x7fff001fed76 = t616;
    *(uint8_t*)0x7fff001fed75 = t617;
    *(uint8_t*)0x7fff001fed74 = t618;
    *(uint8_t*)0x7fff001fed73 = t619;
    *(uint8_t*)0x7fff001fed72 = t620;
    *(uint8_t*)0x7fff001fed71 = t621;
    *(uint64_t*)0x7fff001fed70 = v4099;

    // 0x181672c8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t622;
    *(uint8_t*)0x7fff001fed6e = t623;
    *(uint8_t*)0x7fff001fed6d = t624;
    *(uint8_t*)0x7fff001fed6c = t625;
    *(uint8_t*)0x7fff001fed6b = t626;
    *(uint8_t*)0x7fff001fed6a = t627;
    *(uint8_t*)0x7fff001fed69 = t628;
    *(uint64_t*)0x7fff001fed68 = v4112;

    // 0x181672c9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t629;
    *(uint8_t*)0x7fff001fed7e = t630;
    *(uint8_t*)0x7fff001fed7d = t631;
    *(uint8_t*)0x7fff001fed7c = t632;
    *(uint8_t*)0x7fff001fed7b = t633;
    *(uint8_t*)0x7fff001fed7a = t634;
    *(uint8_t*)0x7fff001fed79 = t635;
    *(uint64_t*)0x7fff001fed78 = v4125;

    // 0x181672cac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t636;
    *(uint8_t*)0x7fff001fed5e = t637;
    *(uint8_t*)0x7fff001fed5d = t638;
    *(uint8_t*)0x7fff001fed5c = t639;
    *(uint8_t*)0x7fff001fed5b = t640;
    *(uint8_t*)0x7fff001fed5a = t641;
    *(uint8_t*)0x7fff001fed59 = t642;
    *(uint64_t*)0x7fff001fed58 = v4138;

    // 0x181672cbb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t643;
    *(uint8_t*)0x7fff001fed66 = t644;
    *(uint8_t*)0x7fff001fed65 = t645;
    *(uint8_t*)0x7fff001fed64 = t646;
    *(uint8_t*)0x7fff001fed63 = t647;
    *(uint8_t*)0x7fff001fed62 = t648;
    *(uint8_t*)0x7fff001fed61 = t649;
    *(uint64_t*)0x7fff001fed60 = v4151;

    // 0x181672cca: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4164;

    // 0x181672cd9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t650;
    *(uint8_t*)0x7fff001fede6 = t651;
    *(uint8_t*)0x7fff001fede5 = t652;
    *(uint8_t*)0x7fff001fede4 = t653;
    *(uint8_t*)0x7fff001fede3 = t654;
    *(uint8_t*)0x7fff001fede2 = t655;
    *(uint8_t*)0x7fff001fede1 = t656;
    *(uint64_t*)0x7fff001fede0 = v4177;

    // 0x181672d04: mov dword ptr [r14 + rdx], r9d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181672d19: movzx eax, dil
    *(bytes<0>*)<sym> = t657;
    *(bytes<0>*)<sym> = t658;

    // 0x181672d2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t659;
    *(uint8_t*)0x7fff001fedee = t660;
    *(uint8_t*)0x7fff001feded = t661;
    *(uint8_t*)0x7fff001fedec = t662;
    *(uint8_t*)0x7fff001fedeb = t663;
    *(uint8_t*)0x7fff001fedea = t664;
    *(uint8_t*)0x7fff001fede9 = t665;
    *(uint64_t*)0x7fff001fede8 = v4253;

    // 0x181672dba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4412;

    // 0x181672de5: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4198;

    // 0x181672df0: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4194;

    // 0x181672dfb: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e05: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e35: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e3d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e47: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x181672e59: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672eab: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672ebe: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672ed3: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672f09: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4988;

    // 0x181672f0d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4963;

    // 0x181673055: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5385;

    // 0x1816730a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde8a50b2efdbcdf9;

    // 0x1816730d6: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5539;

    // 0x1816731bb: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5819;

    // 0x1816731d9: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4859;

    // 0x181673209: mov qword ptr [rcx + r12], r8
    *(uint64_t*)0x7fff001ff020 = v5141;

    // 0x181673224: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52c1f5b9c36cbab9;

    // 0x181673266: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6012;

    // 0x18167334c: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v6280;

    // 0x18167339c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90eb404f123ba5a5;

    // 0x18167340f: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6531;

    // 0x18167349f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6681;

    // 0x1816734b7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6714;

    // 0x1816734d2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6749;

    // 0x181673502: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v6806;

    // 0x181673520: mov qword ptr [rdx], rbx
    *(uint64_t*)0x7fff001fee40 = v6531;

    // 0x181673523: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t666;
    *(uint8_t*)0x7fff001fee7e = t667;
    *(uint8_t*)0x7fff001fee7d = t668;
    *(uint8_t*)0x7fff001fee7c = t669;
    *(uint8_t*)0x7fff001fee7b = t670;
    *(uint8_t*)0x7fff001fee7a = t671;
    *(uint8_t*)0x7fff001fee79 = t672;
    *(uint64_t*)0x7fff001fee78 = v6850;

    // 0x1816735aa: mov qword ptr [rdx + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v7059;

    // 0x18167361e: mov qword ptr [rdx + 0x80], r11
    *(uint64_t*)0x7fff001feec0 = v7226;

    // 0x181673625: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t673;
    *(uint8_t*)0x7fff001feee6 = t674;
    *(uint8_t*)0x7fff001feee5 = t675;
    *(uint8_t*)0x7fff001feee4 = t676;
    *(uint8_t*)0x7fff001feee3 = t677;
    *(uint8_t*)0x7fff001feee2 = t678;
    *(uint8_t*)0x7fff001feee1 = t679;
    *(uint64_t*)0x7fff001feee0 = v6975;

    // 0x181673672: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t680;
    *(uint8_t*)0x7fff001fef0e = t681;
    *(uint8_t*)0x7fff001fef0d = t682;
    *(uint8_t*)0x7fff001fef0c = t683;
    *(uint8_t*)0x7fff001fef0b = t684;
    *(uint8_t*)0x7fff001fef0a = t685;
    *(uint8_t*)0x7fff001fef09 = t686;
    *(uint64_t*)0x7fff001fef08 = v7354;

    // 0x1816736ad: mov qword ptr [rdx + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v7453;

    // 0x1816736c9: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7482;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t687;
    *(uint8_t*)0x7fff001feff6 = t688;
    *(uint8_t*)0x7fff001feff5 = t689;
    *(uint8_t*)0x7fff001feff4 = t690;
    *(uint8_t*)0x7fff001feff3 = t691;
    *(uint8_t*)0x7fff001feff2 = t692;
    *(uint8_t*)0x7fff001feff1 = t693;
    *(uint64_t*)0x7fff001feff0 = v7617;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t694;
    *(uint8_t*)0x7fff001fefee = t695;
    *(uint8_t*)0x7fff001fefed = t696;
    *(uint8_t*)0x7fff001fefec = t697;
    *(uint8_t*)0x7fff001fefeb = t698;
    *(uint8_t*)0x7fff001fefea = t699;
    *(uint8_t*)0x7fff001fefe9 = t700;
    *(uint64_t*)0x7fff001fefe8 = v7621;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t701;
    *(uint8_t*)0x7fff001fefe6 = t702;
    *(uint8_t*)0x7fff001fefe5 = t703;
    *(uint8_t*)0x7fff001fefe4 = t704;
    *(uint8_t*)0x7fff001fefe3 = t705;
    *(uint8_t*)0x7fff001fefe2 = t706;
    *(uint8_t*)0x7fff001fefe1 = t707;
    *(uint64_t*)0x7fff001fefe0 = v7641;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v7631;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t708;
    *(uint8_t*)0x7fff001fefd6 = t709;
    *(uint8_t*)0x7fff001fefd5 = t710;
    *(uint8_t*)0x7fff001fefd4 = t711;
    *(uint8_t*)0x7fff001fefd3 = t712;
    *(uint8_t*)0x7fff001fefd2 = t713;
    *(uint8_t*)0x7fff001fefd1 = t714;
    *(uint64_t*)0x7fff001fefd0 = v7637;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t715;
    *(uint8_t*)0x7fff001fefce = t716;
    *(uint8_t*)0x7fff001fefcd = t717;
    *(uint8_t*)0x7fff001fefcc = t718;
    *(uint8_t*)0x7fff001fefcb = t719;
    *(uint8_t*)0x7fff001fefca = t720;
    *(uint8_t*)0x7fff001fefc9 = t721;
    *(uint64_t*)0x7fff001fefc8 = v7595;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t722;
    *(uint8_t*)0x7fff001fefc6 = t723;
    *(uint8_t*)0x7fff001fefc5 = t724;
    *(uint8_t*)0x7fff001fefc4 = t725;
    *(uint8_t*)0x7fff001fefc3 = t726;
    *(uint8_t*)0x7fff001fefc2 = t727;
    *(uint8_t*)0x7fff001fefc1 = t728;
    *(uint64_t*)0x7fff001fefc0 = v7651;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t729;
    *(uint8_t*)0x7fff001fefbe = t730;
    *(uint8_t*)0x7fff001fefbd = t731;
    *(uint8_t*)0x7fff001fefbc = t732;
    *(uint8_t*)0x7fff001fefbb = t733;
    *(uint8_t*)0x7fff001fefba = t734;
    *(uint8_t*)0x7fff001fefb9 = t735;
    *(uint64_t*)0x7fff001fefb8 = v7629;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t736;
    *(uint8_t*)0x7fff001fee4e = t737;
    *(uint8_t*)0x7fff001fee4d = t738;
    *(uint8_t*)0x7fff001fee4c = t739;
    *(uint8_t*)0x7fff001fee4b = t740;
    *(uint8_t*)0x7fff001fee4a = t741;
    *(uint8_t*)0x7fff001fee49 = t742;
    *(uint64_t*)0x7fff001fee48 = v7841;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7649;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v7910;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t743;
    *(uint8_t*)0x7fff001fee7e = t744;
    *(uint8_t*)0x7fff001fee7d = t745;
    *(uint8_t*)0x7fff001fee7c = t746;
    *(uint8_t*)0x7fff001fee7b = t747;
    *(uint8_t*)0x7fff001fee7a = t748;
    *(uint8_t*)0x7fff001fee79 = t749;
    *(uint64_t*)0x7fff001fee78 = v7811;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v7924;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t750;
    *(uint8_t*)0x7fff001fee26 = t751;
    *(uint8_t*)0x7fff001fee25 = t752;
    *(uint8_t*)0x7fff001fee24 = t753;
    *(uint8_t*)0x7fff001fee23 = t754;
    *(uint8_t*)0x7fff001fee22 = t755;
    *(uint8_t*)0x7fff001fee21 = t756;
    *(uint64_t*)0x7fff001fee20 = v7835;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v8035;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t757;
    *(uint8_t*)0x7fff001feebe = t758;
    *(uint8_t*)0x7fff001feebd = t759;
    *(uint8_t*)0x7fff001feebc = t760;
    *(uint8_t*)0x7fff001feebb = t761;
    *(uint8_t*)0x7fff001feeba = t762;
    *(uint8_t*)0x7fff001feeb9 = t763;
    *(uint64_t*)0x7fff001feeb8 = v7804;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v7785;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v7613;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t764;
    *(uint8_t*)0x7fff001feee6 = t765;
    *(uint8_t*)0x7fff001feee5 = t766;
    *(uint8_t*)0x7fff001feee4 = t767;
    *(uint8_t*)0x7fff001feee3 = t768;
    *(uint8_t*)0x7fff001feee2 = t769;
    *(uint8_t*)0x7fff001feee1 = t770;
    *(uint64_t*)0x7fff001feee0 = v7856;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t771;
    *(uint8_t*)0x7fff001feefe = t772;
    *(uint8_t*)0x7fff001feefd = t773;
    *(uint8_t*)0x7fff001feefc = t774;
    *(uint8_t*)0x7fff001feefb = t775;
    *(uint8_t*)0x7fff001feefa = t776;
    *(uint8_t*)0x7fff001feef9 = t777;
    *(uint64_t*)0x7fff001feef8 = v7853;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8051;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8199;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t778;
    *(uint8_t*)0x7fff001fef0e = t779;
    *(uint8_t*)0x7fff001fef0d = t780;
    *(uint8_t*)0x7fff001fef0c = t781;
    *(uint8_t*)0x7fff001fef0b = t782;
    *(uint8_t*)0x7fff001fef0a = t783;
    *(uint8_t*)0x7fff001fef09 = t784;
    *(uint64_t*)0x7fff001fef08 = v7623;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t785;
    *(uint8_t*)0x7fff001fef36 = t786;
    *(uint8_t*)0x7fff001fef35 = t787;
    *(uint8_t*)0x7fff001fef34 = t788;
    *(uint8_t*)0x7fff001fef33 = t789;
    *(uint8_t*)0x7fff001fef32 = t790;
    *(uint8_t*)0x7fff001fef31 = t791;
    *(uint64_t*)0x7fff001fef30 = v8048;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7847;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t792;
    *(uint8_t*)0x7fff001fef66 = t793;
    *(uint8_t*)0x7fff001fef65 = t794;
    *(uint8_t*)0x7fff001fef64 = t795;
    *(uint8_t*)0x7fff001fef63 = t796;
    *(uint8_t*)0x7fff001fef62 = t797;
    *(uint8_t*)0x7fff001fef61 = t798;
    *(uint64_t*)0x7fff001fef60 = v7844;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t799;
    *(uint8_t*)0x7fff001fef7e = t800;
    *(uint8_t*)0x7fff001fef7d = t801;
    *(uint8_t*)0x7fff001fef7c = t802;
    *(uint8_t*)0x7fff001fef7b = t803;
    *(uint8_t*)0x7fff001fef7a = t804;
    *(uint8_t*)0x7fff001fef79 = t805;
    *(uint64_t*)0x7fff001fef78 = v7850;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v8212;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t806;
    *(uint8_t*)0x7fff001fefbe = t807;
    *(uint8_t*)0x7fff001fefbd = t808;
    *(uint8_t*)0x7fff001fefbc = t809;
    *(uint8_t*)0x7fff001fefbb = t810;
    *(uint8_t*)0x7fff001fefba = t811;
    *(uint8_t*)0x7fff001fefb9 = t812;
    *(uint64_t*)0x7fff001fefb8 = v7838;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7655;

    // 0x1803c155e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8478;

    // 0x180d19784: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8511;

    // 0x180d19795: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8532;

    // 0x180aa56c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t806;
    *(uint8_t*)0x7fff001fee36 = t807;
    *(uint8_t*)0x7fff001fee35 = t808;
    *(uint8_t*)0x7fff001fee34 = t809;
    *(uint8_t*)0x7fff001fee33 = t810;
    *(uint8_t*)0x7fff001fee32 = t811;
    *(uint8_t*)0x7fff001fee31 = t812;
    *(uint64_t*)0x7fff001fee30 = v7838;

    // 0x180aa56d2: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v8595;

    // 0x180aa56de: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t813;
    *(uint8_t*)0x7fff001fedbe = t814;
    *(uint8_t*)0x7fff001fedbd = t815;
    *(uint8_t*)0x7fff001fedbc = t816;
    *(uint8_t*)0x7fff001fedbb = t817;
    *(uint8_t*)0x7fff001fedba = t818;
    *(uint8_t*)0x7fff001fedb9 = t819;
    *(uint64_t*)0x7fff001fedb8 = v8608;

    // 0x180aa56e7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t820;
    *(uint8_t*)0x7fff001fed56 = t821;
    *(uint8_t*)0x7fff001fed55 = t822;
    *(uint8_t*)0x7fff001fed54 = t823;
    *(uint8_t*)0x7fff001fed53 = t824;
    *(uint8_t*)0x7fff001fed52 = t825;
    *(uint8_t*)0x7fff001fed51 = t826;
    *(uint64_t*)0x7fff001fed50 = v8621;

    // 0x180aa56f3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t827;
    *(uint8_t*)0x7fff001fed3e = t828;
    *(uint8_t*)0x7fff001fed3d = t829;
    *(uint8_t*)0x7fff001fed3c = t830;
    *(uint8_t*)0x7fff001fed3b = t831;
    *(uint8_t*)0x7fff001fed3a = t832;
    *(uint8_t*)0x7fff001fed39 = t833;
    *(uint64_t*)0x7fff001fed38 = v8634;

    // 0x180aa5720: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd6479d0c81d2b37;

    // 0x180aa5733: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd6479d0c81d2b38;

    // 0x180aa573c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8691;

    // 0x180aa574a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8708;

    // 0x180aa5770: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8774;

    // 0x180aa5782: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v8593;

    // 0x180aa578a: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v8804;

    // 0x180aa5798: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v8823;

    // 0x180aa57a6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t834;
    *(uint8_t*)0x7fff001fed66 = t835;
    *(uint8_t*)0x7fff001fed65 = t836;
    *(uint8_t*)0x7fff001fed64 = t837;
    *(uint8_t*)0x7fff001fed63 = t838;
    *(uint8_t*)0x7fff001fed62 = t839;
    *(uint8_t*)0x7fff001fed61 = t840;
    *(uint64_t*)0x7fff001fed60 = v8836;

    // 0x180aa57b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t841;
    *(uint8_t*)0x7fff001fedf6 = t842;
    *(uint8_t*)0x7fff001fedf5 = t843;
    *(uint8_t*)0x7fff001fedf4 = t844;
    *(uint8_t*)0x7fff001fedf3 = t845;
    *(uint8_t*)0x7fff001fedf2 = t846;
    *(uint8_t*)0x7fff001fedf1 = t847;
    *(uint64_t*)0x7fff001fedf0 = v8849;

    // 0x180aa57bf: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t848;
    *(uint8_t*)0x7fff001fed26 = t849;
    *(uint8_t*)0x7fff001fed25 = t850;
    *(uint8_t*)0x7fff001fed24 = t851;
    *(uint8_t*)0x7fff001fed23 = t852;
    *(uint8_t*)0x7fff001fed22 = t853;
    *(uint8_t*)0x7fff001fed21 = t854;
    *(uint64_t*)0x7fff001fed20 = v8862;

    // 0x180aa57cd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t855;
    *(uint8_t*)0x7fff001fed2e = t856;
    *(uint8_t*)0x7fff001fed2d = t857;
    *(uint8_t*)0x7fff001fed2c = t858;
    *(uint8_t*)0x7fff001fed2b = t859;
    *(uint8_t*)0x7fff001fed2a = t860;
    *(uint8_t*)0x7fff001fed29 = t861;
    *(uint64_t*)0x7fff001fed28 = v8875;

    // 0x180aa57db: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v8888;

    // 0x180aa57e9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t862;
    *(uint8_t*)0x7fff001fed4e = t863;
    *(uint8_t*)0x7fff001fed4d = t864;
    *(uint8_t*)0x7fff001fed4c = t865;
    *(uint8_t*)0x7fff001fed4b = t866;
    *(uint8_t*)0x7fff001fed4a = t867;
    *(uint8_t*)0x7fff001fed49 = t868;
    *(uint64_t*)0x7fff001fed48 = v8901;

    // 0x180aa57f7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t869;
    *(uint8_t*)0x7fff001fedd6 = t870;
    *(uint8_t*)0x7fff001fedd5 = t871;
    *(uint8_t*)0x7fff001fedd4 = t872;
    *(uint8_t*)0x7fff001fedd3 = t873;
    *(uint8_t*)0x7fff001fedd2 = t874;
    *(uint8_t*)0x7fff001fedd1 = t875;
    *(uint64_t*)0x7fff001fedd0 = v8914;

    // 0x180aa5802: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8927;

    // 0x180aa580d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t876;
    *(uint8_t*)0x7fff001fedce = t877;
    *(uint8_t*)0x7fff001fedcd = t878;
    *(uint8_t*)0x7fff001fedcc = t879;
    *(uint8_t*)0x7fff001fedcb = t880;
    *(uint8_t*)0x7fff001fedca = t881;
    *(uint8_t*)0x7fff001fedc9 = t882;
    *(uint64_t*)0x7fff001fedc8 = v8940;

    // 0x180aa5968: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x10;

    // 0x180aa597b: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa598e: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa59cc: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v9532;

    // 0x180aa59d8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9558;

    // 0x180aa59fc: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9613;

    // 0x180aa5a1c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xeae0b4ecacf6fa17;

    // 0x180aa5a23: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v9652;

    // 0x180aa5a36: cmp r10, rax
    *(bytes<0>*)<sym> = 0xeae0b4ecacf6fa18;

    // 0x180aa5a40: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9684;

    // 0x180aa5a9f: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v8647;

    // 0x180aa5ae7: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v9849;

    // 0x180aa5afc: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v9750;

    // 0x180aa5b0c: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180aa5b15: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa5b26: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v9980;

    // 0x180aa5b31: mov dword ptr [rax + rdx], r8d
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint32_t*)0x7fff001ff058 = 0x0;

    // 0x180aa5b39: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t883;

    // 0x180aa5b3c: and ecx, eax
    *(bytes<0>*)<sym> = t884;

    // 0x180aa5b4a: cmp ecx, 8
    *(bytes<0>*)<sym> = t885;

    // 0x180aa5b51: add edx, esi
    *(bytes<0>*)<sym> = t886;

    // 0x180aa5b67: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t887;

    // 0x180aa5b71: and r9d, esi
    *(bytes<0>*)<sym> = t888;

    // 0x180aa5b74: add r9d, edi
    *(bytes<0>*)<sym> = t889;

    // 0x180aa5b90: mov edx, r8d
    *(bytes<0>*)<sym> = t890;

    // 0x180aa5b93: and edx, ecx
    *(bytes<0>*)<sym> = t891;

    // 0x180aa5b95: and eax, ecx
    *(bytes<0>*)<sym> = t892;

    // 0x180aa5b9e: mov edi, esi
    *(bytes<0>*)<sym> = t893;

    // 0x180aa5ba0: and edi, ecx
    *(bytes<0>*)<sym> = t894;

    // 0x180aa5ba2: cmp eax, edx
    *(bytes<0>*)<sym> = t895;

    // 0x180aa5ba4: adc esi, 0
    *(bytes<0>*)<sym> = t896;

    // 0x180aa5ba7: and ecx, esi
    *(bytes<0>*)<sym> = t897;

    // 0x180aa5bb7: cmp ecx, edi
    *(bytes<0>*)<sym> = t898;

    // 0x180aa5bc9: movzx eax, dl
    *(bytes<0>*)<sym> = t899;
    *(bytes<0>*)<sym> = t900;

    // 0x180aa5be0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10272;

    // 0x180aa5c04: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t901;
    *(uint8_t*)0x7fff001fedee = t902;
    *(uint8_t*)0x7fff001feded = t903;
    *(uint8_t*)0x7fff001fedec = t904;
    *(uint8_t*)0x7fff001fedeb = t905;
    *(uint8_t*)0x7fff001fedea = t906;
    *(uint8_t*)0x7fff001fede9 = t907;
    *(uint64_t*)0x7fff001fede8 = v10326;

    // 0x180aa5c15: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v9682;

    // 0x180aa5c40: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v10386;

    // 0x180aa5c62: mov ebx, r10d
    *(bytes<0>*)<sym> = t908;

    // 0x180aa5d6d: mov ebx, eax
    *(bytes<0>*)<sym> = t909;

    // 0x180aa5dbd: mov edi, edx
    *(bytes<0>*)<sym> = t910;

    // 0x180aa5ea5: movzx eax, r12b
    *(bytes<0>*)<sym> = t911;
    *(bytes<0>*)<sym> = t912;

    // 0x180aa603a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11588;

    // 0x180aa6080: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11668;

    // 0x180aa6192: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff027 = t913;
    *(uint8_t*)0x7fff001ff026 = t914;
    *(uint8_t*)0x7fff001ff025 = t915;
    *(uint8_t*)0x7fff001ff024 = t916;
    *(uint8_t*)0x7fff001ff023 = t917;
    *(uint8_t*)0x7fff001ff022 = t918;
    *(uint8_t*)0x7fff001ff021 = t919;
    *(uint64_t*)0x7fff001ff020 = v11540;

    // 0x180aa61b0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x626aa56d66a88161;

    // 0x180aa61ed: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v12087;

    // 0x180aa62b1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v12318;

    // 0x180aa62fa: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12416;

    // 0x180aa6324: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v12472;

    // 0x180aa6328: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v12476;

    // 0x180aa6375: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12591;

    // 0x180aa6383: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12608;

    // 0x180aa63b4: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v11196;

    // 0x180aa63d7: cmp rax, r10
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180aa63de: cmp r10, r11
    *(bytes<0>*)<sym> = v12695;

    // 0x180aa6415: and r11d, r10d
    *(bytes<0>*)<sym> = t920;

    // 0x180aa644e: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v12616;

    // 0x180aa6452: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t921;
    *(uint8_t*)0x7fff001fee7e = t922;
    *(uint8_t*)0x7fff001fee7d = t923;
    *(uint8_t*)0x7fff001fee7c = t924;
    *(uint8_t*)0x7fff001fee7b = t925;
    *(uint8_t*)0x7fff001fee7a = t926;
    *(uint8_t*)0x7fff001fee79 = t927;
    *(uint64_t*)0x7fff001fee78 = v12903;

    // 0x180aa64ea: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t928;
    *(uint8_t*)0x7fff001feebe = t929;
    *(uint8_t*)0x7fff001feebd = t930;
    *(uint8_t*)0x7fff001feebc = t931;
    *(uint8_t*)0x7fff001feebb = t932;
    *(uint8_t*)0x7fff001feeba = t933;
    *(uint8_t*)0x7fff001feeb9 = t934;
    *(uint64_t*)0x7fff001feeb8 = v13109;

    // 0x180aa650c: cmp qword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = v11668;

    // 0x180aa6582: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v13051;

    // 0x180aa65d0: mov qword ptr [rcx + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v13405;

    // 0x180aa6639: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t935;
    *(uint8_t*)0x7fff001feefe = t936;
    *(uint8_t*)0x7fff001feefd = t937;
    *(uint8_t*)0x7fff001feefc = t938;
    *(uint8_t*)0x7fff001feefb = t939;
    *(uint8_t*)0x7fff001feefa = t940;
    *(uint8_t*)0x7fff001feef9 = t941;
    *(uint64_t*)0x7fff001feef8 = v13568;

    // 0x180aa669f: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t942;
    *(uint8_t*)0x7fff001fef0e = t943;
    *(uint8_t*)0x7fff001fef0d = t944;
    *(uint8_t*)0x7fff001fef0c = t945;
    *(uint8_t*)0x7fff001fef0b = t946;
    *(uint8_t*)0x7fff001fef0a = t947;
    *(uint8_t*)0x7fff001fef09 = t948;
    *(uint64_t*)0x7fff001fef08 = v13725;

    // 0x180aa66be: mov qword ptr [r12 + 0xf8], r10
    *(uint64_t*)0x7fff001fef38 = v13772;

    // 0x180aa66ef: mov qword ptr [r12 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v13844;

    // 0x180aa6706: cmp qword ptr [rbp - 0x48], 0
    *(bytes<0>*)<sym> = v12318;

    // 0x180aa6739: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t949;
    *(uint8_t*)0x7fff001fefbe = t950;
    *(uint8_t*)0x7fff001fefbd = t951;
    *(uint8_t*)0x7fff001fefbc = t952;
    *(uint8_t*)0x7fff001fefbb = t953;
    *(uint8_t*)0x7fff001fefba = t954;
    *(uint8_t*)0x7fff001fefb9 = t955;
    *(uint64_t*)0x7fff001fefb8 = v13937;

    // 0x180aa6766: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13974;

    // 0x180aa677f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14003;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t956;
    *(uint8_t*)0x7fff001feff6 = t957;
    *(uint8_t*)0x7fff001feff5 = t958;
    *(uint8_t*)0x7fff001feff4 = t959;
    *(uint8_t*)0x7fff001feff3 = t960;
    *(uint8_t*)0x7fff001feff2 = t961;
    *(uint8_t*)0x7fff001feff1 = t962;
    *(uint64_t*)0x7fff001feff0 = v14176;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t963;
    *(uint8_t*)0x7fff001fefee = t964;
    *(uint8_t*)0x7fff001fefed = t965;
    *(uint8_t*)0x7fff001fefec = t966;
    *(uint8_t*)0x7fff001fefeb = t967;
    *(uint8_t*)0x7fff001fefea = t968;
    *(uint8_t*)0x7fff001fefe9 = t969;
    *(uint64_t*)0x7fff001fefe8 = v14180;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t970;
    *(uint8_t*)0x7fff001fefe6 = t971;
    *(uint8_t*)0x7fff001fefe5 = t972;
    *(uint8_t*)0x7fff001fefe4 = t973;
    *(uint8_t*)0x7fff001fefe3 = t974;
    *(uint8_t*)0x7fff001fefe2 = t975;
    *(uint8_t*)0x7fff001fefe1 = t976;
    *(uint64_t*)0x7fff001fefe0 = v14200;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v14190;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t977;
    *(uint8_t*)0x7fff001fefd6 = t978;
    *(uint8_t*)0x7fff001fefd5 = t979;
    *(uint8_t*)0x7fff001fefd4 = t980;
    *(uint8_t*)0x7fff001fefd3 = t981;
    *(uint8_t*)0x7fff001fefd2 = t982;
    *(uint8_t*)0x7fff001fefd1 = t983;
    *(uint64_t*)0x7fff001fefd0 = v14196;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t984;
    *(uint8_t*)0x7fff001fefce = t985;
    *(uint8_t*)0x7fff001fefcd = t986;
    *(uint8_t*)0x7fff001fefcc = t987;
    *(uint8_t*)0x7fff001fefcb = t988;
    *(uint8_t*)0x7fff001fefca = t989;
    *(uint8_t*)0x7fff001fefc9 = t990;
    *(uint64_t*)0x7fff001fefc8 = v14154;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t991;
    *(uint8_t*)0x7fff001fefc6 = t992;
    *(uint8_t*)0x7fff001fefc5 = t993;
    *(uint8_t*)0x7fff001fefc4 = t994;
    *(uint8_t*)0x7fff001fefc3 = t995;
    *(uint8_t*)0x7fff001fefc2 = t996;
    *(uint8_t*)0x7fff001fefc1 = t997;
    *(uint64_t*)0x7fff001fefc0 = v14210;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t998;
    *(uint8_t*)0x7fff001fefbe = t999;
    *(uint8_t*)0x7fff001fefbd = t1000;
    *(uint8_t*)0x7fff001fefbc = t1001;
    *(uint8_t*)0x7fff001fefbb = t1002;
    *(uint8_t*)0x7fff001fefba = t1003;
    *(uint8_t*)0x7fff001fefb9 = t1004;
    *(uint64_t*)0x7fff001fefb8 = v14188;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v14342;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1005;
    *(uint8_t*)0x7fff001fee4e = t1006;
    *(uint8_t*)0x7fff001fee4d = t1007;
    *(uint8_t*)0x7fff001fee4c = t1008;
    *(uint8_t*)0x7fff001fee4b = t1009;
    *(uint8_t*)0x7fff001fee4a = t1010;
    *(uint8_t*)0x7fff001fee49 = t1011;
    *(uint64_t*)0x7fff001fee48 = v14400;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v14208;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v14469;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t1012;
    *(uint8_t*)0x7fff001fee7e = t1013;
    *(uint8_t*)0x7fff001fee7d = t1014;
    *(uint8_t*)0x7fff001fee7c = t1015;
    *(uint8_t*)0x7fff001fee7b = t1016;
    *(uint8_t*)0x7fff001fee7a = t1017;
    *(uint8_t*)0x7fff001fee79 = t1018;
    *(uint64_t*)0x7fff001fee78 = v14370;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v14483;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1019;
    *(uint8_t*)0x7fff001fee26 = t1020;
    *(uint8_t*)0x7fff001fee25 = t1021;
    *(uint8_t*)0x7fff001fee24 = t1022;
    *(uint8_t*)0x7fff001fee23 = t1023;
    *(uint8_t*)0x7fff001fee22 = t1024;
    *(uint8_t*)0x7fff001fee21 = t1025;
    *(uint64_t*)0x7fff001fee20 = v14394;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v14594;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t1026;
    *(uint8_t*)0x7fff001feebe = t1027;
    *(uint8_t*)0x7fff001feebd = t1028;
    *(uint8_t*)0x7fff001feebc = t1029;
    *(uint8_t*)0x7fff001feebb = t1030;
    *(uint8_t*)0x7fff001feeba = t1031;
    *(uint8_t*)0x7fff001feeb9 = t1032;
    *(uint64_t*)0x7fff001feeb8 = v14363;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v14344;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v14172;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t1033;
    *(uint8_t*)0x7fff001feee6 = t1034;
    *(uint8_t*)0x7fff001feee5 = t1035;
    *(uint8_t*)0x7fff001feee4 = t1036;
    *(uint8_t*)0x7fff001feee3 = t1037;
    *(uint8_t*)0x7fff001feee2 = t1038;
    *(uint8_t*)0x7fff001feee1 = t1039;
    *(uint64_t*)0x7fff001feee0 = v14415;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t1040;
    *(uint8_t*)0x7fff001feefe = t1041;
    *(uint8_t*)0x7fff001feefd = t1042;
    *(uint8_t*)0x7fff001feefc = t1043;
    *(uint8_t*)0x7fff001feefb = t1044;
    *(uint8_t*)0x7fff001feefa = t1045;
    *(uint8_t*)0x7fff001feef9 = t1046;
    *(uint64_t*)0x7fff001feef8 = v14412;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v14610;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v14758;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1047;
    *(uint8_t*)0x7fff001fef0e = t1048;
    *(uint8_t*)0x7fff001fef0d = t1049;
    *(uint8_t*)0x7fff001fef0c = t1050;
    *(uint8_t*)0x7fff001fef0b = t1051;
    *(uint8_t*)0x7fff001fef0a = t1052;
    *(uint8_t*)0x7fff001fef09 = t1053;
    *(uint64_t*)0x7fff001fef08 = v14182;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t1054;
    *(uint8_t*)0x7fff001fef36 = t1055;
    *(uint8_t*)0x7fff001fef35 = t1056;
    *(uint8_t*)0x7fff001fef34 = t1057;
    *(uint8_t*)0x7fff001fef33 = t1058;
    *(uint8_t*)0x7fff001fef32 = t1059;
    *(uint8_t*)0x7fff001fef31 = t1060;
    *(uint64_t*)0x7fff001fef30 = v14607;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v14406;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t1061;
    *(uint8_t*)0x7fff001fef66 = t1062;
    *(uint8_t*)0x7fff001fef65 = t1063;
    *(uint8_t*)0x7fff001fef64 = t1064;
    *(uint8_t*)0x7fff001fef63 = t1065;
    *(uint8_t*)0x7fff001fef62 = t1066;
    *(uint8_t*)0x7fff001fef61 = t1067;
    *(uint64_t*)0x7fff001fef60 = v14403;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t1068;
    *(uint8_t*)0x7fff001fef7e = t1069;
    *(uint8_t*)0x7fff001fef7d = t1070;
    *(uint8_t*)0x7fff001fef7c = t1071;
    *(uint8_t*)0x7fff001fef7b = t1072;
    *(uint8_t*)0x7fff001fef7a = t1073;
    *(uint8_t*)0x7fff001fef79 = t1074;
    *(uint64_t*)0x7fff001fef78 = v14409;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v14771;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1075;
    *(uint8_t*)0x7fff001fefbe = t1076;
    *(uint8_t*)0x7fff001fefbd = t1077;
    *(uint8_t*)0x7fff001fefbc = t1078;
    *(uint8_t*)0x7fff001fefbb = t1079;
    *(uint8_t*)0x7fff001fefba = t1080;
    *(uint8_t*)0x7fff001fefb9 = t1081;
    *(uint64_t*)0x7fff001fefb8 = v14397;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v14214;

    // 0x1803dd8c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v15037;

    // 0x180b613ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v15070;

    // 0x180b61410: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15091;

    // 0x1807eefd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t1075;
    *(uint8_t*)0x7fff001fee36 = t1076;
    *(uint8_t*)0x7fff001fee35 = t1077;
    *(uint8_t*)0x7fff001fee34 = t1078;
    *(uint8_t*)0x7fff001fee33 = t1079;
    *(uint8_t*)0x7fff001fee32 = t1080;
    *(uint8_t*)0x7fff001fee31 = t1081;
    *(uint64_t*)0x7fff001fee30 = v14397;

    // 0x1807eefe3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v15154;

    // 0x1807eefef: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1082;
    *(uint8_t*)0x7fff001fedd6 = t1083;
    *(uint8_t*)0x7fff001fedd5 = t1084;
    *(uint8_t*)0x7fff001fedd4 = t1085;
    *(uint8_t*)0x7fff001fedd3 = t1086;
    *(uint8_t*)0x7fff001fedd2 = t1087;
    *(uint8_t*)0x7fff001fedd1 = t1088;
    *(uint64_t*)0x7fff001fedd0 = v15167;

    // 0x1807eeff8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1089;
    *(uint8_t*)0x7fff001fed2e = t1090;
    *(uint8_t*)0x7fff001fed2d = t1091;
    *(uint8_t*)0x7fff001fed2c = t1092;
    *(uint8_t*)0x7fff001fed2b = t1093;
    *(uint8_t*)0x7fff001fed2a = t1094;
    *(uint8_t*)0x7fff001fed29 = t1095;
    *(uint64_t*)0x7fff001fed28 = v15180;

    // 0x1807ef004: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v15193;

    // 0x1807ef027: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7fd0d477c158c502;

    // 0x1807ef03a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v15206;

    // 0x1807ef07b: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v15152;

    // 0x1807ef086: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1096;
    *(uint8_t*)0x7fff001fed3e = t1097;
    *(uint8_t*)0x7fff001fed3d = t1098;
    *(uint8_t*)0x7fff001fed3c = t1099;
    *(uint8_t*)0x7fff001fed3b = t1100;
    *(uint8_t*)0x7fff001fed3a = t1101;
    *(uint8_t*)0x7fff001fed39 = t1102;
    *(uint64_t*)0x7fff001fed38 = v15313;

    // 0x1807ef098: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v15330;

    // 0x1807ef0a6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1103;
    *(uint8_t*)0x7fff001fed26 = t1104;
    *(uint8_t*)0x7fff001fed25 = t1105;
    *(uint8_t*)0x7fff001fed24 = t1106;
    *(uint8_t*)0x7fff001fed23 = t1107;
    *(uint8_t*)0x7fff001fed22 = t1108;
    *(uint8_t*)0x7fff001fed21 = t1109;
    *(uint64_t*)0x7fff001fed20 = v15343;

    // 0x1807ef0b4: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t1110;
    *(uint8_t*)0x7fff001fed16 = t1111;
    *(uint8_t*)0x7fff001fed15 = t1112;
    *(uint8_t*)0x7fff001fed14 = t1113;
    *(uint8_t*)0x7fff001fed13 = t1114;
    *(uint8_t*)0x7fff001fed12 = t1115;
    *(uint8_t*)0x7fff001fed11 = t1116;
    *(uint64_t*)0x7fff001fed10 = v15356;

    // 0x1807ef0c2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t1117;
    *(uint8_t*)0x7fff001fed1e = t1118;
    *(uint8_t*)0x7fff001fed1d = t1119;
    *(uint8_t*)0x7fff001fed1c = t1120;
    *(uint8_t*)0x7fff001fed1b = t1121;
    *(uint8_t*)0x7fff001fed1a = t1122;
    *(uint8_t*)0x7fff001fed19 = t1123;
    *(uint64_t*)0x7fff001fed18 = v15369;

    // 0x1807ef0d0: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v15382;

    // 0x1807ef0de: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t1124;
    *(uint8_t*)0x7fff001fed06 = t1125;
    *(uint8_t*)0x7fff001fed05 = t1126;
    *(uint8_t*)0x7fff001fed04 = t1127;
    *(uint8_t*)0x7fff001fed03 = t1128;
    *(uint8_t*)0x7fff001fed02 = t1129;
    *(uint8_t*)0x7fff001fed01 = t1130;
    *(uint64_t*)0x7fff001fed00 = v15395;

    // 0x1807ef0ec: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1131;
    *(uint8_t*)0x7fff001feda6 = t1132;
    *(uint8_t*)0x7fff001feda5 = t1133;
    *(uint8_t*)0x7fff001feda4 = t1134;
    *(uint8_t*)0x7fff001feda3 = t1135;
    *(uint8_t*)0x7fff001feda2 = t1136;
    *(uint8_t*)0x7fff001feda1 = t1137;
    *(uint64_t*)0x7fff001feda0 = v15408;

    // 0x1807ef0fa: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v15421;

    // 0x1807ef108: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v15434;

    // 0x1807ef116: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v15447;

    // 0x1807ef124: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t1138;
    *(uint8_t*)0x7fff001fecde = t1139;
    *(uint8_t*)0x7fff001fecdd = t1140;
    *(uint8_t*)0x7fff001fecdc = t1141;
    *(uint8_t*)0x7fff001fecdb = t1142;
    *(uint8_t*)0x7fff001fecda = t1143;
    *(uint8_t*)0x7fff001fecd9 = t1144;
    *(uint64_t*)0x7fff001fecd8 = v15460;

    // 0x1807ef12b: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fecc7 = 0x9d;
    *(uint8_t*)0x7fff001fecc6 = 0x10;
    *(uint8_t*)0x7fff001fecc5 = 0xe1;
    *(uint8_t*)0x7fff001fecc4 = 0x97;
    *(uint64_t*)0x7fff001fecc0 = v15294;

    // 0x1807ef17c: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v15271;

    // 0x1807ef22c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xa302a0e628d007eb;

    // 0x1807ef23f: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xa302a0e628d007ec;

    // 0x1807ef245: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15753;

    // 0x1807ef25c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x29370cd22c842072;

    // 0x1807ef263: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v15785;

    // 0x1807ef271: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x29370cd22c842071;

    // 0x1807ef2c3: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v15894;

    // 0x1807ef2ce: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x9d;
    *(uint8_t*)0x7fff001fece6 = 0x10;
    *(uint8_t*)0x7fff001fece5 = 0xe1;
    *(uint8_t*)0x7fff001fece4 = 0x97;
    *(uint8_t*)0x7fff001fece3 = 0x73;
    *(uint8_t*)0x7fff001fece2 = 0x22;
    *(uint8_t*)0x7fff001fece1 = 0x10;
    *(uint64_t*)0x7fff001fece0 = v15907;

    // 0x1807ef2d9: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v15920;

    // 0x1807ef2e4: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v15933;

    // 0x1807ef2ef: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v15946;

    // 0x1807ef304: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v15961;

    // 0x1807ef352: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v15227;

    // 0x1807ef36b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v16083;

    // 0x1807ef407: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v16240;

    // 0x1807ef41b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v16265;

    // 0x1807ef448: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v16211;

    // 0x1807ef452: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x6f7a;

    // 0x1807ef45e: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x1086;

    // 0x1807ef487: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x19bb;

    // 0x1807ef49b: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x6644;

    // 0x1807ef4a2: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x19bc;

    // 0x1807ef4c9: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v16564;

    // 0x1807ef4d7: mov eax, r8d
    *(bytes<0>*)<sym> = t1145;

    // 0x1807ef4da: and eax, r14d
    *(bytes<0>*)<sym> = t1146;

    // 0x1807ef4dd: lea edx, [r8 + 8]
    *(bytes<0>*)<sym> = t1147;

    // 0x1807ef4e4: and r10d, r14d
    *(bytes<0>*)<sym> = t1148;

    // 0x1807ef4ee: mov esi, ecx
    *(bytes<0>*)<sym> = t1149;

    // 0x1807ef4f0: and esi, r14d
    *(bytes<0>*)<sym> = t1150;

    // 0x1807ef4f3: cmp r10d, eax
    *(bytes<0>*)<sym> = t1151;

    // 0x1807ef4f6: adc ecx, 0
    *(bytes<0>*)<sym> = t1152;

    // 0x1807ef502: and eax, r14d
    *(bytes<0>*)<sym> = t1153;

    // 0x1807ef50c: cmp eax, esi
    *(bytes<0>*)<sym> = t1154;

    // 0x1807ef511: movzx eax, cl
    *(bytes<0>*)<sym> = t1155;
    *(bytes<0>*)<sym> = t1156;

    // 0x1807ef538: mov ecx, r8d
    *(bytes<0>*)<sym> = t1145;

    // 0x1807ef53b: and ecx, eax
    *(bytes<0>*)<sym> = t1157;

    // 0x1807ef53d: and edx, eax
    *(bytes<0>*)<sym> = t1158;

    // 0x1807ef546: mov ebx, r9d
    *(bytes<0>*)<sym> = t1159;

    // 0x1807ef549: and ebx, eax
    *(bytes<0>*)<sym> = t1160;

    // 0x1807ef54b: cmp edx, ecx
    *(bytes<0>*)<sym> = t1161;

    // 0x1807ef54d: adc r9d, 0
    *(bytes<0>*)<sym> = t1162;

    // 0x1807ef551: and eax, r9d
    *(bytes<0>*)<sym> = t1163;

    // 0x1807ef562: cmp eax, ebx
    *(bytes<0>*)<sym> = t1164;

    // 0x1807ef575: movzx ecx, cx
    *(bytes<0>*)<sym> = t1165;
    *(bytes<0>*)<sym> = t1166;

    // 0x1807ef5ab: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t1167;
    *(uint8_t*)0x7fff001fedde = t1168;
    *(uint8_t*)0x7fff001feddd = t1169;
    *(uint8_t*)0x7fff001feddc = t1170;
    *(uint8_t*)0x7fff001feddb = t1171;
    *(uint8_t*)0x7fff001fedda = t1172;
    *(uint8_t*)0x7fff001fedd9 = t1173;
    *(uint64_t*)0x7fff001fedd8 = v16922;

    // 0x1807ef61a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17045;

    // 0x1807ef625: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v17072;

    // 0x1807ef659: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef665: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef699: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef69f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef6ae: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef7b8: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v17379;

    // 0x1807ef7cd: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v17649;

    // 0x1807ef7d4: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t1174;
    *(uint8_t*)0x7fff001fed6e = t1175;
    *(uint8_t*)0x7fff001fed6d = t1176;
    *(uint8_t*)0x7fff001fed6c = t1177;
    *(uint8_t*)0x7fff001fed6b = t1178;
    *(uint8_t*)0x7fff001fed6a = t1179;
    *(uint8_t*)0x7fff001fed69 = t1180;
    *(uint64_t*)0x7fff001fed68 = v17668;

    // 0x1807ef827: cmp r11, rcx
    *(bytes<0>*)<sym> = t1181;

    // 0x1807ef836: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1807ef84a: and ecx, edi
    *(bytes<0>*)<sym> = t1182;

    // 0x1807ef84f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t1183;
    *(uint8_t*)0x7fff001fed7e = t1184;
    *(uint8_t*)0x7fff001fed7d = t1185;
    *(uint8_t*)0x7fff001fed7c = t1186;
    *(uint8_t*)0x7fff001fed7b = t1187;
    *(uint8_t*)0x7fff001fed7a = t1188;
    *(uint8_t*)0x7fff001fed79 = t1189;
    *(uint64_t*)0x7fff001fed78 = v17800;

    // 0x1807ef911: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v18026;

    // 0x1807ef93d: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v17793;

    // 0x1807ef975: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6e849c4b1e48b652;

    // 0x1807ef9ab: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v18214;

    // 0x1807ef9bc: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v18243;

    // 0x1807efa8b: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v15208;

    // 0x1807efaa8: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18522;

    // 0x1807efaf7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd986720410754c6e;

    // 0x1807efb2e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18678;

    // 0x1807efb3f: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t1190;
    *(uint8_t*)0x7fff001fed9e = t1191;
    *(uint8_t*)0x7fff001fed9d = t1192;
    *(uint8_t*)0x7fff001fed9c = t1193;
    *(uint8_t*)0x7fff001fed9b = t1194;
    *(uint8_t*)0x7fff001fed9a = t1195;
    *(uint8_t*)0x7fff001fed99 = t1196;
    *(uint64_t*)0x7fff001fed98 = v18301;

    // 0x1807efb49: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v18539;

    // 0x1807efc37: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v18990;

    // 0x1807efc7a: mov qword ptr [r14 + rcx], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v19062;

    // 0x1807efc95: cmp r15, rax
    *(bytes<0>*)<sym> = 0x73bbbbfd151a2ca1;

    // 0x1807efcdb: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x5b;
    *(uint8_t*)0x7fff001fedee = 0x7b;
    *(uint8_t*)0x7fff001feded = 0x8a;
    *(uint8_t*)0x7fff001fedec = 0xb;
    *(uint8_t*)0x7fff001fedeb = 0x9b;
    *(uint8_t*)0x7fff001fedea = 0xd2;
    *(uint8_t*)0x7fff001fede9 = 0x28;
    *(uint64_t*)0x7fff001fede8 = v19178;

    // 0x1807efd21: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1197;
    *(uint8_t*)0x7fff001fede6 = t1198;
    *(uint8_t*)0x7fff001fede5 = t1199;
    *(uint8_t*)0x7fff001fede4 = t1200;
    *(uint8_t*)0x7fff001fede3 = t1201;
    *(uint8_t*)0x7fff001fede2 = t1202;
    *(uint8_t*)0x7fff001fede1 = t1203;
    *(uint64_t*)0x7fff001fede0 = v19270;

    // 0x1807efd25: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1197;
    *(uint8_t*)0x7fff001fee46 = t1198;
    *(uint8_t*)0x7fff001fee45 = t1199;
    *(uint8_t*)0x7fff001fee44 = t1200;
    *(uint8_t*)0x7fff001fee43 = t1201;
    *(uint8_t*)0x7fff001fee42 = t1202;
    *(uint8_t*)0x7fff001fee41 = t1203;
    *(uint64_t*)0x7fff001fee40 = v19270;

    // 0x1807efd41: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v19123;

    // 0x1807efd4f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1204;
    *(uint8_t*)0x7fff001fee4e = t1205;
    *(uint8_t*)0x7fff001fee4d = t1206;
    *(uint8_t*)0x7fff001fee4c = t1207;
    *(uint8_t*)0x7fff001fee4b = t1208;
    *(uint8_t*)0x7fff001fee4a = t1209;
    *(uint8_t*)0x7fff001fee49 = t1210;
    *(uint64_t*)0x7fff001fee48 = v19340;

    // 0x1807efd95: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1211;
    *(uint8_t*)0x7fff001fee7e = t1212;
    *(uint8_t*)0x7fff001fee7d = t1213;
    *(uint8_t*)0x7fff001fee7c = t1214;
    *(uint8_t*)0x7fff001fee7b = t1215;
    *(uint8_t*)0x7fff001fee7a = t1216;
    *(uint8_t*)0x7fff001fee79 = t1217;
    *(uint64_t*)0x7fff001fee78 = v19443;

    // 0x1807efdaf: mov qword ptr [r12 + 0x78], rcx
    *(uint64_t*)0x7fff001feeb8 = v19478;

    // 0x1807efde9: mov qword ptr [r12 + 0x80], rdi
    *(uint64_t*)0x7fff001feec0 = v19565;

    // 0x1807efe06: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t1218;
    *(uint8_t*)0x7fff001feefe = t1219;
    *(uint8_t*)0x7fff001feefd = t1220;
    *(uint8_t*)0x7fff001feefc = t1221;
    *(uint8_t*)0x7fff001feefb = t1222;
    *(uint8_t*)0x7fff001feefa = t1223;
    *(uint8_t*)0x7fff001feef9 = t1224;
    *(uint64_t*)0x7fff001feef8 = v19600;

    // 0x1807efe26: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t1225;
    *(uint8_t*)0x7fff001fef0e = t1226;
    *(uint8_t*)0x7fff001fef0d = t1227;
    *(uint8_t*)0x7fff001fef0c = t1228;
    *(uint8_t*)0x7fff001fef0b = t1229;
    *(uint8_t*)0x7fff001fef0a = t1230;
    *(uint8_t*)0x7fff001fef09 = t1231;
    *(uint64_t*)0x7fff001fef08 = v19635;

    // 0x1807efe34: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v19338;

    // 0x1807efe3f: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1232;
    *(uint8_t*)0x7fff001fef36 = t1233;
    *(uint8_t*)0x7fff001fef35 = t1234;
    *(uint8_t*)0x7fff001fef34 = t1235;
    *(uint8_t*)0x7fff001fef33 = t1236;
    *(uint8_t*)0x7fff001fef32 = t1237;
    *(uint8_t*)0x7fff001fef31 = t1238;
    *(uint64_t*)0x7fff001fef30 = v19679;

    // 0x1807efe5f: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v19714;

    // 0x1807efebc: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t1239;
    *(uint8_t*)0x7fff001fef66 = t1240;
    *(uint8_t*)0x7fff001fef65 = t1241;
    *(uint8_t*)0x7fff001fef64 = t1242;
    *(uint8_t*)0x7fff001fef63 = t1243;
    *(uint8_t*)0x7fff001fef62 = t1244;
    *(uint8_t*)0x7fff001fef61 = t1245;
    *(uint64_t*)0x7fff001fef60 = v19757;

    // 0x1807efedf: mov qword ptr [r12 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t1246;
    *(uint8_t*)0x7fff001fef7e = t1247;
    *(uint8_t*)0x7fff001fef7d = t1248;
    *(uint8_t*)0x7fff001fef7c = t1249;
    *(uint8_t*)0x7fff001fef7b = t1250;
    *(uint8_t*)0x7fff001fef7a = t1251;
    *(uint8_t*)0x7fff001fef79 = t1252;
    *(uint64_t*)0x7fff001fef78 = v19783;

    // 0x1807efee7: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v19854;

    // 0x1807efeef: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v19846;

    // 0x1807effb3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20050;

    // 0x1807f0028: mov qword ptr [r12 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v20221;

    // 0x1807f0048: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t1253;
    *(uint8_t*)0x7fff001fefbe = t1254;
    *(uint8_t*)0x7fff001fefbd = t1255;
    *(uint8_t*)0x7fff001fefbc = t1256;
    *(uint8_t*)0x7fff001fefbb = t1257;
    *(uint8_t*)0x7fff001fefba = t1258;
    *(uint8_t*)0x7fff001fefb9 = t1259;
    *(uint64_t*)0x7fff001fefb8 = v20256;

    // 0x1807f0081: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1260;
    *(uint8_t*)0x7fff001fefde = t1261;
    *(uint8_t*)0x7fff001fefdd = t1262;
    *(uint8_t*)0x7fff001fefdc = t1263;
    *(uint8_t*)0x7fff001fefdb = t1264;
    *(uint8_t*)0x7fff001fefda = t1265;
    *(uint8_t*)0x7fff001fefd9 = t1266;
    *(uint64_t*)0x7fff001fefd8 = v20327;

    // 0x1807f00b7: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v20396;

    // 0x1807f00ec: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v20449;

    // 0x1803d886f: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x1803d8874;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1267;
    *(uint8_t*)0x7fff001feff6 = t1268;
    *(uint8_t*)0x7fff001feff5 = t1269;
    *(uint8_t*)0x7fff001feff4 = t1270;
    *(uint8_t*)0x7fff001feff3 = t1271;
    *(uint8_t*)0x7fff001feff2 = t1272;
    *(uint8_t*)0x7fff001feff1 = t1273;
    *(uint64_t*)0x7fff001feff0 = v20644;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1274;
    *(uint8_t*)0x7fff001fefee = t1275;
    *(uint8_t*)0x7fff001fefed = t1276;
    *(uint8_t*)0x7fff001fefec = t1277;
    *(uint8_t*)0x7fff001fefeb = t1278;
    *(uint8_t*)0x7fff001fefea = t1279;
    *(uint8_t*)0x7fff001fefe9 = t1280;
    *(uint64_t*)0x7fff001fefe8 = v20648;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1281;
    *(uint8_t*)0x7fff001fefe6 = t1282;
    *(uint8_t*)0x7fff001fefe5 = t1283;
    *(uint8_t*)0x7fff001fefe4 = t1284;
    *(uint8_t*)0x7fff001fefe3 = t1285;
    *(uint8_t*)0x7fff001fefe2 = t1286;
    *(uint8_t*)0x7fff001fefe1 = t1287;
    *(uint64_t*)0x7fff001fefe0 = v20668;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v20658;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1288;
    *(uint8_t*)0x7fff001fefd6 = t1289;
    *(uint8_t*)0x7fff001fefd5 = t1290;
    *(uint8_t*)0x7fff001fefd4 = t1291;
    *(uint8_t*)0x7fff001fefd3 = t1292;
    *(uint8_t*)0x7fff001fefd2 = t1293;
    *(uint8_t*)0x7fff001fefd1 = t1294;
    *(uint64_t*)0x7fff001fefd0 = v20664;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1295;
    *(uint8_t*)0x7fff001fefce = t1296;
    *(uint8_t*)0x7fff001fefcd = t1297;
    *(uint8_t*)0x7fff001fefcc = t1298;
    *(uint8_t*)0x7fff001fefcb = t1299;
    *(uint8_t*)0x7fff001fefca = t1300;
    *(uint8_t*)0x7fff001fefc9 = t1301;
    *(uint64_t*)0x7fff001fefc8 = v20622;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1302;
    *(uint8_t*)0x7fff001fefc6 = t1303;
    *(uint8_t*)0x7fff001fefc5 = t1304;
    *(uint8_t*)0x7fff001fefc4 = t1305;
    *(uint8_t*)0x7fff001fefc3 = t1306;
    *(uint8_t*)0x7fff001fefc2 = t1307;
    *(uint8_t*)0x7fff001fefc1 = t1308;
    *(uint64_t*)0x7fff001fefc0 = v20678;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1309;
    *(uint8_t*)0x7fff001fefbe = t1310;
    *(uint8_t*)0x7fff001fefbd = t1311;
    *(uint8_t*)0x7fff001fefbc = t1312;
    *(uint8_t*)0x7fff001fefbb = t1313;
    *(uint8_t*)0x7fff001fefba = t1314;
    *(uint8_t*)0x7fff001fefb9 = t1315;
    *(uint64_t*)0x7fff001fefb8 = v20656;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803d887c: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x1803d8881;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1316;
    *(uint8_t*)0x7fff001fee4e = t1317;
    *(uint8_t*)0x7fff001fee4d = t1318;
    *(uint8_t*)0x7fff001fee4c = t1319;
    *(uint8_t*)0x7fff001fee4b = t1320;
    *(uint8_t*)0x7fff001fee4a = t1321;
    *(uint8_t*)0x7fff001fee49 = t1322;
    *(uint64_t*)0x7fff001fee48 = v20868;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v20676;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v20937;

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
    *(uint8_t*)0x7fff001fee7f = t1323;
    *(uint8_t*)0x7fff001fee7e = t1324;
    *(uint8_t*)0x7fff001fee7d = t1325;
    *(uint8_t*)0x7fff001fee7c = t1326;
    *(uint8_t*)0x7fff001fee7b = t1327;
    *(uint8_t*)0x7fff001fee7a = t1328;
    *(uint8_t*)0x7fff001fee79 = t1329;
    *(uint64_t*)0x7fff001fee78 = v20838;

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
    *(uint64_t*)0x7fff001fee28 = v20951;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1330;
    *(uint8_t*)0x7fff001fee26 = t1331;
    *(uint8_t*)0x7fff001fee25 = t1332;
    *(uint8_t*)0x7fff001fee24 = t1333;
    *(uint8_t*)0x7fff001fee23 = t1334;
    *(uint8_t*)0x7fff001fee22 = t1335;
    *(uint8_t*)0x7fff001fee21 = t1336;
    *(uint64_t*)0x7fff001fee20 = v20862;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v21062;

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
    *(uint8_t*)0x7fff001feebf = t1337;
    *(uint8_t*)0x7fff001feebe = t1338;
    *(uint8_t*)0x7fff001feebd = t1339;
    *(uint8_t*)0x7fff001feebc = t1340;
    *(uint8_t*)0x7fff001feebb = t1341;
    *(uint8_t*)0x7fff001feeba = t1342;
    *(uint8_t*)0x7fff001feeb9 = t1343;
    *(uint64_t*)0x7fff001feeb8 = v20831;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = 0x94;
    *(uint8_t*)0x7fff001feec6 = 0xd0;
    *(uint8_t*)0x7fff001feec5 = 0x49;
    *(uint8_t*)0x7fff001feec4 = 0xbb;
    *(uint8_t*)0x7fff001feec3 = 0x13;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0x11;
    *(uint64_t*)0x7fff001feec0 = v20812;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v20640;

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
    *(uint8_t*)0x7fff001feee7 = t1344;
    *(uint8_t*)0x7fff001feee6 = t1345;
    *(uint8_t*)0x7fff001feee5 = t1346;
    *(uint8_t*)0x7fff001feee4 = t1347;
    *(uint8_t*)0x7fff001feee3 = t1348;
    *(uint8_t*)0x7fff001feee2 = t1349;
    *(uint8_t*)0x7fff001feee1 = t1350;
    *(uint64_t*)0x7fff001feee0 = v20883;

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
    *(uint8_t*)0x7fff001feeff = t1351;
    *(uint8_t*)0x7fff001feefe = t1352;
    *(uint8_t*)0x7fff001feefd = t1353;
    *(uint8_t*)0x7fff001feefc = t1354;
    *(uint8_t*)0x7fff001feefb = t1355;
    *(uint8_t*)0x7fff001feefa = t1356;
    *(uint8_t*)0x7fff001feef9 = t1357;
    *(uint64_t*)0x7fff001feef8 = v20880;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v21078;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v21226;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1358;
    *(uint8_t*)0x7fff001fef0e = t1359;
    *(uint8_t*)0x7fff001fef0d = t1360;
    *(uint8_t*)0x7fff001fef0c = t1361;
    *(uint8_t*)0x7fff001fef0b = t1362;
    *(uint8_t*)0x7fff001fef0a = t1363;
    *(uint8_t*)0x7fff001fef09 = t1364;
    *(uint64_t*)0x7fff001fef08 = v20650;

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
    *(uint8_t*)0x7fff001fef37 = t1365;
    *(uint8_t*)0x7fff001fef36 = t1366;
    *(uint8_t*)0x7fff001fef35 = t1367;
    *(uint8_t*)0x7fff001fef34 = t1368;
    *(uint8_t*)0x7fff001fef33 = t1369;
    *(uint8_t*)0x7fff001fef32 = t1370;
    *(uint8_t*)0x7fff001fef31 = t1371;
    *(uint64_t*)0x7fff001fef30 = v21075;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v20874;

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
    *(uint8_t*)0x7fff001fef67 = t1372;
    *(uint8_t*)0x7fff001fef66 = t1373;
    *(uint8_t*)0x7fff001fef65 = t1374;
    *(uint8_t*)0x7fff001fef64 = t1375;
    *(uint8_t*)0x7fff001fef63 = t1376;
    *(uint8_t*)0x7fff001fef62 = t1377;
    *(uint8_t*)0x7fff001fef61 = t1378;
    *(uint64_t*)0x7fff001fef60 = v20871;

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
    *(uint8_t*)0x7fff001fef7f = t1379;
    *(uint8_t*)0x7fff001fef7e = t1380;
    *(uint8_t*)0x7fff001fef7d = t1381;
    *(uint8_t*)0x7fff001fef7c = t1382;
    *(uint8_t*)0x7fff001fef7b = t1383;
    *(uint8_t*)0x7fff001fef7a = t1384;
    *(uint8_t*)0x7fff001fef79 = t1385;
    *(uint64_t*)0x7fff001fef78 = v20877;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v21239;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1386;
    *(uint8_t*)0x7fff001fefbe = t1387;
    *(uint8_t*)0x7fff001fefbd = t1388;
    *(uint8_t*)0x7fff001fefbc = t1389;
    *(uint8_t*)0x7fff001fefbb = t1390;
    *(uint8_t*)0x7fff001fefba = t1391;
    *(uint8_t*)0x7fff001fefb9 = t1392;
    *(uint64_t*)0x7fff001fefb8 = v20865;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v20682;

    // 0x1803d888b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v21505;

    // 0x180aa6846: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x85;
    *(uint8_t*)0x7fff001fee46 = 0xf5;
    *(uint8_t*)0x7fff001fee45 = 0xed;
    *(uint8_t*)0x7fff001fee44 = 0xf2;
    *(uint8_t*)0x7fff001fee43 = 0x37;
    *(uint8_t*)0x7fff001fee42 = 0x54;
    *(uint8_t*)0x7fff001fee41 = 0x62;
    *(uint64_t*)0x7fff001fee40 = v21538;

    // 0x180aa6857: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x70;
    *(uint8_t*)0x7fff001fefde = 0x86;
    *(uint8_t*)0x7fff001fefdd = 0x3e;
    *(uint8_t*)0x7fff001fefdc = 0x27;
    *(uint8_t*)0x7fff001fefdb = 0xc6;
    *(uint8_t*)0x7fff001fefda = 0xb;
    *(uint8_t*)0x7fff001fefd9 = 0x48;
    *(uint64_t*)0x7fff001fefd8 = v21559;

    // 0x18112c5ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t1386;
    *(uint8_t*)0x7fff001fee36 = t1387;
    *(uint8_t*)0x7fff001fee35 = t1388;
    *(uint8_t*)0x7fff001fee34 = t1389;
    *(uint8_t*)0x7fff001fee33 = t1390;
    *(uint8_t*)0x7fff001fee32 = t1391;
    *(uint8_t*)0x7fff001fee31 = t1392;
    *(uint64_t*)0x7fff001fee30 = v20865;

    // 0x18112c626: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21637;

    // 0x18112c647: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf65d9a1395fdb5e4;

    // 0x18112c64e: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21691;

    // 0x18112c65e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x160ec379a22ba674;

    // 0x18112c664: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x18112c671: cmp r14, rax
    *(bytes<0>*)<sym> = 0x160ec379a22ba673;

    // 0x18112c67c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21742;

    // 0x18112c686: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v21762;

    // 0x18112c6ff: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21622;

    // 0x18112c738: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v21842;

    // 0x18112c756: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x70;
    *(uint8_t*)0x7fff001fee0e = 0x86;
    *(uint8_t*)0x7fff001fee0d = 0x3e;
    *(uint8_t*)0x7fff001fee0c = 0x27;
    *(uint8_t*)0x7fff001fee0b = 0xc6;
    *(uint8_t*)0x7fff001fee0a = 0xb;
    *(uint8_t*)0x7fff001fee09 = 0x48;
    *(uint64_t*)0x7fff001fee08 = v21624;

    // 0x18112c76a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x42;
    *(uint8_t*)0x7fff001fed4e = 0xdf;
    *(uint8_t*)0x7fff001fed4d = 0x67;
    *(uint8_t*)0x7fff001fed4c = 0xc5;
    *(uint8_t*)0x7fff001fed4b = 0x6a;
    *(uint8_t*)0x7fff001fed4a = 0x3c;
    *(uint8_t*)0x7fff001fed49 = 0xa2;
    *(uint64_t*)0x7fff001fed48 = v22021;

    // 0x18112c776: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t1393;
    *(uint8_t*)0x7fff001fed06 = t1394;
    *(uint8_t*)0x7fff001fed05 = t1395;
    *(uint8_t*)0x7fff001fed04 = t1396;
    *(uint8_t*)0x7fff001fed03 = t1397;
    *(uint8_t*)0x7fff001fed02 = t1398;
    *(uint8_t*)0x7fff001fed01 = t1399;
    *(uint64_t*)0x7fff001fed00 = v22049;

    // 0x18112c7d0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4db3b0b960b1191a;

    // 0x18112c7e0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22158;

    // 0x18112c7f4: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t1400;
    *(uint8_t*)0x7fff001fedfe = t1401;
    *(uint8_t*)0x7fff001fedfd = t1402;
    *(uint8_t*)0x7fff001fedfc = t1403;
    *(uint8_t*)0x7fff001fedfb = t1404;
    *(uint8_t*)0x7fff001fedfa = t1405;
    *(uint8_t*)0x7fff001fedf9 = t1406;
    *(uint64_t*)0x7fff001fedf8 = v22068;

    // 0x18112c846: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t1407;
    *(uint8_t*)0x7fff001fed36 = t1408;
    *(uint8_t*)0x7fff001fed35 = t1409;
    *(uint8_t*)0x7fff001fed34 = t1410;
    *(uint8_t*)0x7fff001fed33 = t1411;
    *(uint8_t*)0x7fff001fed32 = t1412;
    *(uint8_t*)0x7fff001fed31 = t1413;
    *(uint64_t*)0x7fff001fed30 = v22291;

    // 0x18112c86f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t1414;
    *(uint8_t*)0x7fff001fed86 = t1415;
    *(uint8_t*)0x7fff001fed85 = t1416;
    *(uint8_t*)0x7fff001fed84 = t1417;
    *(uint8_t*)0x7fff001fed83 = t1418;
    *(uint8_t*)0x7fff001fed82 = t1419;
    *(uint8_t*)0x7fff001fed81 = t1420;
    *(uint64_t*)0x7fff001fed80 = v22328;

    // 0x18112c88c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v22354;

    // 0x18112c897: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x85;
    *(uint8_t*)0x7fff001fed6e = 0xf5;
    *(uint8_t*)0x7fff001fed6d = 0xed;
    *(uint8_t*)0x7fff001fed6c = 0xf2;
    *(uint8_t*)0x7fff001fed6b = 0x37;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0x62;
    *(uint64_t*)0x7fff001fed68 = v22373;

    // 0x18112c8a3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t1421;
    *(uint8_t*)0x7fff001fedae = t1422;
    *(uint8_t*)0x7fff001fedad = t1423;
    *(uint8_t*)0x7fff001fedac = t1424;
    *(uint8_t*)0x7fff001fedab = t1425;
    *(uint8_t*)0x7fff001fedaa = t1426;
    *(uint8_t*)0x7fff001feda9 = t1427;
    *(uint64_t*)0x7fff001feda8 = v22386;

    // 0x18112c8af: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t1428;
    *(uint8_t*)0x7fff001fed46 = t1429;
    *(uint8_t*)0x7fff001fed45 = t1430;
    *(uint8_t*)0x7fff001fed44 = t1431;
    *(uint8_t*)0x7fff001fed43 = t1432;
    *(uint8_t*)0x7fff001fed42 = t1433;
    *(uint8_t*)0x7fff001fed41 = t1434;
    *(uint64_t*)0x7fff001fed40 = v22399;

    // 0x18112c8be: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1435;
    *(uint8_t*)0x7fff001fed2e = t1436;
    *(uint8_t*)0x7fff001fed2d = t1437;
    *(uint8_t*)0x7fff001fed2c = t1438;
    *(uint8_t*)0x7fff001fed2b = t1439;
    *(uint8_t*)0x7fff001fed2a = t1440;
    *(uint8_t*)0x7fff001fed29 = t1441;
    *(uint64_t*)0x7fff001fed28 = v22412;

    // 0x18112c8cd: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1442;
    *(uint8_t*)0x7fff001fed26 = t1443;
    *(uint8_t*)0x7fff001fed25 = t1444;
    *(uint8_t*)0x7fff001fed24 = t1445;
    *(uint8_t*)0x7fff001fed23 = t1446;
    *(uint8_t*)0x7fff001fed22 = t1447;
    *(uint8_t*)0x7fff001fed21 = t1448;
    *(uint64_t*)0x7fff001fed20 = v22425;

    // 0x18112c8dc: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t1449;
    *(uint8_t*)0x7fff001fed16 = t1450;
    *(uint8_t*)0x7fff001fed15 = t1451;
    *(uint8_t*)0x7fff001fed14 = t1452;
    *(uint8_t*)0x7fff001fed13 = t1453;
    *(uint8_t*)0x7fff001fed12 = t1454;
    *(uint8_t*)0x7fff001fed11 = t1455;
    *(uint64_t*)0x7fff001fed10 = v22438;

    // 0x18112c8eb: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t1456;
    *(uint8_t*)0x7fff001fed1e = t1457;
    *(uint8_t*)0x7fff001fed1d = t1458;
    *(uint8_t*)0x7fff001fed1c = t1459;
    *(uint8_t*)0x7fff001fed1b = t1460;
    *(uint8_t*)0x7fff001fed1a = t1461;
    *(uint8_t*)0x7fff001fed19 = t1462;
    *(uint64_t*)0x7fff001fed18 = v22451;

    // 0x18112c8fa: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v22464;

    // 0x18112c909: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1463;
    *(uint8_t*)0x7fff001fed7e = t1464;
    *(uint8_t*)0x7fff001fed7d = t1465;
    *(uint8_t*)0x7fff001fed7c = t1466;
    *(uint8_t*)0x7fff001fed7b = t1467;
    *(uint8_t*)0x7fff001fed7a = t1468;
    *(uint8_t*)0x7fff001fed79 = t1469;
    *(uint64_t*)0x7fff001fed78 = v22477;

    // 0x18112c952: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v21620;

    // 0x18112c96f: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x94;
    *(uint8_t*)0x7fff001fed3e = 0xd0;
    *(uint8_t*)0x7fff001fed3d = 0x49;
    *(uint8_t*)0x7fff001fed3c = 0xbb;
    *(uint8_t*)0x7fff001fed3b = 0x13;
    *(uint8_t*)0x7fff001fed3a = 0x31;
    *(uint8_t*)0x7fff001fed39 = 0x11;
    *(uint64_t*)0x7fff001fed38 = v22564;

    // 0x18112c990: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v22605;

    // 0x18112c9b6: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22494;

    // 0x18112c9cc: cmp ax, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112c9d6: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112c9ff: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112ca07: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112ca15: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112ca3f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22906;

    // 0x18112ca46: mov dword ptr [r15 + r13], edx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint32_t*)0x7fff001ff06c = 0x0;

    // 0x18112ca5b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb9799cfea5962dc6;

    // 0x18112caa1: mov r10d, edi
    *(bytes<0>*)<sym> = t1470;

    // 0x18112caa4: and r10d, r8d
    *(bytes<0>*)<sym> = t1471;

    // 0x18112caab: mov ecx, eax
    *(bytes<0>*)<sym> = t1472;

    // 0x18112caad: and ecx, r8d
    *(bytes<0>*)<sym> = t1473;

    // 0x18112cab0: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = t1474;
    *(uint8_t*)0x7fff001fee1e = t1475;
    *(uint8_t*)0x7fff001fee1d = t1476;
    *(uint8_t*)0x7fff001fee1c = t1477;
    *(uint32_t*)0x7fff001fee1c = v23017;

    // 0x18112cab3: lea esi, [rdi + rax]
    *(bytes<0>*)<sym> = t1478;

    // 0x18112cab8: and ecx, r8d
    *(bytes<0>*)<sym> = t1479;

    // 0x18112cac0: add esi, edx
    *(bytes<0>*)<sym> = t1480;

    // 0x18112cac2: and esi, r8d
    *(bytes<0>*)<sym> = t1481;

    // 0x18112cacc: mov r14d, ebx
    *(bytes<0>*)<sym> = t1482;

    // 0x18112cacf: and r14d, r8d
    *(bytes<0>*)<sym> = t1483;

    // 0x18112cadc: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v21501;

    // 0x18112cae3: mov eax, r11d
    *(bytes<0>*)<sym> = t1484;

    // 0x18112cae6: and eax, r8d
    *(bytes<0>*)<sym> = t1485;

    // 0x18112cae9: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t1486;
    *(uint8_t*)0x7fff001fedba = t1487;
    *(uint8_t*)0x7fff001fedb9 = t1488;
    *(uint32_t*)0x7fff001fedb8 = v23109;

    // 0x18112caef: cmp r10d, ecx
    *(bytes<0>*)<sym> = t1489;

    // 0x18112caf6: lea r10d, [r9 + r11]
    *(bytes<0>*)<sym> = t1490;

    // 0x18112cafa: lea eax, [r10 + rbx]
    *(bytes<0>*)<sym> = t1491;

    // 0x18112cafe: and eax, r8d
    *(bytes<0>*)<sym> = t1492;

    // 0x18112cb01: cmp esi, ecx
    *(bytes<0>*)<sym> = t1493;

    // 0x18112cb03: adc ebx, r10d
    *(bytes<0>*)<sym> = t1494;

    // 0x18112cb0f: and ecx, r8d
    *(bytes<0>*)<sym> = t1495;

    // 0x18112cb20: cmp ecx, eax
    *(bytes<0>*)<sym> = t1496;

    // 0x18112cb27: cmp r14d, eax
    *(bytes<0>*)<sym> = t1497;

    // 0x18112cb2f: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t1498;

    // 0x18112cb39: and eax, r9d
    *(bytes<0>*)<sym> = t1499;

    // 0x18112cb3c: or eax, ecx
    *(bytes<0>*)<sym> = t1500;

    // 0x18112cb3e: add eax, edi
    *(bytes<0>*)<sym> = t1501;

    // 0x18112cb76: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22950;

    // 0x18112cb85: cmp rcx, 8
    *(bytes<0>*)<sym> = t1502;

    // 0x18112cb89: adc eax, 0
    *(bytes<0>*)<sym> = t1503;

    // 0x18112cbd1: movzx r13d, byte ptr [rsi + r14]
    *(bytes<0>*)<sym> = t1504;

    // 0x18112cc0c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x5f;
    *(uint8_t*)0x7fff001fee26 = 0xd;
    *(uint8_t*)0x7fff001fee25 = 0x74;
    *(uint8_t*)0x7fff001fee24 = 0x92;
    *(uint8_t*)0x7fff001fee23 = 0x8a;
    *(uint8_t*)0x7fff001fee22 = 0x73;
    *(uint8_t*)0x7fff001fee21 = 0x48;
    *(uint64_t*)0x7fff001fee20 = v23515;

    // 0x18112cc13: lea r15d, [rcx + r12]
    *(bytes<0>*)<sym> = t1505;

    // 0x18112cc1f: add r15d, edx
    *(bytes<0>*)<sym> = t1506;

    // 0x18112cc22: and ecx, r8d
    *(bytes<0>*)<sym> = t1507;

    // 0x18112cc25: and r15d, r8d
    *(bytes<0>*)<sym> = t1508;

    // 0x18112cc2e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23534;

    // 0x18112cc3b: cmp dword ptr [rbp - 0x14], ecx
    *(bytes<0>*)<sym> = t1509;

    // 0x18112cc41: add edx, eax
    *(bytes<0>*)<sym> = t1510;

    // 0x18112cc43: lea esi, [rdx + r11]
    *(bytes<0>*)<sym> = t1511;

    // 0x18112cc47: and esi, r8d
    *(bytes<0>*)<sym> = t1512;

    // 0x18112cc4a: cmp r15d, ecx
    *(bytes<0>*)<sym> = t1513;

    // 0x18112cc4d: adc r11d, edx
    *(bytes<0>*)<sym> = t1514;

    // 0x18112cc50: and r8d, r11d
    *(bytes<0>*)<sym> = t1515;

    // 0x18112cc61: cmp r8d, esi
    *(bytes<0>*)<sym> = t1516;

    // 0x18112cc69: cmp dword ptr [rbp - 0x78], esi
    *(bytes<0>*)<sym> = t1517;

    // 0x18112cc71: test edx, 0xffffff
    *(bytes<0>*)<sym> = t1518;

    // 0x18112cc7b: and esi, eax
    *(bytes<0>*)<sym> = t1519;

    // 0x18112cc7d: or esi, ebx
    *(bytes<0>*)<sym> = t1520;

    // 0x18112cc7f: add esi, ecx
    *(bytes<0>*)<sym> = t1521;

    // 0x18112ccb3: mov byte ptr [rbp - 0x14], cl
    *(uint8_t*)0x7fff001fee1c = 0x32;

    // 0x18112ccef: mov esi, r9d
    *(bytes<0>*)<sym> = t1522;

    // 0x18112ccff: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112cd08: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112cd12: mov r8d, r9d
    *(bytes<0>*)<sym> = t1523;

    // 0x18112cd1f: mov r12d, r9d
    *(bytes<0>*)<sym> = t1524;

    // 0x18112cd31: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t1525;
    *(uint8_t*)0x7fff001fedde = t1526;
    *(uint8_t*)0x7fff001feddd = t1527;
    *(uint8_t*)0x7fff001feddc = t1528;
    *(uint8_t*)0x7fff001feddb = t1529;
    *(uint8_t*)0x7fff001fedda = t1530;
    *(uint8_t*)0x7fff001fedd9 = t1531;
    *(uint64_t*)0x7fff001fedd8 = v23464;

    // 0x18112cd3e: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23785;

    // 0x18112cd4d: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112cd55: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112cd61: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112cd6d: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112cda3: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x8f;
    *(uint8_t*)0x7fff001fee2e = 0x11;
    *(uint8_t*)0x7fff001fee2d = 0xa6;
    *(uint8_t*)0x7fff001fee2c = 0x8c;
    *(uint8_t*)0x7fff001fee2b = 0x30;
    *(uint8_t*)0x7fff001fee2a = 0xae;
    *(uint8_t*)0x7fff001fee29 = 0xb;
    *(uint64_t*)0x7fff001fee28 = v24200;

    // 0x18112ce8e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v24490;
```
