# Devirtualized pseudocode — chain driver_140468b6c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140468b6c` |
| seed | `0xb2f038078f4815c3` |
| insns_emulated | `4000` |
| expected_insns | `1762` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cb93` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1602 |
| raw mem_writes | 6178 |
| stmts after lifting | 7780 |
| constant-only writes before fold | 6270 |
| constant-only writes after fold  | 6270 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 5428 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cb95
```

## CSE common sub-expressions

```
    t1 = (v2807 * v2792)
    t2 = zext<?>(v2815)
    t3 = zext<?>(v2818)
    t4 = zext<?>(v2826)
    t5 = zext<?>(v2829)
    t6 = (v2837 >> 0x16)
    t7 = zext<?>(v2870)
    t8 = zext<?>(v2873)
    t9 = zext<?>(v2889)
   t10 = zext<?>(v2892)
   t11 = zext<?>(v2903)
   t12 = (v2893 << 0x16)
   t13 = (v2830 | v2911)
   t14 = (v2925 >> 0x2c)
   t15 = zext<?>(v2953)
   t16 = (v2954 << 0x2c)
   t17 = (v2918 & v2969)
   t18 = (v2971 | v2962)
   t19 = (v3028 - v2978)
   t20 = (v3089 + v2057)
   t21 = (v3265 ^ v3263)
   t22 = (v3267 * v3263)
   t23 = (v3278 >> 0x3c)
   t24 = (v3287 >> 0x20)
   t25 = (v3289 >> (zext<64>(extract<7:0>(v3280)) & 0x3f))
   t26 = (v3296 ^ v3274)
   t27 = (v3324 * v3263)
   t28 = (v3337 ^ v3335)
   t29 = (v3339 * v3335)
   t30 = (v3350 >> 0x3c)
   t31 = (v3359 >> 0x20)
   t32 = (v3361 >> (zext<64>(extract<7:0>(v3352)) & 0x3f))
   t33 = (v3368 ^ v3346)
   t34 = (v3375 * v3335)
   t35 = (v3331 ^ v3382)
   t36 = (v3393 ^ v3386)
   t37 = (v3404 ^ v3402)
   t38 = (v3406 * v3402)
   t39 = (v3417 >> 0x3c)
   t40 = (v3426 >> 0x20)
   t41 = (v3428 >> (zext<64>(extract<7:0>(v3419)) & 0x3f))
   t42 = (v3435 ^ v3413)
   t43 = (v3442 * v3402)
   t44 = (v3449 ^ v3382)
   t45 = (v3462 ^ v3460)
   t46 = (v3464 * v3460)
   t47 = (v3475 >> 0x3c)
   t48 = (v3484 >> 0x20)
   t49 = (v3486 >> (zext<64>(extract<7:0>(v3477)) & 0x3f))
   t50 = (v3500 ^ v3453)
   t51 = (v3502 | v3395)
   t52 = (v3493 ^ v3471)
   t53 = (v3516 * v3460)
   t54 = (v3523 ^ v3382)
   t55 = (v3534 ^ v3527)
   t56 = (v3536 | v3509)
   t57 = concat(0x0, ((v3565 == 0) ? 0x1 : 0x0))
   t58 = (v3569 >> 0x32)
   t59 = (v3578 >> 0x19)
   t60 = zext<?>(v3587)
   t61 = zext<?>(v3592)
   t62 = concat(0x0, ((v3613 == 0) ? 0x1 : 0x0))
   t63 = zext<?>(v3617)
   t64 = zext<?>(v3628)
   t65 = concat(0x0, ((v3656 == 0) ? 0x1 : 0x0))
   t66 = concat(0x0, ((v3656 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v3662)
   t68 = zext<?>(v3670)
   t69 = zext<?>(v3691)
   t70 = zext<?>(v3702)
   t71 = concat(0x0, ((v3719 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v3727)
   t73 = zext<?>(v3730)
   t74 = concat(0x0, ((v3751 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v3755)
   t76 = zext<?>(v3763)
   t77 = zext<?>(v3772)
   t78 = zext<?>(v3781)
   t79 = zext<?>(v3789)
   t80 = (v3797 >> 0x3f)
   t81 = zext<?>(v3806)
   t82 = concat(extract<63:8>(v3807), (extract<7:0>(v3799) & extract<7:0>(v3789)))
   t83 = concat(extract<63:8>(v3807), ((extract<7:0>(v3799) & extract<7:0>(v3789)) ^ extract<7:0>(v3789)))
   t84 = concat(extract<63:8>(v3807), (((extract<7:0>(v3799) & extract<7:0>(v3789)) ^ extract<7:0>(v3789)) ^ 0x1))
   t85 = concat(extract<63:8>(v3807), ((((extract<7:0>(v3799) & extract<7:0>(v3789)) ^ extract<7:0>(v3789)) ^ 0x1) & ((v3565 == 0) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v3799), (extract<7:0>(v3799) & ((((extract<7:0>(v3799) & extract<7:0>(v3789)) ^ extract<7:0>(v3789)) ^ 0x1) & ((v3565 == 0) ? 0x1 : 0x0))))
   t87 = concat(extract<63:8>(v3799), ((extract<7:0>(v3799) & ((((extract<7:0>(v3799) & extract<7:0>(v3789)) ^ extract<7:0>(v3789)) ^ 0x1) & ((v3565 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v3799) & extract<7:0>(v3789)) ^ extract<7:0>(v3789)) ^ 0x1) & ((v3565 == 0) ? 0x1 : 0x0))))
   t88 = zext<?>(v3870)
   t89 = (v3316 * v3871)
   t90 = (v3833 + v3873)
   t91 = (v4092 * v3877)
   t92 = (v4100 + v4104)
   t93 = (v4177 * v3877)
   t94 = (v4195 + v4203)
   t95 = (v4257 * v4207)
   t96 = (v4285 + v4293)
   t97 = (v4324 * v4207)
   t98 = (v4342 + v4350)
   t99 = (v4419 * v4207)
  t100 = (v4521 + v4529)
  t101 = concat(extract<63:8>(v6499), 0x0)
  t102 = (v6916 * v6918)
  t103 = (v6935 * v6918)
  t104 = zext<?>(v7226)
  t105 = zext<?>(v7248)
  t106 = zext<?>(v7282)
  t107 = zext<?>(v7418)
  t108 = concat(0x0, (((~(v7590) & ~(v7594)) == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, (((~(v7761) & ~(v7765)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v7769)
  t111 = zext<?>(v7856)
  t112 = zext<?>(v7880)
  t113 = (v7857 << 0x16)
  t114 = zext<?>(v7928)
  t115 = zext<?>(v7939)
  t116 = concat(0x0, (((~(v7956) & ~(v7960)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v7966)
  t118 = concat(0x0, ((v7981 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7985)
  t120 = zext<?>(v7993)
  t121 = zext<?>(v8003)
  t122 = zext<?>(v8012)
  t123 = zext<?>(v8021)
  t124 = concat(0x0, ((v8042 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v8046)
  t126 = concat(0x0, (((~(v8164) & ~(v8168)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v8172)
  t128 = zext<?>(v8180)
  t129 = (v8718 + v8720)
  t130 = (v8722 & v8730)
  t131 = (v8732 - v8739)
  t132 = (v8749 + v8741)
  t133 = (v8761 << 0x2c)
  t134 = (v8751 + v8780)
  t135 = zext<?>(v8840)
  t136 = zext<?>(v8843)
  t137 = concat(0x0, ((v8864 == 0) ? 0x1 : 0x0))
  t138 = zext<?>(v8870)
  t139 = zext<?>(v8881)
  t140 = concat(0x0, ((v8909 == 0) ? 0x1 : 0x0))
  t141 = concat(0x0, ((v8909 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v8915)
  t143 = zext<?>(v8923)
  t144 = zext<?>(v8933)
  t145 = zext<?>(v8973)
  t146 = zext<?>(v8993)
  t147 = concat(0x0, (((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v9020)
  t149 = zext<?>(v9031)
  t150 = concat(0x0, (((~(v9048) & ~(v9052)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v9056)
  t152 = zext<?>(v9059)
  t153 = concat(0x0, ((v9080 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v9084)
  t155 = zext<?>(v9092)
  t156 = zext<?>(v9102)
  t157 = zext<?>(v9128)
  t158 = concat(0x0, (((~(v9145) & ~(v9149)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v9155)
  t160 = concat(0x0, ((v9170 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v9174)
  t162 = zext<?>(v9221)
  t163 = zext<?>(v9224)
  t164 = zext<?>(v9235)
  t165 = concat(0x0, (((~(v9268) & ~(v9272)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v9278)
  t167 = zext<?>(v9510)
  t168 = concat(0x0, (((~(v9527) & ~(v9531)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v9535)
  t170 = concat(0x0, ((v9556 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v9568)
  t172 = zext<?>(v9577)
  t173 = zext<?>(v9610)
  t174 = zext<?>(v9618)
  t175 = zext<?>(v9643)
  t176 = concat(0x0, (((~(v9660) & ~(v9664)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v9668)
  t178 = zext<?>(v9676)
  t179 = zext<?>(v9693)
  t180 = zext<?>(v9726)
  t181 = zext<?>(v9735)
  t182 = zext<?>(v9744)
  t183 = zext<?>(v9755)
  t184 = zext<?>(v9763)
  t185 = zext<?>(v9784)
  t186 = zext<?>(v9792)
  t187 = concat(extract<63:8>(v9793), extract<7:0>(v9792))
  t188 = concat(0x0, extract<7:0>(v9763))
  t189 = concat(0x0, (extract<7:0>(v9763) & extract<7:0>(v9792)))
  t190 = concat(0x0, ((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763)))
  t191 = (v9635 << 0x16)
  t192 = (v9511 | v9830)
  t193 = (v9837 & v9844)
  t194 = (v9745 << 0x2c)
  t195 = (v9846 | v9853)
  t196 = (v9869 ^ v9867)
  t197 = (v9871 * v9867)
  t198 = (v9882 >> 0x3c)
  t199 = (v9891 >> 0x20)
  t200 = (v9893 >> (zext<64>(extract<7:0>(v9884)) & 0x3f))
  t201 = (v9909 ^ v9907)
  t202 = (v9911 * v9907)
  t203 = (v9922 >> 0x3c)
  t204 = (v9931 >> 0x20)
  t205 = (v9933 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t206 = (v9900 ^ v9878)
  t207 = (v9947 * v9867)
  t208 = (v9940 ^ v9918)
  t209 = (v9958 * v9907)
  t210 = (v9954 ^ v9965)
  t211 = (v9976 ^ v9969)
  t212 = (v9987 ^ v9985)
  t213 = (v9989 * v9985)
  t214 = (v10000 >> 0x3c)
  t215 = (v10009 >> 0x20)
  t216 = (v10011 >> (zext<64>(extract<7:0>(v10002)) & 0x3f))
  t217 = (v10018 ^ v9996)
  t218 = (v10025 * v9985)
  t219 = (v10032 ^ v9965)
  t220 = (v10043 ^ v10036)
  t221 = (v10045 | v9978)
  t222 = (v9860 ^ v10059)
  t223 = (v10061 * v10059)
  t224 = (v10072 >> 0x3c)
  t225 = (v10081 >> 0x20)
  t226 = (v10083 >> (zext<64>(extract<7:0>(v10074)) & 0x3f))
  t227 = (v10090 ^ v10068)
  t228 = (v10097 * v10059)
  t229 = (v10104 ^ v9965)
  t230 = (v10115 ^ v10108)
  t231 = (v10117 | v10052)
  t232 = concat(0x0, ~(((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763))))
  t233 = concat(extract<63:8>(v10052), ((v10129 == 0) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v10052), (((v10129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763)))))
  t235 = concat(0x0, (((v10129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763)))))
  t236 = concat(0x0, ((((v10129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763)))) & extract<7:0>(v9792)))
  t237 = concat(0x0, (((((v10129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763)))) & extract<7:0>(v9792)) ^ (((v10129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763))))))
  t238 = zext<?>(v10164)
  t239 = (v10178 * v10165)
  t240 = (v10186 + v10184)
  t241 = (v10188 + v10180)
  t242 = (v10180 + v6984)
  t243 = (v10212 * v10204)
  t244 = (v10240 + v10214)
  t245 = (v10242 + v10232)
  t246 = (v10286 + v10232)
  t247 = (v10298 + v10288)
  t248 = (v10279 + v10288)
  t249 = (v10320 + v10316)
  t250 = (v10290 - v10316)
  t251 = (v10300 - v10316)
  t252 = (v10308 - v10316)
  t253 = (v10358 + v10354)
  t254 = (v10338 - v10354)
  t255 = (v10346 - v10354)
  t256 = (v10481 - v10483)
  t257 = concat(extract<63:8>(v10418), 0x46)
  t258 = concat(extract<63:8>(v10418), 0x47)
  t259 = (v10522 + v10483)
  t260 = concat(extract<63:8>(v10545), ~(v3869))
  t261 = concat(extract<63:8>(v10545), (~(v3869) | 0x1))
  t262 = concat(0x0, (0x47 & (~(v3869) | 0x1)))
  t263 = zext<?>(v10576)
  t264 = zext<?>(v10579)
  t265 = (v10587 * v10567)
  t266 = zext<?>(v10623)
  t267 = zext<?>(v10631)
  t268 = zext<?>(v10636)
  t269 = zext<?>(v10656)
  t270 = zext<?>(v10664)
  t271 = (v10688 >> 0x19)
  t272 = zext<?>(v10697)
  t273 = zext<?>(v10700)
  t274 = concat(0x0, (((~(v10717) & ~(v10721)) == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, (((~(v10734) & ~(v10738)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v10742)
  t277 = zext<?>(v10753)
  t278 = zext<?>(v10761)
  t279 = zext<?>(v10770)
  t280 = zext<?>(v10779)
  t281 = (v10771 << 0x19)
  t282 = (v10665 | v10787)
  t283 = (v10621 >> 0x32)
  t284 = zext<?>(v10817)
  t285 = concat(0x0, (((~(v10834) & ~(v10838)) == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v10842)
  t287 = concat(0x0, ((v10863 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v10867)
  t289 = zext<?>(v10875)
  t290 = concat(0x0, (((~(v10892) & ~(v10896)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v10900)
  t292 = zext<?>(v10909)
  t293 = concat(0x0, ((v10930 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v10934)
  t295 = zext<?>(v10942)
  t296 = zext<?>(v10950)
  t297 = zext<?>(v10959)
  t298 = zext<?>(v10968)
  t299 = zext<?>(v10977)
  t300 = (v10986 & v10794)
  t301 = (v10978 << 0x32)
  t302 = (v10988 | v10995)
  t303 = (v11009 - v11002)
  t304 = (v11019 + v11002)
  t305 = (v11170 - v11172)
  t306 = (v11182 + v11172)
  t307 = (v11211 + v11205)
  t308 = zext<?>(v11260)
  t309 = zext<?>(v11271)
  t310 = zext<?>(v11276)
  t311 = zext<?>(v11285)
  t312 = zext<?>(v11305)
  t313 = zext<?>(v11317)
  t314 = zext<?>(v11325)
  t315 = zext<?>(v11334)
  t316 = zext<?>(v11350)
  t317 = zext<?>(v11353)
  t318 = zext<?>(v11366)
  t319 = zext<?>(v11384)
  t320 = zext<?>(v11401)
  t321 = concat(0x0, (((~(v11415) & ~(v11419)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v11440)
  t323 = zext<?>(v11451)
  t324 = zext<?>(v11467)
  t325 = zext<?>(v11476)
  t326 = zext<?>(v11484)
  t327 = zext<?>(v11492)
  t328 = zext<?>(v11524)
  t329 = concat(extract<63:8>(v11525), extract<7:0>(v11524))
  t330 = concat(extract<63:16>(v11540), (zext<?>(v10163) * zext<16>(extract<7:0>(v11524))))
  t331 = concat(extract<63:8>(v11542), extract<7:0>((zext<?>(v10163) * zext<16>(extract<7:0>(v11524)))))
  t332 = concat(extract<63:8>(v11525), (((~(v11556) & ~(v11560)) == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v11668)
  t334 = concat(0xf8dd448d773a8e, ((v11682 == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, ((((~(v11415) & ~(v11419)) == 1) ? 0x1 : 0x0) & ((v11682 == 1) ? 0x1 : 0x0)))
  t336 = concat(0x0, (((((~(v11415) & ~(v11419)) == 1) ? 0x1 : 0x0) & ((v11682 == 1) ? 0x1 : 0x0)) | (((~(v11556) & ~(v11560)) == 1) ? 0x1 : 0x0)))
  t337 = concat(0x0, ((((((~(v11415) & ~(v11419)) == 1) ? 0x1 : 0x0) & ((v11682 == 1) ? 0x1 : 0x0)) | (((~(v11556) & ~(v11560)) == 1) ? 0x1 : 0x0)) + extract<7:0>((zext<?>(v10163) * zext<16>(extract<7:0>(v11524))))))
  t338 = zext<?>(v11709)
  t339 = zext<?>(v11712)
  t340 = zext<?>(v11720)
  t341 = zext<?>(v11728)
  t342 = (v11772 * v11729)
  t343 = (v11778 - v11780)
  t344 = (v11774 - v11796)
  t345 = (v11895 - v11796)
  t346 = (v11796 + v11812)
  t347 = (v11897 - v11812)
  t348 = -(v11913)
  t349 = (v11905 + v11937)
  t350 = (v11921 - v11937)
  t351 = (v11929 - v11937)
  t352 = extract<63:56>(v2048)
  t353 = extract<55:48>(v2048)
  t354 = extract<47:40>(v2048)
  t355 = extract<39:32>(v2048)
  t356 = extract<31:24>(v2048)
  t357 = extract<23:16>(v2048)
  t358 = extract<15:8>(v2048)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2058)
  t374 = extract<55:48>(v2058)
  t375 = extract<47:40>(v2058)
  t376 = extract<39:32>(v2058)
  t377 = extract<31:24>(v2058)
  t378 = extract<23:16>(v2058)
  t379 = extract<15:8>(v2058)
  t380 = extract<63:56>(v2056)
  t381 = extract<55:48>(v2056)
  t382 = extract<47:40>(v2056)
  t383 = extract<39:32>(v2056)
  t384 = extract<31:24>(v2056)
  t385 = extract<23:16>(v2056)
  t386 = extract<15:8>(v2056)
  t387 = extract<63:56>(v2051)
  t388 = extract<55:48>(v2051)
  t389 = extract<47:40>(v2051)
  t390 = extract<39:32>(v2051)
  t391 = extract<31:24>(v2051)
  t392 = extract<23:16>(v2051)
  t393 = extract<15:8>(v2051)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2055)
  t402 = extract<55:48>(v2055)
  t403 = extract<47:40>(v2055)
  t404 = extract<39:32>(v2055)
  t405 = extract<31:24>(v2055)
  t406 = extract<23:16>(v2055)
  t407 = extract<15:8>(v2055)
  t408 = extract<63:56>(v2057)
  t409 = extract<55:48>(v2057)
  t410 = extract<47:40>(v2057)
  t411 = extract<39:32>(v2057)
  t412 = extract<31:24>(v2057)
  t413 = extract<23:16>(v2057)
  t414 = extract<15:8>(v2057)
  t415 = extract<63:56>(v2403)
  t416 = extract<55:48>(v2403)
  t417 = extract<47:40>(v2403)
  t418 = extract<39:32>(v2403)
  t419 = extract<31:24>(v2403)
  t420 = extract<23:16>(v2403)
  t421 = extract<15:8>(v2403)
  t422 = extract<63:56>(v2059)
  t423 = extract<55:48>(v2059)
  t424 = extract<47:40>(v2059)
  t425 = extract<39:32>(v2059)
  t426 = extract<31:24>(v2059)
  t427 = extract<23:16>(v2059)
  t428 = extract<15:8>(v2059)
  t429 = extract<63:56>(v2049)
  t430 = extract<55:48>(v2049)
  t431 = extract<47:40>(v2049)
  t432 = extract<39:32>(v2049)
  t433 = extract<31:24>(v2049)
  t434 = extract<23:16>(v2049)
  t435 = extract<15:8>(v2049)
  t436 = extract<63:56>(v2792)
  t437 = extract<55:48>(v2792)
  t438 = extract<47:40>(v2792)
  t439 = extract<39:32>(v2792)
  t440 = extract<31:24>(v2792)
  t441 = extract<23:16>(v2792)
  t442 = extract<15:8>(v2792)
  t443 = extract<31:0>(v2809)
  t444 = (v2815 & 0x3fffff)
  t445 = extract<31:0>((0x2 + v2809))
  t446 = (v2826 & 0x3fffff)
  t447 = extract<63:56>(v2809)
  t448 = extract<55:48>(v2809)
  t449 = extract<47:40>(v2809)
  t450 = extract<39:32>(v2809)
  t451 = extract<31:24>(v2809)
  t452 = extract<23:16>(v2809)
  t453 = extract<15:8>(v2809)
  t454 = extract<63:56>(v2852)
  t455 = extract<55:48>(v2852)
  t456 = extract<47:40>(v2852)
  t457 = extract<39:32>(v2852)
  t458 = extract<31:24>(v2852)
  t459 = extract<23:16>(v2852)
  t460 = extract<15:8>(v2852)
  t461 = extract<31:0>(v2852)
  t462 = (v2870 & 0x3fffff)
  t463 = (v2829 - v2818)
  t464 = (v2889 + zext<?>(v2883))
  t465 = (v2892 & 0x3fffff)
  t466 = extract<63:56>(v2927)
  t467 = extract<55:48>(v2927)
  t468 = extract<47:40>(v2927)
  t469 = extract<39:32>(v2927)
  t470 = extract<31:24>(v2927)
  t471 = extract<23:16>(v2927)
  t472 = extract<15:8>(v2927)
  t473 = (v2903 - v2873)
  t474 = (extract<31:0>(v2927) + zext<?>(v2947))
  t475 = extract<63:56>(v2978)
  t476 = extract<55:48>(v2978)
  t477 = extract<47:40>(v2978)
  t478 = extract<39:32>(v2978)
  t479 = extract<31:24>(v2978)
  t480 = extract<23:16>(v2978)
  t481 = extract<15:8>(v2978)
  t482 = extract<63:56>(v3040)
  t483 = extract<55:48>(v3040)
  t484 = extract<47:40>(v3040)
  t485 = extract<39:32>(v3040)
  t486 = extract<31:24>(v3040)
  t487 = extract<23:16>(v3040)
  t488 = extract<15:8>(v3040)
  t489 = extract<63:56>(v3108)
  t490 = extract<55:48>(v3108)
  t491 = extract<47:40>(v3108)
  t492 = extract<39:32>(v3108)
  t493 = extract<31:24>(v3108)
  t494 = extract<23:16>(v3108)
  t495 = extract<15:8>(v3108)
  t496 = extract<31:0>(v3261)
  t497 = -(v3587)
  t498 = (v3592 & 0x1ffffff)
  t499 = (extract<31:0>(v3580) + extract<31:0>(v3615))
  t500 = -(v3617)
  t501 = (v3628 & 0x1ffffff)
  t502 = (extract<31:0>(v3660) & extract<31:0>(v3615))
  t503 = (v3662 | extract<31:0>(v3658))
  t504 = extract<63:56>(v3590)
  t505 = extract<55:48>(v3590)
  t506 = extract<47:40>(v3590)
  t507 = extract<39:32>(v3590)
  t508 = extract<31:24>(v3590)
  t509 = extract<23:16>(v3590)
  t510 = extract<15:8>(v3590)
  t511 = (0x3 - extract<31:0>(v3590))
  t512 = (v3691 & 0x1ffffff)
  t513 = (v3702 - 0x3)
  t514 = extract<31:0>(v3725)
  t515 = (v3727 - v3617)
  t516 = (v3730 & 0x1ffffff)
  t517 = (extract<31:0>(v3753) & extract<31:0>(v3725))
  t518 = (v3670 + extract<31:0>(v3571))
  t519 = (v3755 - v3763)
  t520 = (v3772 >> 0xd)
  t521 = (v3781 & 0x1)
  t522 = extract<31:0>(v3799)
  t523 = ((extract<7:0>(v3799) & ((((extract<7:0>(v3799) & extract<7:0>(v3789)) ^ extract<7:0>(v3789)) ^ 0x1) & ((v3565 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v3799) & extract<7:0>(v3789)) ^ extract<7:0>(v3789)) ^ 0x1) & ((v3565 == 0) ? 0x1 : 0x0)))
  t524 = zext<?>(v3869)
  t525 = extract<63:56>(v3923)
  t526 = extract<55:48>(v3923)
  t527 = extract<47:40>(v3923)
  t528 = extract<39:32>(v3923)
  t529 = extract<31:24>(v3923)
  t530 = extract<23:16>(v3923)
  t531 = extract<15:8>(v3923)
  t532 = extract<63:56>(v3938)
  t533 = extract<55:48>(v3938)
  t534 = extract<47:40>(v3938)
  t535 = extract<39:32>(v3938)
  t536 = extract<31:24>(v3938)
  t537 = extract<23:16>(v3938)
  t538 = extract<15:8>(v3938)
  t539 = extract<63:56>(v3953)
  t540 = extract<55:48>(v3953)
  t541 = extract<47:40>(v3953)
  t542 = extract<39:32>(v3953)
  t543 = extract<31:24>(v3953)
  t544 = extract<23:16>(v3953)
  t545 = extract<15:8>(v3953)
  t546 = extract<63:56>(v3966)
  t547 = extract<55:48>(v3966)
  t548 = extract<47:40>(v3966)
  t549 = extract<39:32>(v3966)
  t550 = extract<31:24>(v3966)
  t551 = extract<23:16>(v3966)
  t552 = extract<15:8>(v3966)
  t553 = extract<63:56>(v3979)
  t554 = extract<55:48>(v3979)
  t555 = extract<47:40>(v3979)
  t556 = extract<39:32>(v3979)
  t557 = extract<31:24>(v3979)
  t558 = extract<23:16>(v3979)
  t559 = extract<15:8>(v3979)
  t560 = extract<63:56>(v3992)
  t561 = extract<55:48>(v3992)
  t562 = extract<47:40>(v3992)
  t563 = extract<39:32>(v3992)
  t564 = extract<31:24>(v3992)
  t565 = extract<23:16>(v3992)
  t566 = extract<15:8>(v3992)
  t567 = extract<63:56>(v4005)
  t568 = extract<55:48>(v4005)
  t569 = extract<47:40>(v4005)
  t570 = extract<39:32>(v4005)
  t571 = extract<31:24>(v4005)
  t572 = extract<23:16>(v4005)
  t573 = extract<15:8>(v4005)
  t574 = extract<63:56>(v4207)
  t575 = extract<55:48>(v4207)
  t576 = extract<47:40>(v4207)
  t577 = extract<39:32>(v4207)
  t578 = extract<31:24>(v3870)
  t579 = extract<23:16>(v3870)
  t580 = extract<15:8>(v3870)
  t581 = extract<63:56>(v6920)
  t582 = extract<55:48>(v6920)
  t583 = extract<47:40>(v6920)
  t584 = extract<39:32>(v6920)
  t585 = extract<31:24>(v6920)
  t586 = extract<23:16>(v6920)
  t587 = extract<15:8>(v6920)
  t588 = extract<63:56>(v6937)
  t589 = extract<55:48>(v6937)
  t590 = extract<47:40>(v6937)
  t591 = extract<39:32>(v6937)
  t592 = extract<31:24>(v6937)
  t593 = extract<23:16>(v6937)
  t594 = extract<15:8>(v6937)
  t595 = (extract<31:0>(v7224) + 0x2)
  t596 = (v7226 & 0x3fffff)
  t597 = extract<63:56>(v7263)
  t598 = extract<55:48>(v7263)
  t599 = extract<47:40>(v7263)
  t600 = extract<39:32>(v7263)
  t601 = extract<31:24>(v7226)
  t602 = extract<23:16>(v7226)
  t603 = extract<15:8>(v7226)
  t604 = extract<63:56>(v7283)
  t605 = extract<55:48>(v7283)
  t606 = extract<47:40>(v7283)
  t607 = extract<39:32>(v7283)
  t608 = extract<31:24>(v7282)
  t609 = extract<23:16>(v7282)
  t610 = extract<15:8>(v7282)
  t611 = extract<31:0>(v7416)
  t612 = (0x2 - v7248)
  t613 = -(v7282)
  t614 = (v7418 + extract<31:0>(v7596))
  t615 = (v7769 + extract<31:0>(v7767))
  t616 = extract<63:56>(v7857)
  t617 = extract<55:48>(v7857)
  t618 = extract<47:40>(v7857)
  t619 = extract<39:32>(v7857)
  t620 = extract<31:24>(v7856)
  t621 = extract<23:16>(v7856)
  t622 = extract<15:8>(v7856)
  t623 = (v7856 & 0x3fffff)
  t624 = extract<63:56>(v7888)
  t625 = extract<55:48>(v7888)
  t626 = extract<47:40>(v7888)
  t627 = extract<39:32>(v7888)
  t628 = extract<31:24>(v7888)
  t629 = extract<23:16>(v7888)
  t630 = extract<15:8>(v7888)
  t631 = (v7928 & 0x3fffff)
  t632 = -(v7939)
  t633 = extract<31:0>((v7596 + v7964))
  t634 = (v7966 & 0x3fffff)
  t635 = (extract<31:0>(v7983) & extract<31:0>(v7596))
  t636 = (v7985 | extract<31:0>(v7962))
  t637 = extract<31:0>(v8001)
  t638 = (v7993 + v8003)
  t639 = (v7928 + extract<31:0>(v7767))
  t640 = (v8021 & 0x3fffff)
  t641 = (extract<31:0>(v8044) & extract<31:0>(v7767))
  t642 = -(v7880)
  t643 = (extract<31:0>(v8170) | v8046)
  t644 = (v8172 + v8012)
  t645 = extract<63:56>(v8181)
  t646 = extract<55:48>(v8181)
  t647 = extract<47:40>(v8181)
  t648 = extract<39:32>(v8181)
  t649 = extract<31:24>(v8180)
  t650 = extract<23:16>(v8180)
  t651 = extract<15:8>(v8180)
  t652 = extract<63:56>(v8761)
  t653 = extract<55:48>(v8761)
  t654 = extract<47:40>(v8761)
  t655 = extract<39:32>(v8761)
  t656 = extract<63:56>(v8787)
  t657 = extract<55:48>(v8787)
  t658 = extract<47:40>(v8787)
  t659 = extract<39:32>(v8787)
  t660 = extract<31:24>(v8787)
  t661 = extract<23:16>(v8787)
  t662 = extract<15:8>(v8787)
  t663 = extract<31:0>(v8838)
  t664 = -(v8840)
  t665 = (v8843 & 0x3fffff)
  t666 = (extract<31:0>(v8868) + extract<31:0>(v8866))
  t667 = -(v8870)
  t668 = (v8881 & 0x3fffff)
  t669 = (extract<31:0>(v8913) & extract<31:0>(v8866))
  t670 = (v8915 | extract<31:0>(v8911))
  t671 = (0xfffc - extract<31:0>(v8838))
  t672 = (v8933 & 0x3fffff)
  t673 = (0xfffc - v8993)
  t674 = (v8973 + extract<31:0>(v9018))
  t675 = (v9020 & 0x3fffff)
  t676 = -(v9031)
  t677 = extract<31:0>(v9018)
  t678 = (v9056 - v8870)
  t679 = (v9059 & 0x3fffff)
  t680 = (extract<31:0>(v9082) & extract<31:0>(v9018))
  t681 = (v9084 | extract<31:0>(v9054))
  t682 = (v8933 - 0x2)
  t683 = (v9102 & 0x3fffff)
  t684 = (0x3ffffe - v9128)
  t685 = extract<31:0>((v9153 + v9021))
  t686 = (v9155 & 0x3fffff)
  t687 = (extract<31:0>(v9172) & extract<31:0>(v9153))
  t688 = extract<31:0>((v9182 + v9197))
  t689 = (v9221 - 0x1)
  t690 = (v9224 & 0x3fffff)
  t691 = (0x3fffff - v9235)
  t692 = (extract<31:0>(v9276) | v9174)
  t693 = extract<31:24>(v9278)
  t694 = extract<23:16>(v9278)
  t695 = extract<15:8>(v9278)
  t696 = -(v9510)
  t697 = (v9224 + extract<31:0>(v9533))
  t698 = (v9535 & 0x3fffff)
  t699 = (v9020 + concat(v9189, v9190, v9191, v9192))
  t700 = (v9568 - 0x1)
  t701 = (extract<31:0>(v9558) & extract<31:0>(v9533))
  t702 = (v9577 + extract<31:0>(v9533))
  t703 = (0x3fffff & v9618)
  t704 = -(v9643)
  t705 = (extract<31:0>(v9666) | v9610)
  t706 = (v8923 + extract<31:0>(v2927))
  t707 = (v9676 + 0x1)
  t708 = (v9092 + v9278)
  t709 = (v9726 + v9668)
  t710 = (v9735 - v9693)
  t711 = (v9744 >> 0x13)
  t712 = (v9755 & 0x1)
  t713 = (v8180 >> 0x13)
  t714 = (v9784 & 0x1)
  t715 = (((((v10129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763)))) & extract<7:0>(v9792)) ^ (((v10129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9763) & extract<7:0>(v9792)) ^ extract<7:0>(v9763)))))
  t716 = zext<?>(v10163)
  t717 = extract<63:56>(v10165)
  t718 = extract<55:48>(v10165)
  t719 = extract<47:40>(v10165)
  t720 = extract<39:32>(v10165)
  t721 = extract<31:24>(v10164)
  t722 = extract<23:16>(v10164)
  t723 = extract<15:8>(v10164)
  t724 = extract<63:56>(v10462)
  t725 = extract<55:48>(v10462)
  t726 = extract<47:40>(v10462)
  t727 = extract<39:32>(v10462)
  t728 = extract<31:24>(v10462)
  t729 = extract<23:16>(v10462)
  t730 = extract<15:8>(v10462)
  t731 = extract<63:56>(v10526)
  t732 = extract<55:48>(v10526)
  t733 = extract<47:40>(v10526)
  t734 = extract<39:32>(v10526)
  t735 = extract<31:24>(v10526)
  t736 = extract<23:16>(v10526)
  t737 = extract<15:8>(v10526)
  t738 = (0x47 & (~(v3869) | 0x1))
  t739 = zext<?>(v10575)
  t740 = (v10576 & 0x1)
  t741 = extract<63:56>(v10598)
  t742 = extract<55:48>(v10598)
  t743 = extract<47:40>(v10598)
  t744 = extract<39:32>(v10598)
  t745 = extract<31:24>(v10598)
  t746 = extract<23:16>(v10598)
  t747 = extract<15:8>(v10598)
  t748 = (0x9b73e522 | extract<31:0>(v10621))
  t749 = extract<31:0>((v10275 + v10621))
  t750 = (v10631 - v10623)
  t751 = (v10631 & 0x1ffffff)
  t752 = (v10636 & 0x1ffffff)
  t753 = extract<31:0>((v10672 + v10690))
  t754 = (0x8b38eb4d | extract<31:0>(v10690))
  t755 = (0x173e522 - v10656)
  t756 = (v10664 - v10656)
  t757 = (v10697 + extract<31:0>(v10723))
  t758 = (v10742 & 0x1ffffff)
  t759 = (v10742 - v10700)
  t760 = (v10761 - extract<31:0>(v10740))
  t761 = (0x1ffffff & v10770)
  t762 = (0x3045 | extract<31:0>(v10801))
  t763 = (0x138eb4d - v10753)
  t764 = (extract<31:0>(v10690) + extract<31:0>(v10723))
  t765 = (v10842 & 0x1ffffff)
  t766 = (extract<31:0>(v10865) & extract<31:0>(v10723))
  t767 = (v10867 | extract<31:0>(v10840))
  t768 = (v10779 - v10753)
  t769 = (v10700 + extract<31:0>(v10740))
  t770 = -(v10900)
  t771 = (v10909 & 0x1ffffff)
  t772 = (extract<31:0>(v10932) & extract<31:0>(v10740))
  t773 = (v10934 | extract<31:0>(v10898))
  t774 = (v10942 + v10817)
  t775 = (0x3045 + extract<31:0>(v10801))
  t776 = (v10959 + v10875)
  t777 = (v10968 - v10950)
  t778 = extract<63:56>(v11023)
  t779 = extract<55:48>(v11023)
  t780 = extract<47:40>(v11023)
  t781 = extract<39:32>(v11023)
  t782 = extract<31:24>(v11023)
  t783 = extract<23:16>(v11023)
  t784 = extract<15:8>(v11023)
  t785 = extract<63:56>(v11186)
  t786 = extract<55:48>(v11186)
  t787 = extract<47:40>(v11186)
  t788 = extract<39:32>(v11186)
  t789 = extract<31:24>(v11186)
  t790 = extract<23:16>(v11186)
  t791 = extract<15:8>(v11186)
  t792 = extract<63:56>(v11219)
  t793 = extract<55:48>(v11219)
  t794 = extract<47:40>(v11219)
  t795 = extract<39:32>(v11219)
  t796 = extract<31:24>(v11219)
  t797 = extract<23:16>(v11219)
  t798 = extract<15:8>(v11219)
  t799 = (v7226 - 0xfffc)
  t800 = (v11260 * v10164)
  t801 = (0x129d9bc4 + v11271)
  t802 = (v11276 + 0xed636438)
  t803 = (v7282 >> 0xe)
  t804 = (v7856 << 0x8)
  t805 = (v11305 - 0x3)
  t806 = (v11325 + v11317)
  t807 = extract<31:0>((v11343 + v11286))
  t808 = (v11350 + 0x5e046a3f)
  t809 = (v11285 & 0x3fff)
  t810 = (v11353 & 0x3fff)
  t811 = (v11334 * v10164)
  t812 = (extract<15:0>(v11366) - extract<15:0>(v11384))
  t813 = (v11401 + 0x3)
  t814 = (v11440 & 0x3fff)
  t815 = (v11440 + extract<31:0>(v11421))
  t816 = (0x3fff & v11467)
  t817 = (v11467 << 0xe)
  t818 = (v11484 | v11384)
  t819 = (v7856 >> 0x6)
  t820 = (extract<15:0>(v11451) - extract<15:0>(v11476))
  t821 = extract<63:56>(v11577)
  t822 = extract<55:48>(v11577)
  t823 = extract<47:40>(v11577)
  t824 = extract<39:32>(v11577)
  t825 = extract<31:24>(v11577)
  t826 = extract<23:16>(v11577)
  t827 = extract<15:8>(v11577)
  t828 = extract<63:56>(v11590)
  t829 = extract<55:48>(v11590)
  t830 = extract<47:40>(v11590)
  t831 = extract<39:32>(v11590)
  t832 = extract<31:24>(v11590)
  t833 = extract<23:16>(v11590)
  t834 = extract<15:8>(v11590)
  t835 = extract<63:56>(v11603)
  t836 = extract<55:48>(v11603)
  t837 = extract<47:40>(v11603)
  t838 = extract<39:32>(v11603)
  t839 = extract<31:24>(v11603)
  t840 = extract<23:16>(v11603)
  t841 = extract<15:8>(v11603)
  t842 = extract<63:56>(v11616)
  t843 = extract<55:48>(v11616)
  t844 = extract<47:40>(v11616)
  t845 = extract<39:32>(v11616)
  t846 = extract<31:24>(v11616)
  t847 = extract<23:16>(v11616)
  t848 = extract<15:8>(v11616)
  t849 = extract<63:56>(v11640)
  t850 = extract<55:48>(v11640)
  t851 = extract<47:40>(v11640)
  t852 = extract<39:32>(v11640)
  t853 = extract<31:24>(v11640)
  t854 = extract<23:16>(v11640)
  t855 = extract<15:8>(v11640)
  t856 = extract<63:56>(v11655)
  t857 = extract<55:48>(v11655)
  t858 = extract<47:40>(v11655)
  t859 = extract<39:32>(v11655)
  t860 = extract<31:24>(v11655)
  t861 = extract<23:16>(v11655)
  t862 = extract<15:8>(v11655)
  t863 = extract<31:0>(v11421)
  t864 = (v11668 & 0x3fff)
  t865 = ((((((~(v11415) & ~(v11419)) == 1) ? 0x1 : 0x0) & ((v11682 == 1) ? 0x1 : 0x0)) | (((~(v11556) & ~(v11560)) == 1) ? 0x1 : 0x0)) + extract<7:0>((zext<?>(v10163) * zext<16>(extract<7:0>(v11524)))))
  t866 = zext<?>(v11708)
  t867 = (v11709 << 0x1c)
  t868 = (v11492 & 0xfffffff)
  t869 = (v11720 | v11712)
  t870 = extract<63:56>(v11991)
  t871 = extract<55:48>(v11991)
  t872 = extract<47:40>(v11991)
  t873 = extract<39:32>(v11991)
  t874 = extract<31:24>(v11991)
  t875 = extract<23:16>(v11991)
  t876 = extract<15:8>(v11991)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f7ab34: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14133be23: mov rbp, rsp
    rbp = v2770;

    // 0x14133be2d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14133be39: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14133be4b: imul rcx, rax
    rcx = t1;

    // 0x14133be54: mov eax, ecx
    rax = t2;

    // 0x14133be56: and eax, esi
    rax = t3;

    // 0x14133be58: lea r8d, [rcx + 2]
    r8 = t4;

    // 0x14133be5c: and r8d, esi
    r8 = t5;

    // 0x14133be5f: mov rdx, rcx
    rdx = v2809;

    // 0x14133be62: mov rdi, rcx
    rdi = v2809;

    // 0x14133be6c: shr rdx, 0x16
    rdx = t6;

    // 0x14133be74: mov ecx, edx
    rcx = t7;

    // 0x14133be76: and ecx, esi
    rcx = t8;

    // 0x14133be7b: mov eax, edx
    rax = t9;

    // 0x14133be7d: adc eax, 0
    rax = t10;

    // 0x14133be80: mov edx, eax
    rdx = t10;

    // 0x14133be82: and edx, esi
    rdx = t11;

    // 0x14133be84: shl rax, 0x16
    rax = t12;

    // 0x14133be88: or r8, rax
    r8 = t13;

    // 0x14133be8b: mov rax, rdi
    rax = v2839;

    // 0x14133be8e: shr rax, 0x2c
    rax = t14;

    // 0x14133be9b: adc eax, 0
    rax = t15;

    // 0x14133be9e: shl rax, 0x2c
    rax = t16;

    // 0x14133beac: and r8, rcx
    r8 = t17;

    // 0x14133beaf: or r8, rax
    r8 = t18;

    // 0x14133bed3: mov rdx, rax
    rdx = v3026;

    // 0x14133bed6: mov rsi, rax
    rsi = v3026;

    // 0x14133bed9: sub rdx, r8
    rdx = t19;

    // 0x14133bedc: imul rdx, rcx
    rdx = v3032;

    // 0x14133bf02: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14133bf0a: mov rdx, r10
    rdx = v3077;

    // 0x14133bf17: add rdx, qword ptr [r12 + 0x120]
    rdx = t20;

    // 0x14133bf61: mov r14, rcx
    r14 = v3085;

    // 0x14133bf8f: mov r11, rbx
    r11 = v3239;

    // 0x14133bf95: mov r8, r11
    r8 = v3243;

    // 0x14133bf9b: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14133bfad: mov rax, rdi
    rax = v3261;

    // 0x14133bfb0: xor rax, r13
    rax = t21;

    // 0x14133bfb3: imul rax, r13
    rax = t22;

    // 0x14133bfb7: mov rcx, rax
    rcx = v3274;

    // 0x14133bfba: shr rcx, 0x3c
    rcx = t23;

    // 0x14133bfbe: mov rdx, rax
    rdx = v3274;

    // 0x14133bfc1: shr rdx, 0x20
    rdx = t24;

    // 0x14133bfc5: shr rdx, cl
    rdx = t25;

    // 0x14133bfdc: xor rdx, rax
    rdx = t26;

    // 0x14133bfdf: imul rdx, r13
    rdx = t27;

    // 0x14133bfed: mov r8, rdi
    r8 = v3261;

    // 0x14133bff0: xor r8, rax
    r8 = t28;

    // 0x14133bff3: imul r8, rax
    r8 = t29;

    // 0x14133bff7: mov rcx, r8
    rcx = v3346;

    // 0x14133bffa: shr rcx, 0x3c
    rcx = t30;

    // 0x14133bffe: mov r13, r8
    r13 = v3346;

    // 0x14133c001: shr r13, 0x20
    r13 = t31;

    // 0x14133c005: shr r13, cl
    r13 = t32;

    // 0x14133c008: xor r13, r8
    r13 = t33;

    // 0x14133c00b: imul r13, rax
    r13 = t34;

    // 0x14133c00f: xor rdx, r13
    rdx = t35;

    // 0x14133c01c: xor rsi, rdx
    rsi = t36;

    // 0x14133c029: mov rax, rdi
    rax = v3261;

    // 0x14133c02c: xor rax, r8
    rax = t37;

    // 0x14133c02f: imul rax, r8
    rax = t38;

    // 0x14133c033: mov rcx, rax
    rcx = v3413;

    // 0x14133c036: shr rcx, 0x3c
    rcx = t39;

    // 0x14133c03a: mov rdx, rax
    rdx = v3413;

    // 0x14133c03d: shr rdx, 0x20
    rdx = t40;

    // 0x14133c041: shr rdx, cl
    rdx = t41;

    // 0x14133c044: xor rdx, rax
    rdx = t42;

    // 0x14133c047: imul rdx, r8
    rdx = t43;

    // 0x14133c04b: xor rdx, r13
    rdx = t44;

    // 0x14133c058: mov rax, rdi
    rax = v3261;

    // 0x14133c05b: xor rax, r9
    rax = t45;

    // 0x14133c05e: imul rax, r9
    rax = t46;

    // 0x14133c062: mov rcx, rax
    rcx = v3471;

    // 0x14133c065: shr rcx, 0x3c
    rcx = t47;

    // 0x14133c069: mov r8, rax
    r8 = v3471;

    // 0x14133c06c: shr r8, 0x20
    r8 = t48;

    // 0x14133c070: shr r8, cl
    r8 = t49;

    // 0x14133c07d: xor rcx, rdx
    rcx = t50;

    // 0x14133c080: or rcx, rsi
    rcx = t51;

    // 0x14133c083: xor r8, rax
    r8 = t52;

    // 0x14133c086: imul r8, r9
    r8 = t53;

    // 0x14133c08a: xor r8, r13
    r8 = t54;

    // 0x14133c097: xor rax, r8
    rax = t55;

    // 0x14133c09a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3211;

    // 0x14133c0a7: or rax, rcx
    rax = t56;

    // 0x14133c0aa: setne dl
    rdx = t57;

    // 0x14133c0ad: mov r13, rdi
    r13 = v3261;

    // 0x14133c0b0: shr r13, 0x32
    r13 = t58;

    // 0x14133c0b4: mov rcx, rdi
    rcx = v3261;

    // 0x14133c0b7: shr rcx, 0x19
    rcx = t59;

    // 0x14133c0bb: mov eax, edi
    rax = t60;

    // 0x14133c0bd: mov r9, rdi
    r9 = v3261;

    // 0x14133c0c0: neg eax
    rax = t61;

    // 0x14133c0c9: setne sil
    rsi = t62;

    // 0x14133c0cd: add ecx, esi
    rcx = t63;

    // 0x14133c0cf: mov edi, ecx
    rdi = t63;

    // 0x14133c0d1: neg edi
    rdi = t64;

    // 0x14133c0de: setne r8b
    r8 = t65;

    // 0x14133c0e2: sete al
    rax = t66;

    // 0x14133c0e5: and eax, esi
    rax = t67;

    // 0x14133c0e7: or eax, r8d
    rax = t68;

    // 0x14133c0f6: sub esi, r9d
    rsi = t69;

    // 0x14133c0fe: and esi, edi
    rsi = t70;

    // 0x14133c105: setb dil
    rdi = t71;

    // 0x14133c109: mov esi, edi
    rsi = t72;

    // 0x14133c10b: sub esi, ecx
    rsi = t73;

    // 0x14133c115: sete cl
    rcx = t74;

    // 0x14133c118: and ecx, edi
    rcx = t75;

    // 0x14133c11a: add eax, r13d
    rax = t76;

    // 0x14133c11d: sub ecx, eax
    rcx = t77;

    // 0x14133c11f: shr ecx, 0xd
    rcx = t78;

    // 0x14133c122: and ecx, 1
    rcx = t79;

    // 0x14133c125: mov rsi, r9
    rsi = v3590;

    // 0x14133c128: shr rsi, 0x3f
    rsi = t80;

    // 0x14133c12c: mov edi, esi
    rdi = t81;

    // 0x14133c12e: and dil, cl
    rdi = t82;

    // 0x14133c131: xor dil, cl
    rdi = t83;

    // 0x14133c144: xor dil, 1
    rdi = t84;

    // 0x14133c148: and dil, dl
    rdi = t85;

    // 0x14133c14b: and sil, dil
    rsi = t86;

    // 0x14133c14e: xor sil, dil
    rsi = t87;

    // 0x14133c151: movzx ecx, sil
    rcx = t88;

    // 0x14133c155: imul r12, rcx
    r12 = t89;

    // 0x14133c159: mov rdi, rcx
    rdi = v3871;

    // 0x14133c15c: add rax, r12
    rax = t90;

    // 0x14133c169: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2805;

    // 0x14133c180: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2673;

    // 0x14133c187: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x14133c191: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x14133c19c: mov r8, qword ptr [rcx + 0xc0]
    r8 = v2390;

    // 0x14133c1a3: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x14133c1b1: mov r15, qword ptr [rcx + 0xf0]
    r15 = v2406;

    // 0x14133c1b8: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x14133c1c6: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x14133c1d4: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x14133c1e2: mov rsi, qword ptr [rcx + 0x158]
    rsi = v2059;

    // 0x14133c1f0: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x14133c1fe: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2978;

    // 0x14133c202: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3040;

    // 0x14133c215: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3545;

    // 0x14133c224: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3158;

    // 0x14133c230: mov r9, rcx
    r9 = v4035;

    // 0x14133c24b: imul r10, rdi
    r10 = t91;

    // 0x14133c252: add r10, rax
    r10 = t92;

    // 0x14133c284: mov r13, r12
    r13 = v3889;

    // 0x14133c287: mov rcx, r11
    rcx = v3243;

    // 0x14133c2aa: imul rdx, rdi
    rdx = t93;

    // 0x14133c2ae: mov r12, rdi
    r12 = v3877;

    // 0x14133c2b1: add rcx, rdx
    rcx = t94;

    // 0x14133c2cb: mov rdx, rbx
    rdx = v4237;

    // 0x14133c2de: mov rdx, r8
    rdx = v3936;

    // 0x14133c2f4: imul rdi, r12
    rdi = t95;

    // 0x14133c2f8: add r10, rdi
    r10 = t96;

    // 0x14133c328: imul r8, r12
    r8 = t97;

    // 0x14133c333: add rax, r8
    rax = t98;

    // 0x14133c377: mov rcx, qword ptr [rcx + r9]
    rcx = v4131;

    // 0x14133c386: mov rcx, qword ptr [r10 + r9]
    rcx = v4131;

    // 0x14133c395: mov r10, rsi
    r10 = v4052;

    // 0x14133c398: mov rax, qword ptr [rax + r9]
    rax = v4131;

    // 0x14133c3a3: imul rdi, qword ptr [rbp - 0x40]
    rdi = v4392;

    // 0x14133c3c2: imul r8, r12
    r8 = t99;

    // 0x14133c3c6: add rax, r8
    rax = t100;

    // 0x14133c3c9: mov r11, rax
    r11 = v4533;

    // 0x14133c3d1: mov rdx, r15
    rdx = v3951;

    // 0x14133c3d4: mov r13, r15
    r13 = v3951;

    // 0x14133c3da: mov r12, r15
    r12 = v3951;

    // 0x14133c3f2: mov rax, r15
    rax = v4583;

    // 0x14133c400: mov rcx, r8
    rcx = v4596;

    // 0x14133c40e: add rcx, rbx
    rcx = v4609;

    // 0x14133c411: mov r14, rcx
    r14 = v4613;

    // 0x14133c414: add rcx, rax
    rcx = v4589;

    // 0x14133c434: add rax, rax
    rax = v4649;

    // 0x14133c441: add rcx, rsi
    rcx = v4664;

    // 0x14133c444: mov r9, rcx
    r9 = v4666;

    // 0x14133c447: sub rcx, rax
    rcx = v4666;

    // 0x14133c474: mov r15, r10
    r15 = v4473;

    // 0x14133c48f: mov r11, rdi
    r11 = v4640;

    // 0x14133c4df: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2805;

    // 0x14133c4f3: mov rbx, r11
    rbx = v4908;

    // 0x14133c507: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4022;

    // 0x14133c50b: mov rdi, rsi
    rdi = v4957;

    // 0x14133c50e: xor rdi, rdx
    rdi = v4955;

    // 0x14133c515: mov rcx, rdi
    rcx = v4968;

    // 0x14133c51c: mov r9, rdi
    r9 = v4968;

    // 0x14133c523: shr r9, cl
    r9 = v4983;

    // 0x14133c544: mov rdx, rsi
    rdx = v4957;

    // 0x14133c547: xor rdx, rax
    rdx = v5018;

    // 0x14133c54e: mov rcx, rdx
    rcx = v5029;

    // 0x14133c555: mov rdi, rdx
    rdi = v5029;

    // 0x14133c573: mov r10, rsi
    r10 = v4957;

    // 0x14133c576: xor r10, rdx
    r10 = v5076;

    // 0x14133c57d: mov rcx, r10
    rcx = v5087;

    // 0x14133c584: mov rax, r10
    rax = v5087;

    // 0x14133c5af: mov r9, rsi
    r9 = v4957;

    // 0x14133c5b2: xor r9, rdx
    r9 = v5144;

    // 0x14133c5b9: mov rcx, r9
    rcx = v5155;

    // 0x14133c5c0: mov r10, r9
    r10 = v5155;

    // 0x14133c5f2: mov r13, r15
    r13 = v4749;

    // 0x14133c5f5: add r11, rbx
    r11 = v4942;

    // 0x14133c611: mov r9, rsi
    r9 = v4957;

    // 0x14133c614: xor r9, rdx
    r9 = v5261;

    // 0x14133c61b: mov rcx, r9
    rcx = v5272;

    // 0x14133c622: mov r10, r9
    r10 = v5272;

    // 0x14133c64d: mov rbx, rcx
    rbx = v5333;

    // 0x14133c661: mov r9, rsi
    r9 = v4957;

    // 0x14133c664: xor r9, rdx
    r9 = v5353;

    // 0x14133c66b: mov rcx, r9
    rcx = v5364;

    // 0x14133c672: mov rax, r9
    rax = v5364;

    // 0x14133c686: mov r11, rsi
    r11 = v4957;

    // 0x14133c689: xor r11, r10
    r11 = v5393;

    // 0x14133c690: mov rcx, r11
    rcx = v5404;

    // 0x14133c697: mov rdi, r11
    rdi = v5404;

    // 0x14133c69e: shr rdi, cl
    rdi = v5419;

    // 0x14133c6c9: mov r9, rsi
    r9 = v4957;

    // 0x14133c6cc: xor r9, rax
    r9 = v5471;

    // 0x14133c6d3: mov rcx, r9
    rcx = v5482;

    // 0x14133c6da: mov r10, r9
    r10 = v5482;

    // 0x14133c701: or rax, rdx
    rax = v5464;

    // 0x14133c711: mov rdx, rsi
    rdx = v4957;

    // 0x14133c714: xor rdx, rax
    rdx = v5558;

    // 0x14133c71b: mov rcx, rdx
    rcx = v5569;

    // 0x14133c722: mov r9, rdx
    r9 = v5569;

    // 0x14133c748: mov r9, rcx
    r9 = v5633;

    // 0x14133c755: mov rdx, rsi
    rdx = v4957;

    // 0x14133c758: xor rdx, rax
    rdx = v5637;

    // 0x14133c75f: mov rcx, rdx
    rcx = v5648;

    // 0x14133c766: mov r10, rdx
    r10 = v5648;

    // 0x14133c773: mov r11, r9
    r11 = v5677;

    // 0x14133c78e: mov rax, r10
    rax = v5708;

    // 0x14133c791: sub rax, r8
    rax = v5726;

    // 0x14133c7ab: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3951;

    // 0x14133c7b2: mov rdx, r9
    rdx = v5748;

    // 0x14133c7b5: xor rdx, rax
    rdx = v5746;

    // 0x14133c7bc: mov rcx, rdx
    rcx = v5759;

    // 0x14133c7c3: mov r10, rdx
    r10 = v5759;

    // 0x14133c7cd: imul rdi, r11
    rdi = v5738;

    // 0x14133c7d1: add rdi, r8
    rdi = v5788;

    // 0x14133c7e5: mov rdx, r9
    rdx = v5748;

    // 0x14133c7e8: mov r8, r9
    r8 = v5748;

    // 0x14133c7eb: xor rdx, rax
    rdx = v5811;

    // 0x14133c7f2: mov rcx, rdx
    rcx = v5824;

    // 0x14133c7f9: mov r9, rdx
    r9 = v5824;

    // 0x14133c817: mov rdx, r8
    rdx = v5815;

    // 0x14133c81a: mov r14, r8
    r14 = v5815;

    // 0x14133c81d: xor rdx, rax
    rdx = v5871;

    // 0x14133c824: mov rcx, rdx
    rcx = v5884;

    // 0x14133c82b: mov r8, rdx
    r8 = v5884;

    // 0x14133c859: mov rdx, r12
    rdx = v4917;

    // 0x14133c867: mov r15, r12
    r15 = v4917;

    // 0x14133c86a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3013;

    // 0x14133c885: imul r8, r10
    r8 = v5990;

    // 0x14133c899: mov r10, r14
    r10 = v5875;

    // 0x14133c89c: xor r10, rdx
    r10 = v6011;

    // 0x14133c8a3: mov rcx, r10
    rcx = v6022;

    // 0x14133c8aa: mov r11, r10
    r11 = v6022;

    // 0x14133c8bb: mov rdx, rbx
    rdx = v5968;

    // 0x14133c8d5: mov r11, rcx
    r11 = v6095;

    // 0x14133c8e5: mov r10, r14
    r10 = v5875;

    // 0x14133c8e8: xor r10, rdx
    r10 = v6101;

    // 0x14133c8ef: mov rcx, r10
    rcx = v6112;

    // 0x14133c8f6: mov rbx, r10
    rbx = v6112;

    // 0x14133c91b: mov rax, rbx
    rax = v6170;

    // 0x14133c935: mov rax, qword ptr [rbp - 0x168]
    rax = v3910;

    // 0x14133c93f: lea rcx, [r8 + r9]
    rcx = v5998;

    // 0x14133c96a: add rcx, r10
    rcx = v6249;

    // 0x14133c984: mov r15, r14
    r15 = v5875;

    // 0x14133c987: mov r11, r14
    r11 = v5875;

    // 0x14133c98a: xor r11, rdx
    r11 = v6302;

    // 0x14133c991: mov rcx, r11
    rcx = v6315;

    // 0x14133c998: mov r14, r11
    r14 = v6315;

    // 0x14133c9af: mov r12, r15
    r12 = v6304;

    // 0x14133c9b2: mov r13, r15
    r13 = v6304;

    // 0x14133c9b5: xor r12, r11
    r12 = v6351;

    // 0x14133c9bc: mov rcx, r12
    rcx = v6364;

    // 0x14133c9c3: mov r15, r12
    r15 = v6364;

    // 0x14133c9e5: mov r11, r13
    r11 = v6355;

    // 0x14133c9e8: xor r11, rdx
    r11 = v6415;

    // 0x14133c9ef: mov rcx, r11
    rcx = v6426;

    // 0x14133c9f6: mov r12, r11
    r12 = v6426;

    // 0x14133ca24: add rax, r10
    rax = v6232;

    // 0x14133ca27: mov r11, qword ptr [rbp - 0x148]
    r11 = v4207;

    // 0x14133ca2e: mov r12, qword ptr [rbp - 0x10]
    r12 = v3158;

    // 0x14133ca32: and r11b, r12b
    r11 = t101;

    // 0x14133ca44: add rax, rbx
    rax = v6491;

    // 0x14133ca5b: mov r11, r13
    r11 = v6355;

    // 0x14133ca5e: xor r11, rdx
    r11 = v6551;

    // 0x14133ca65: mov rcx, r11
    rcx = v6562;

    // 0x14133ca6c: mov r12, r11
    r12 = v6562;

    // 0x14133ca92: mov r12, rdx
    r12 = v6626;

    // 0x14133ca9f: mov r11, r13
    r11 = v6355;

    // 0x14133caa2: xor r11, rdx
    r11 = v6630;

    // 0x14133caa9: mov rcx, r11
    rcx = v6641;

    // 0x14133cab0: mov r13, r11
    r13 = v6641;

    // 0x14133cad9: mov rcx, r13
    rcx = v6701;

    // 0x14133cae2: sub rcx, r9
    rcx = v6729;

    // 0x14133cae5: sub rcx, r10
    rcx = v6737;

    // 0x14133cae8: sub rcx, rbx
    rcx = v6745;

    // 0x14133cb02: mov rdi, rsi
    rdi = v4957;

    // 0x14133cb05: xor rdi, rdx
    rdi = v6771;

    // 0x14133cb0c: mov rcx, rdi
    rcx = v6782;

    // 0x14133cb13: mov r9, rdi
    r9 = v6782;

    // 0x14133cb1a: shr r9, cl
    r9 = v6797;

    // 0x14133cb21: add r8, rax
    r8 = v6527;

    // 0x14133cb43: xor rsi, rax
    rsi = v6856;

    // 0x14133cb4a: mov rcx, rsi
    rcx = v6865;

    // 0x14133cb51: mov rdx, rsi
    rdx = v6865;

    // 0x14133cb73: mov rax, qword ptr [rbp - 0x18]
    rax = v2978;

    // 0x14133cb77: imul rcx, rax
    rcx = t102;

    // 0x14133cb8c: imul rcx, rax
    rcx = t103;

    // 0x14133cb97: mov rax, rdx
    rax = v6901;

    // 0x14133cbb7: mov rsi, rdx
    rsi = v6972;

    // 0x14133cc70: mov rdi, rsi
    rdi = v6980;

    // 0x14133cc7e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2809;

    // 0x14133cc85: add ecx, esi
    rcx = t104;

    // 0x14133cc8e: mov r10d, ecx
    r10 = t104;

    // 0x14133cc91: and r10d, eax
    r10 = t105;

    // 0x14133cc97: add ecx, edx
    rcx = t104;

    // 0x14133cca0: and ecx, eax
    rcx = t106;

    // 0x14133cca9: mov rcx, rsi
    rcx = v6980;

    // 0x14133ccfa: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2852;

    // 0x14133ccfe: lea r11d, [rcx + rdi]
    r11 = t107;

    // 0x14133cd02: add edx, r11d
    rdx = t107;

    // 0x14133cd05: add edx, eax
    rdx = t107;

    // 0x14133cd07: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7013;

    // 0x14133cd2e: add edx, eax
    rdx = t107;

    // 0x14133cd61: seta r8b
    r8 = t108;

    // 0x14133cd65: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7162;

    // 0x14133cd84: mov rax, qword ptr [rbp - 0x38]
    rax = v7124;

    // 0x14133cdd0: seta bl
    rbx = t109;

    // 0x14133cdd3: add edx, r8d
    rdx = t110;

    // 0x14133cdd6: add edx, ecx
    rdx = t110;

    // 0x14133cde8: add esi, edx
    rsi = t110;

    // 0x14133cdea: add esi, dword ptr [rbp - 0x58]
    rsi = t110;

    // 0x14133cded: add esi, r14d
    rsi = t110;

    // 0x14133cdf0: add esi, r15d
    rsi = t110;

    // 0x14133cdfa: add esi, ebx
    rsi = t111;

    // 0x14133ce03: mov eax, esi
    rax = t111;

    // 0x14133ce0a: and eax, edi
    rax = t112;

    // 0x14133ce0c: shl rsi, 0x16
    rsi = t113;

    // 0x14133ce17: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6980;

    // 0x14133ce22: mov rdx, rcx
    rdx = v7908;

    // 0x14133ce2c: add r11d, r8d
    r11 = t114;

    // 0x14133ce2f: mov esi, r11d
    rsi = t114;

    // 0x14133ce32: and esi, edi
    rsi = t115;

    // 0x14133ce39: seta dil
    rdi = t116;

    // 0x14133ce3d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2852;

    // 0x14133ce41: lea r15d, [r8 + rcx]
    r15 = t117;

    // 0x14133ce4e: sete sil
    rsi = t118;

    // 0x14133ce52: and esi, r8d
    rsi = t119;

    // 0x14133ce55: or esi, edi
    rsi = t120;

    // 0x14133ce57: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2927;

    // 0x14133ce5e: add ecx, edx
    rcx = t121;

    // 0x14133ce60: add esi, ecx
    rsi = t122;

    // 0x14133ce62: add r11d, ebx
    r11 = t123;

    // 0x14133ce6e: sete dil
    rdi = t124;

    // 0x14133ce72: and edi, ebx
    rdi = t125;

    // 0x14133ce74: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7339;

    // 0x14133ce88: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7682;

    // 0x14133ce96: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7600;

    // 0x14133cea5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7518;

    // 0x14133cea9: mov r14, qword ptr [rbp - 0x98]
    r14 = v7482;

    // 0x14133ceb4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7563;

    // 0x14133ced2: seta cl
    rcx = t126;

    // 0x14133ced5: or ecx, edi
    rcx = t127;

    // 0x14133ced7: add ecx, esi
    rcx = t128;

    // 0x14133cedd: mov r11, qword ptr [rbp - 0x178]
    r11 = v7025;

    // 0x14133cee4: mov rdx, r11
    rdx = v8200;

    // 0x14133cf1f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7013;

    // 0x14133cf33: mov rcx, qword ptr [rbp - 0x170]
    rcx = v7372;

    // 0x14133cf81: mov rbx, qword ptr [rbp - 0x118]
    rbx = v7390;

    // 0x14133cf88: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7682;

    // 0x14133d016: mov rax, qword ptr [rbp - 0xa8]
    rax = v7283;

    // 0x14133d01d: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7888;

    // 0x14133d024: add rax, rcx
    rax = t129;

    // 0x14133d031: and rax, rcx
    rax = t130;

    // 0x14133d034: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6984;

    // 0x14133d03b: sub rax, rcx
    rax = t131;

    // 0x14133d048: add rdx, rax
    rdx = t132;

    // 0x14133d04b: mov rax, qword ptr [rbp - 0x70]
    rax = v8181;

    // 0x14133d04f: add eax, r14d
    rax = t128;

    // 0x14133d056: shl rax, 0x2c
    rax = t133;

    // 0x14133d05a: add rdx, rax
    rdx = t134;

    // 0x14133d06e: mov rcx, rax
    rcx = v8808;

    // 0x14133d071: mov r8, rax
    r8 = v8808;

    // 0x14133d07c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2809;

    // 0x14133d083: mov eax, esi
    rax = t135;

    // 0x14133d085: neg eax
    rax = t136;

    // 0x14133d08e: setne cl
    rcx = t137;

    // 0x14133d091: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2852;

    // 0x14133d095: add edi, ecx
    rdi = t138;

    // 0x14133d097: mov eax, edi
    rax = t138;

    // 0x14133d099: neg eax
    rax = t139;

    // 0x14133d0a4: setne dl
    rdx = t140;

    // 0x14133d0a7: sete bl
    rbx = t141;

    // 0x14133d0aa: and ebx, ecx
    rbx = t142;

    // 0x14133d0ac: or ebx, edx
    rbx = t143;

    // 0x14133d0b1: sub edx, esi
    rdx = t144;

    // 0x14133d0b3: mov rsi, r8
    rsi = v8818;

    // 0x14133d0c9: sub esi, edi
    rsi = t145;

    // 0x14133d0d1: mov r8d, edx
    r8 = t144;

    // 0x14133d0d4: and r8d, r9d
    r8 = t146;

    // 0x14133d0e3: seta r9b
    r9 = t147;

    // 0x14133d0e7: add esi, r9d
    rsi = t148;

    // 0x14133d0ea: mov ecx, esi
    rcx = t148;

    // 0x14133d0ec: and ecx, r12d
    rcx = t149;

    // 0x14133d0f4: seta r10b
    r10 = t150;

    // 0x14133d0f8: mov eax, r9d
    rax = t151;

    // 0x14133d0fb: sub eax, edi
    rax = t152;

    // 0x14133d105: sete r8b
    r8 = t153;

    // 0x14133d109: and r8d, r9d
    r8 = t154;

    // 0x14133d10c: or r8d, r10d
    r8 = t155;

    // 0x14133d10f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6980;

    // 0x14133d116: sub edx, ecx
    rdx = t156;

    // 0x14133d11d: mov eax, edx
    rax = t156;

    // 0x14133d11f: and eax, r12d
    rax = t157;

    // 0x14133d127: mov rdi, rcx
    rdi = v9119;

    // 0x14133d12a: seta r9b
    r9 = t158;

    // 0x14133d12e: lea eax, [r9 + rsi]
    rax = t159;

    // 0x14133d139: sete cl
    rcx = t160;

    // 0x14133d13c: and ecx, r9d
    rcx = t161;

    // 0x14133d13f: mov rax, r9
    rax = v9153;

    // 0x14133d149: mov r9, qword ptr [rbp - 0x198]
    r9 = v7303;

    // 0x14133d150: sub esi, r9d
    rsi = t148;

    // 0x14133d15c: lea r15d, [rax + rsi]
    r15 = t162;

    // 0x14133d160: sub r15d, r10d
    r15 = t163;

    // 0x14133d163: mov eax, r15d
    rax = t163;

    // 0x14133d166: and eax, r12d
    rax = t164;

    // 0x14133d17a: seta al
    rax = t165;

    // 0x14133d17d: or eax, ecx
    rax = t166;

    // 0x14133d197: mov rax, qword ptr [rbp - 0x190]
    rax = v7640;

    // 0x14133d1aa: mov rcx, rax
    rcx = v9342;

    // 0x14133d1ad: mov rax, qword ptr [rbp - 0x20]
    rax = v7682;

    // 0x14133d1bd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7518;

    // 0x14133d1c1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7563;

    // 0x14133d204: sub edx, r9d
    rdx = t156;

    // 0x14133d207: and edx, r12d
    rdx = t167;

    // 0x14133d20e: seta cl
    rcx = t168;

    // 0x14133d211: add r15d, ecx
    r15 = t169;

    // 0x14133d21d: sete al
    rax = t170;

    // 0x14133d220: sub esi, dword ptr [rbp - 0x20]
    rsi = t148;

    // 0x14133d223: add esi, dword ptr [rbp - 0x90]
    rsi = t171;

    // 0x14133d229: sub esi, r10d
    rsi = t172;

    // 0x14133d22c: sub esi, dword ptr [rbp - 0x10]
    rsi = t172;

    // 0x14133d22f: sub esi, dword ptr [rbp - 0x58]
    rsi = t172;

    // 0x14133d232: sub esi, dword ptr [rbp - 0x18]
    rsi = t172;

    // 0x14133d235: and eax, ecx
    rax = t173;

    // 0x14133d237: add esi, ecx
    rsi = t174;

    // 0x14133d239: sub esi, dword ptr [rbp - 0x48]
    rsi = t174;

    // 0x14133d23c: sub esi, edi
    rsi = t174;

    // 0x14133d23e: and r12d, esi
    r12 = t175;

    // 0x14133d246: seta cl
    rcx = t176;

    // 0x14133d249: or ecx, eax
    rcx = t177;

    // 0x14133d24b: add ebx, dword ptr [rbp - 0x150]
    rbx = t178;

    // 0x14133d251: add ebx, dword ptr [rbp - 0x1a0]
    rbx = t178;

    // 0x14133d257: add ebx, r14d
    rbx = t179;

    // 0x14133d25a: add ebx, dword ptr [rbp - 0x24]
    rbx = t179;

    // 0x14133d25d: add ebx, r13d
    rbx = t179;

    // 0x14133d260: add r8d, dword ptr [rbp - 0x68]
    r8 = t155;

    // 0x14133d264: add r8d, dword ptr [rbp - 0x78]
    r8 = t180;

    // 0x14133d268: add r8d, ecx
    r8 = t181;

    // 0x14133d26b: sub r8d, ebx
    r8 = t182;

    // 0x14133d26e: mov eax, r8d
    rax = t182;

    // 0x14133d271: shr eax, 0x13
    rax = t183;

    // 0x14133d274: and eax, 1
    rax = t184;

    // 0x14133d277: mov r15, qword ptr [rbp - 0x60]
    r15 = v8818;

    // 0x14133d27b: mov r9, r15
    r9 = v9771;

    // 0x14133d282: mov r14, qword ptr [rbp - 0x70]
    r14 = v8761;

    // 0x14133d286: shr r14d, 0x13
    r14 = t185;

    // 0x14133d28a: and r14d, 1
    r14 = t186;

    // 0x14133d28e: xor r14b, r9b
    r14 = t187;

    // 0x14133d294: xor bl, al
    rbx = t188;

    // 0x14133d296: and bl, r14b
    rbx = t189;

    // 0x14133d299: xor bl, al
    rbx = t190;

    // 0x14133d29b: shl rsi, 0x16
    rsi = t191;

    // 0x14133d29f: or rdx, rsi
    rdx = t192;

    // 0x14133d2ac: and rdx, rax
    rdx = t193;

    // 0x14133d2af: shl r8, 0x2c
    r8 = t194;

    // 0x14133d2b3: or rdx, r8
    rdx = t195;

    // 0x14133d2c0: mov r10, rdx
    r10 = v9860;

    // 0x14133d2c3: xor r10, r8
    r10 = t196;

    // 0x14133d2c6: imul r10, r8
    r10 = t197;

    // 0x14133d2ca: mov rcx, r10
    rcx = v9878;

    // 0x14133d2cd: shr rcx, 0x3c
    rcx = t198;

    // 0x14133d2d1: mov rax, r10
    rax = v9878;

    // 0x14133d2d4: shr rax, 0x20
    rax = t199;

    // 0x14133d2d8: shr rax, cl
    rax = t200;

    // 0x14133d2e5: mov r11, rdx
    r11 = v9860;

    // 0x14133d2e8: xor r11, rdi
    r11 = t201;

    // 0x14133d2eb: imul r11, rdi
    r11 = t202;

    // 0x14133d2ef: mov rcx, r11
    rcx = v9918;

    // 0x14133d2f2: shr rcx, 0x3c
    rcx = t203;

    // 0x14133d2f6: mov rsi, r11
    rsi = v9918;

    // 0x14133d2f9: shr rsi, 0x20
    rsi = t204;

    // 0x14133d2fd: shr rsi, cl
    rsi = t205;

    // 0x14133d300: xor rax, r10
    rax = t206;

    // 0x14133d303: imul rax, r8
    rax = t207;

    // 0x14133d307: xor rsi, r11
    rsi = t208;

    // 0x14133d30a: imul rsi, rdi
    rsi = t209;

    // 0x14133d30e: xor rax, rsi
    rax = t210;

    // 0x14133d31b: xor rdi, rax
    rdi = t211;

    // 0x14133d328: mov r8, rdx
    r8 = v9860;

    // 0x14133d32b: xor r8, rax
    r8 = t212;

    // 0x14133d32e: imul r8, rax
    r8 = t213;

    // 0x14133d332: mov rcx, r8
    rcx = v9996;

    // 0x14133d335: shr rcx, 0x3c
    rcx = t214;

    // 0x14133d339: mov r10, r8
    r10 = v9996;

    // 0x14133d33c: shr r10, 0x20
    r10 = t215;

    // 0x14133d340: shr r10, cl
    r10 = t216;

    // 0x14133d343: xor r10, r8
    r10 = t217;

    // 0x14133d346: imul r10, rax
    r10 = t218;

    // 0x14133d34a: xor r10, rsi
    r10 = t219;

    // 0x14133d357: xor rax, r10
    rax = t220;

    // 0x14133d35a: or rax, rdi
    rax = t221;

    // 0x14133d367: xor rdx, rdi
    rdx = t222;

    // 0x14133d36a: imul rdx, rdi
    rdx = t223;

    // 0x14133d36e: mov rcx, rdx
    rcx = v10068;

    // 0x14133d371: shr rcx, 0x3c
    rcx = t224;

    // 0x14133d375: mov r8, rdx
    r8 = v10068;

    // 0x14133d378: shr r8, 0x20
    r8 = t225;

    // 0x14133d37c: shr r8, cl
    r8 = t226;

    // 0x14133d37f: xor r8, rdx
    r8 = t227;

    // 0x14133d382: imul r8, rdi
    r8 = t228;

    // 0x14133d386: xor r8, rsi
    r8 = t229;

    // 0x14133d393: xor rcx, r8
    rcx = t230;

    // 0x14133d396: or rcx, rax
    rcx = t231;

    // 0x14133d399: not bl
    rbx = t232;

    // 0x14133d39b: setne al
    rax = t233;

    // 0x14133d39e: and al, bl
    rax = t234;

    // 0x14133d3a0: xor r9b, al
    r9 = t235;

    // 0x14133d3a3: and r9b, r14b
    r9 = t236;

    // 0x14133d3a6: xor r9b, al
    r9 = t237;

    // 0x14133d3a9: movzx ecx, r9b
    rcx = t238;

    // 0x14133d3b1: mov rax, qword ptr [rbp - 0x50]
    rax = v8787;

    // 0x14133d3b5: imul rax, rcx
    rax = t239;

    // 0x14133d3b9: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v6937;

    // 0x14133d3c0: mov rdx, r15
    rdx = v9771;

    // 0x14133d3c3: add rdx, rdi
    rdx = t240;

    // 0x14133d3c6: add rdx, rax
    rdx = t241;

    // 0x14133d3c9: add rax, qword ptr [rbp - 0x120]
    rax = t242;

    // 0x14133d3da: imul rcx, rax
    rcx = t243;

    // 0x14133d3e6: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v6920;

    // 0x14133d3ed: add r9, rdx
    r9 = v10222;

    // 0x14133d3f0: sub rdi, rdx
    rdi = v10184;

    // 0x14133d3fd: add rdx, rcx
    rdx = t244;

    // 0x14133d400: add rdx, rdi
    rdx = t245;

    // 0x14133d403: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x14133d410: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v4456;

    // 0x14133d417: mov rsi, r8
    rsi = v10275;

    // 0x14133d41d: mov rax, qword ptr [rbp - 0x208]
    rax = v3979;

    // 0x14133d424: mov rcx, rdi
    rcx = v10232;

    // 0x14133d427: add rax, rdi
    rax = t246;

    // 0x14133d42a: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2792;

    // 0x14133d431: add rdi, rcx
    rdi = t247;

    // 0x14133d434: add rsi, rcx
    rsi = t248;

    // 0x14133d437: imul rdx, qword ptr [rbp - 0xd0]
    rdx = v10250;

    // 0x14133d43f: mov rcx, r9
    rcx = v10224;

    // 0x14133d442: add rcx, rdx
    rcx = t249;

    // 0x14133d445: sub rax, rdx
    rax = t250;

    // 0x14133d448: sub rdi, rdx
    rdi = t251;

    // 0x14133d44b: sub rsi, rdx
    rsi = t252;

    // 0x14133d44e: imul rax, qword ptr [rbp - 0xd8]
    rax = v10330;

    // 0x14133d456: mov rdx, rcx
    rdx = v10322;

    // 0x14133d459: add rdx, rax
    rdx = t253;

    // 0x14133d45c: sub rdi, rax
    rdi = t254;

    // 0x14133d45f: sub rsi, rax
    rsi = t255;

    // 0x14133d462: mov rcx, rdi
    rcx = v10368;

    // 0x14133d46d: add rdx, rcx
    rdx = v10360;

    // 0x14133d470: sub rsi, rcx
    rsi = v10376;

    // 0x14133d473: sub rdi, rcx
    rdi = v10368;

    // 0x14133d47e: add rdx, rsi
    rdx = v10390;

    // 0x14133d481: sub rdi, rsi
    rdi = v10406;

    // 0x14133d484: mov rax, qword ptr [rbp - 0x140]
    rax = v6510;

    // 0x14133d48b: mov r9, qword ptr [rbp - 0x130]
    r9 = v6672;

    // 0x14133d492: or rax, r9
    rax = v10436;

    // 0x14133d499: mov r10, rax
    r10 = v10438;

    // 0x14133d4a0: add rdi, rdx
    rdi = v10418;

    // 0x14133d4aa: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3923;

    // 0x14133d4b1: mov rax, qword ptr [rbp - 0x210]
    rax = v3992;

    // 0x14133d4b8: sub rdi, rax
    rdi = t256;

    // 0x14133d4be: mov dl, byte ptr [rbp - 1]
    rdx = t257;

    // 0x14133d4c1: or dl, cl
    rdx = t258;

    // 0x14133d4cb: or rsi, r10
    rsi = v10508;

    // 0x14133d4ce: imul rdi, rsi
    rdi = v10485;

    // 0x14133d4d2: add rdi, rax
    rdi = t259;

    // 0x14133d4dc: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4207;

    // 0x14133d4e3: not dil
    rdi = t260;

    // 0x14133d4e6: or dil, cl
    rdi = t261;

    // 0x14133d4e9: and dl, dil
    rdx = t262;

    // 0x14133d4ec: mov rcx, qword ptr [rbp - 0x228]
    rcx = v3590;

    // 0x14133d4f3: mov rdi, qword ptr [rbp - 0x218]
    rdi = v4039;

    // 0x14133d4fa: sub rcx, rdi
    rcx = v10563;

    // 0x14133d4fd: movzx eax, dl
    rax = t263;

    // 0x14133d500: and eax, 1
    rax = t264;

    // 0x14133d503: or eax, r9d
    rax = t264;

    // 0x14133d506: imul rax, rcx
    rax = t265;

    // 0x14133d50a: add rax, rdi
    rax = v10594;

    // 0x14133d511: mov rax, r8
    rax = v10275;

    // 0x14133d516: mov r13, qword ptr [rbp - 0x220]
    r13 = v3953;

    // 0x14133d51d: or ebx, r13d
    rbx = t266;

    // 0x14133d520: lea edi, [r8 + r13]
    rdi = t267;

    // 0x14133d524: mov r14d, edi
    r14 = t267;

    // 0x14133d527: sub edi, ebx
    rdi = t268;

    // 0x14133d532: and r14d, ecx
    r14 = t269;

    // 0x14133d535: and edi, ecx
    rdi = t270;

    // 0x14133d541: mov r9, r13
    r9 = v10621;

    // 0x14133d544: shr r9, 0x19
    r9 = t271;

    // 0x14133d548: lea r15d, [r8 + r9]
    r15 = t272;

    // 0x14133d54c: or r8d, r9d
    r8 = t273;

    // 0x14133d555: seta r10b
    r10 = t274;

    // 0x14133d55e: seta bl
    rbx = t275;

    // 0x14133d561: add r15d, r10d
    r15 = t276;

    // 0x14133d564: mov r14d, r15d
    r14 = t276;

    // 0x14133d567: and r14d, ecx
    r14 = t277;

    // 0x14133d56a: sub r15d, r8d
    r15 = t278;

    // 0x14133d56d: sub r15d, ebx
    r15 = t279;

    // 0x14133d570: and ecx, r15d
    rcx = t280;

    // 0x14133d573: shl r15, 0x19
    r15 = t281;

    // 0x14133d577: or rdi, r15
    rdi = t282;

    // 0x14133d57a: shr r13, 0x32
    r13 = t283;

    // 0x14133d585: or r15d, r13d
    r15 = t284;

    // 0x14133d58e: seta r12b
    r12 = t285;

    // 0x14133d592: add r9d, r10d
    r9 = t286;

    // 0x14133d59f: sete r11b
    r11 = t287;

    // 0x14133d5a3: and r11d, r10d
    r11 = t288;

    // 0x14133d5a6: or r11d, r12d
    r11 = t289;

    // 0x14133d5af: seta r9b
    r9 = t290;

    // 0x14133d5b3: add r8d, ebx
    r8 = t291;

    // 0x14133d5b6: neg r8d
    r8 = t292;

    // 0x14133d5c3: sete r10b
    r10 = t293;

    // 0x14133d5c7: and r10d, ebx
    r10 = t294;

    // 0x14133d5ca: or r10d, r9d
    r10 = t295;

    // 0x14133d5cd: add r10d, r15d
    r10 = t296;

    // 0x14133d5d0: add eax, r13d
    rax = t297;

    // 0x14133d5d3: add eax, r11d
    rax = t298;

    // 0x14133d5d6: sub eax, r10d
    rax = t299;

    // 0x14133d5e3: and r8, rdi
    r8 = t300;

    // 0x14133d5e6: shl rax, 0x32
    rax = t301;

    // 0x14133d5ea: or r8, rax
    r8 = t302;

    // 0x14133d5ed: mov rax, qword ptr [rbp - 0xf0]
    rax = v3938;

    // 0x14133d5f4: sub rax, r8
    rax = t303;

    // 0x14133d5f7: imul rax, rsi
    rax = v11011;

    // 0x14133d5fb: add rax, r8
    rax = t304;

    // 0x14133d605: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5333;

    // 0x14133d60c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3951;

    // 0x14133d633: add rax, rcx
    rax = v11044;

    // 0x14133d644: add r8, rdi
    r8 = v11058;

    // 0x14133d64f: add rax, r8
    rax = v11084;

    // 0x14133d652: sub rdi, r8
    rdi = v11058;

    // 0x14133d655: mov r8, rdi
    r8 = v11096;

    // 0x14133d658: sub r8, rcx
    r8 = v11104;

    // 0x14133d65b: add r8, qword ptr [rbp - 0x1f0]
    r8 = v4908;

    // 0x14133d662: imul r8, qword ptr [rbp - 0xd8]
    r8 = v11114;

    // 0x14133d66a: add rax, r8
    rax = v11122;

    // 0x14133d670: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6267;

    // 0x14133d677: or r8, qword ptr [rbp - 0xc0]
    r8 = v6141;

    // 0x14133d67e: or r8, qword ptr [rbp - 0x10]
    r8 = v10438;

    // 0x14133d686: add rdi, rax
    rdi = v11126;

    // 0x14133d689: mov rax, qword ptr [rbp - 0x100]
    rax = v3966;

    // 0x14133d690: mov r8, qword ptr [rbp - 0x238]
    r8 = v4439;

    // 0x14133d697: sub rax, r8
    rax = t305;

    // 0x14133d69a: imul rax, rsi
    rax = v11174;

    // 0x14133d69e: add rax, r8
    rax = t306;

    // 0x14133d6a8: imul rsi, qword ptr [rbp - 0x260]
    rsi = v3108;

    // 0x14133d6b0: mov rax, qword ptr [rbp - 0xf8]
    rax = v4073;

    // 0x14133d6be: add rax, rsi
    rax = t307;

    // 0x14133d6c8: mov rax, qword ptr [rbp - 0x1c8]
    rax = v6841;

    // 0x14133d6e6: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v7263;

    // 0x14133d6ed: sub ecx, esi
    rcx = t308;

    // 0x14133d6ef: mov r13, qword ptr [rbp - 0x20]
    r13 = v10165;

    // 0x14133d6f3: imul ecx, r13d
    rcx = t309;

    // 0x14133d6f7: add r8d, ecx
    r8 = t310;

    // 0x14133d6fa: add r8d, 0xed636438
    r8 = t311;

    // 0x14133d708: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7283;

    // 0x14133d70f: shr ecx, 0xe
    rcx = t312;

    // 0x14133d712: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v7857;

    // 0x14133d719: mov ebx, edx
    rbx = t111;

    // 0x14133d71b: shl ebx, 8
    rbx = t313;

    // 0x14133d71e: sub ecx, r11d
    rcx = t314;

    // 0x14133d721: add ecx, ebx
    rcx = t315;

    // 0x14133d728: lea r14d, [rax + r8]
    r14 = t316;

    // 0x14133d72c: add r14d, 0x5e046a3f
    r14 = t317;

    // 0x14133d733: mov r15d, r8d
    r15 = t311;

    // 0x14133d73c: and r15d, r9d
    r15 = t318;

    // 0x14133d749: and r14d, r9d
    r14 = t319;

    // 0x14133d753: imul ecx, r13d
    rcx = t320;

    // 0x14133d75d: seta bl
    rbx = t321;

    // 0x14133d760: mov r15, qword ptr [rbp - 0x240]
    r15 = v4492;

    // 0x14133d767: mov r12, qword ptr [rbp - 0x230]
    r12 = v4751;

    // 0x14133d76e: mov rax, qword ptr [rbp - 0x200]
    rax = v5226;

    // 0x14133d779: add ecx, r11d
    rcx = t322;

    // 0x14133d77c: mov r11d, ecx
    r11 = t322;

    // 0x14133d77f: and r11d, r9d
    r11 = t323;

    // 0x14133d782: add ecx, r8d
    rcx = t322;

    // 0x14133d785: add ecx, ebx
    rcx = t324;

    // 0x14133d787: and r9d, ecx
    r9 = t325;

    // 0x14133d78a: shl ecx, 0xe
    rcx = t326;

    // 0x14133d78d: or ecx, r14d
    rcx = t327;

    // 0x14133d790: mov r14, rcx
    r14 = v11493;

    // 0x14133d79d: shr edx, 6
    rdx = t328;

    // 0x14133d7a0: sub dl, sil
    rdx = t329;

    // 0x14133d7a3: mov eax, r13d
    rax = t238;

    // 0x14133d7a6: mul dl
    rax = t330;

    // 0x14133d7a8: add al, r10b
    rax = t331;

    // 0x14133d7af: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x14133d7b6: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6815;

    // 0x14133d7c1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10462;

    // 0x14133d7cd: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10526;

    // 0x14133d7d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10598;

    // 0x14133d7e5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11023;

    // 0x14133d7fc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11186;

    // 0x14133d80b: seta dl
    rdx = t332;

    // 0x14133d80e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11219;

    // 0x14133d81d: add r8d, ebx
    r8 = t333;

    // 0x14133d827: sete sil
    rsi = t334;

    // 0x14133d82b: and bl, sil
    rbx = t335;

    // 0x14133d82e: or bl, dl
    rbx = t336;

    // 0x14133d830: add bl, al
    rbx = t337;

    // 0x14133d832: movzx eax, bl
    rax = t338;

    // 0x14133d835: shl eax, 0x1c
    rax = t339;

    // 0x14133d838: and r14d, 0xfffffff
    r14 = t340;

    // 0x14133d83f: or r14d, eax
    r14 = t341;

    // 0x14133d853: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5677;

    // 0x14133d85a: imul rdx, rcx
    rdx = v11738;

    // 0x14133d85e: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v6170;

    // 0x14133d87f: imul r10, r14
    r10 = t342;

    // 0x14133d883: mov rdi, r14
    rdi = v11729;

    // 0x14133d886: mov r14, qword ptr [rbp - 0x250]
    r14 = v4005;

    // 0x14133d88d: sub rdi, r14
    rdi = t343;

    // 0x14133d890: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5333;

    // 0x14133d89b: add r14, rdi
    r14 = v11780;

    // 0x14133d89e: sub r10, r14
    r10 = t344;

    // 0x14133d8a1: imul r10, rcx
    r10 = v11804;

    // 0x14133d8bd: add rsi, r8
    rsi = v11822;

    // 0x14133d8c0: imul rsi, rcx
    rsi = v11824;

    // 0x14133d8c4: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6141;

    // 0x14133d8df: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5970;

    // 0x14133d8e6: imul r9, rcx
    r9 = v11852;

    // 0x14133d8fe: or rbx, rcx
    rbx = v11860;

    // 0x14133d901: mov r15, qword ptr [rbp - 0x248]
    r15 = v4475;

    // 0x14133d908: sub r15, r14
    r15 = t345;

    // 0x14133d90b: add r14, r10
    r14 = t346;

    // 0x14133d90e: add rdi, r10
    rdi = v11812;

    // 0x14133d911: sub r15, r10
    r15 = t347;

    // 0x14133d914: neg rdi
    rdi = t348;

    // 0x14133d917: imul rbx, rdi
    rbx = v11929;

    // 0x14133d91b: add r14, rbx
    r14 = t349;

    // 0x14133d91e: sub r15, rbx
    r15 = t350;

    // 0x14133d921: sub rdi, rbx
    rdi = t351;

    // 0x14133d924: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6267;

    // 0x14133d92f: add r14, r15
    r14 = v11941;

    // 0x14133d932: sub rdi, r15
    rdi = v11957;

    // 0x14133d93a: add rdi, r14
    rdi = v11971;

    // 0x14133d945: add rax, rdx
    rax = v11748;

    // 0x14133d955: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6510;

    // 0x14133d960: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v6701;

    // 0x14133d96a: sub rdx, rcx
    rdx = v12036;

    // 0x14133d96d: mov rbx, rdx
    rbx = v12044;

    // 0x14133d984: add rax, rcx
    rax = v12064;

    // 0x14133d994: mov rbx, qword ptr [rbp - 0x130]
    rbx = v6672;

    // 0x14133d99f: add rcx, rdx
    rcx = v12082;

    // 0x14133d9b8: sub r8, r11
    r8 = v11866;

    // 0x14133d9cc: sub r8, rcx
    r8 = v12121;

    // 0x14133d9e0: sub r8, rdx
    r8 = v12143;

    // 0x14133d9f4: add rax, qword ptr [rbp - 0x160]
    rax = v3936;

    // 0x14133da01: add rax, r11
    rax = v12203;

    // 0x14133da04: add rax, rcx
    rax = v12211;

    // 0x14133da07: add rax, rdx
    rax = v12219;

    // 0x14133da0a: add rax, rdi
    rax = v12227;

    // 0x14133da28: pop rbp
    rbp = v2057;

    // 0x140451d96: mov rsp, r12
    rsp = v11562;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11577;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11590;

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
    rsi = v11603;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11616;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11162;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11640;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11655;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v11991;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140451da6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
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
    *(uint8_t*)0x7fff001fee77 = t359;
    *(uint8_t*)0x7fff001fee76 = t360;
    *(uint8_t*)0x7fff001fee75 = t361;
    *(uint8_t*)0x7fff001fee74 = t362;
    *(uint8_t*)0x7fff001fee73 = t363;
    *(uint8_t*)0x7fff001fee72 = t364;
    *(uint8_t*)0x7fff001fee71 = t365;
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
    *(uint8_t*)0x7fff001fee97 = t366;
    *(uint8_t*)0x7fff001fee96 = t367;
    *(uint8_t*)0x7fff001fee95 = t368;
    *(uint8_t*)0x7fff001fee94 = t369;
    *(uint8_t*)0x7fff001fee93 = t370;
    *(uint8_t*)0x7fff001fee92 = t371;
    *(uint8_t*)0x7fff001fee91 = t372;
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
    *(uint8_t*)0x7fff001feecf = t373;
    *(uint8_t*)0x7fff001feece = t374;
    *(uint8_t*)0x7fff001feecd = t375;
    *(uint8_t*)0x7fff001feecc = t376;
    *(uint8_t*)0x7fff001feecb = t377;
    *(uint8_t*)0x7fff001feeca = t378;
    *(uint8_t*)0x7fff001feec9 = t379;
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
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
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
    *(uint8_t*)0x7fff001fef2f = t387;
    *(uint8_t*)0x7fff001fef2e = t388;
    *(uint8_t*)0x7fff001fef2d = t389;
    *(uint8_t*)0x7fff001fef2c = t390;
    *(uint8_t*)0x7fff001fef2b = t391;
    *(uint8_t*)0x7fff001fef2a = t392;
    *(uint8_t*)0x7fff001fef29 = t393;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t394;
    *(uint8_t*)0x7fff001fef3e = t395;
    *(uint8_t*)0x7fff001fef3d = t396;
    *(uint8_t*)0x7fff001fef3c = t397;
    *(uint8_t*)0x7fff001fef3b = t398;
    *(uint8_t*)0x7fff001fef3a = t399;
    *(uint8_t*)0x7fff001fef39 = t400;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t401;
    *(uint8_t*)0x7fff001fef46 = t402;
    *(uint8_t*)0x7fff001fef45 = t403;
    *(uint8_t*)0x7fff001fef44 = t404;
    *(uint8_t*)0x7fff001fef43 = t405;
    *(uint8_t*)0x7fff001fef42 = t406;
    *(uint8_t*)0x7fff001fef41 = t407;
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
    *(uint8_t*)0x7fff001fef67 = t408;
    *(uint8_t*)0x7fff001fef66 = t409;
    *(uint8_t*)0x7fff001fef65 = t410;
    *(uint8_t*)0x7fff001fef64 = t411;
    *(uint8_t*)0x7fff001fef63 = t412;
    *(uint8_t*)0x7fff001fef62 = t413;
    *(uint8_t*)0x7fff001fef61 = t414;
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
    *(uint8_t*)0x7fff001fef97 = t415;
    *(uint8_t*)0x7fff001fef96 = t416;
    *(uint8_t*)0x7fff001fef95 = t417;
    *(uint8_t*)0x7fff001fef94 = t418;
    *(uint8_t*)0x7fff001fef93 = t419;
    *(uint8_t*)0x7fff001fef92 = t420;
    *(uint8_t*)0x7fff001fef91 = t421;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint8_t*)0x7fff001fef9b = t426;
    *(uint8_t*)0x7fff001fef9a = t427;
    *(uint8_t*)0x7fff001fef99 = t428;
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
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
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

    // 0x140468b83: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f7ab45: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f7ab56: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14133be22: push rbp
    *(uint8_t*)0x7fff001fee37 = t408;
    *(uint8_t*)0x7fff001fee36 = t409;
    *(uint8_t*)0x7fff001fee35 = t410;
    *(uint8_t*)0x7fff001fee34 = t411;
    *(uint8_t*)0x7fff001fee33 = t412;
    *(uint8_t*)0x7fff001fee32 = t413;
    *(uint8_t*)0x7fff001fee31 = t414;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14133be32: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t436;
    *(uint8_t*)0x7fff001fed2e = t437;
    *(uint8_t*)0x7fff001fed2d = t438;
    *(uint8_t*)0x7fff001fed2c = t439;
    *(uint8_t*)0x7fff001fed2b = t440;
    *(uint8_t*)0x7fff001fed2a = t441;
    *(uint8_t*)0x7fff001fed29 = t442;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x14133be54: mov eax, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x14133be56: and eax, esi
    *(bytes<0>*)<sym> = t444;

    // 0x14133be58: lea r8d, [rcx + 2]
    *(bytes<0>*)<sym> = t445;

    // 0x14133be5c: and r8d, esi
    *(bytes<0>*)<sym> = t446;

    // 0x14133be65: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t447;
    *(uint8_t*)0x7fff001feda6 = t448;
    *(uint8_t*)0x7fff001feda5 = t449;
    *(uint8_t*)0x7fff001feda4 = t450;
    *(uint8_t*)0x7fff001feda3 = t451;
    *(uint8_t*)0x7fff001feda2 = t452;
    *(uint8_t*)0x7fff001feda1 = t453;
    *(uint64_t*)0x7fff001feda0 = v2809;

    // 0x14133be70: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t454;
    *(uint8_t*)0x7fff001fedbe = t455;
    *(uint8_t*)0x7fff001fedbd = t456;
    *(uint8_t*)0x7fff001fedbc = t457;
    *(uint8_t*)0x7fff001fedbb = t458;
    *(uint8_t*)0x7fff001fedba = t459;
    *(uint8_t*)0x7fff001fedb9 = t460;
    *(uint64_t*)0x7fff001fedb8 = v2852;

    // 0x14133be74: mov ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x14133be76: and ecx, esi
    *(bytes<0>*)<sym> = t462;

    // 0x14133be78: cmp r8d, eax
    *(bytes<0>*)<sym> = t463;

    // 0x14133be7b: mov eax, edx
    *(bytes<0>*)<sym> = t461;

    // 0x14133be7d: adc eax, 0
    *(bytes<0>*)<sym> = t464;

    // 0x14133be82: and edx, esi
    *(bytes<0>*)<sym> = t465;

    // 0x14133be92: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t466;
    *(uint8_t*)0x7fff001fece6 = t467;
    *(uint8_t*)0x7fff001fece5 = t468;
    *(uint8_t*)0x7fff001fece4 = t469;
    *(uint8_t*)0x7fff001fece3 = t470;
    *(uint8_t*)0x7fff001fece2 = t471;
    *(uint8_t*)0x7fff001fece1 = t472;
    *(uint64_t*)0x7fff001fece0 = v2927;

    // 0x14133be99: cmp edx, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x14133be9b: adc eax, 0
    *(bytes<0>*)<sym> = t474;

    // 0x14133beb2: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t475;
    *(uint8_t*)0x7fff001fee1e = t476;
    *(uint8_t*)0x7fff001fee1d = t477;
    *(uint8_t*)0x7fff001fee1c = t478;
    *(uint8_t*)0x7fff001fee1b = t479;
    *(uint8_t*)0x7fff001fee1a = t480;
    *(uint8_t*)0x7fff001fee19 = t481;
    *(uint64_t*)0x7fff001fee18 = v2978;

    // 0x14133bec2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2e10d9378e131dfa;

    // 0x14133bec8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3013;

    // 0x14133bee0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t482;
    *(uint8_t*)0x7fff001fedfe = t483;
    *(uint8_t*)0x7fff001fedfd = t484;
    *(uint8_t*)0x7fff001fedfc = t485;
    *(uint8_t*)0x7fff001fedfb = t486;
    *(uint8_t*)0x7fff001fedfa = t487;
    *(uint8_t*)0x7fff001fedf9 = t488;
    *(uint64_t*)0x7fff001fedf8 = v3040;

    // 0x14133bef1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3057;

    // 0x14133bf10: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x7f;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x1f;
    *(uint8_t*)0x7fff001febd9 = 0xf0;
    *(uint64_t*)0x7fff001febd8 = v3085;

    // 0x14133bf1f: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = t489;
    *(uint8_t*)0x7fff001febd6 = t490;
    *(uint8_t*)0x7fff001febd5 = t491;
    *(uint8_t*)0x7fff001febd4 = t492;
    *(uint8_t*)0x7fff001febd3 = t493;
    *(uint8_t*)0x7fff001febd2 = t494;
    *(uint8_t*)0x7fff001febd1 = t495;
    *(uint64_t*)0x7fff001febd0 = v3108;

    // 0x14133bf30: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd04ad1f9db1fd169;

    // 0x14133bf33: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14133bf43: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd04ad1f9db1fd16a;

    // 0x14133bf49: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3158;

    // 0x14133bf5a: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x95;
    *(uint8_t*)0x7fff001fed86 = 0x71;
    *(uint8_t*)0x7fff001fed85 = 0xa0;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0x94;
    *(uint8_t*)0x7fff001fed82 = 0xe0;
    *(uint8_t*)0x7fff001fed81 = 0x8b;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x14133bf77: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3211;

    // 0x14133bfc8: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x14133c0a3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3545;

    // 0x14133c0bb: mov eax, edi
    *(bytes<0>*)<sym> = t496;

    // 0x14133c0c0: neg eax
    *(bytes<0>*)<sym> = t497;

    // 0x14133c0c4: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t498;

    // 0x14133c0cd: add ecx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x14133c0d1: neg edi
    *(bytes<0>*)<sym> = t500;

    // 0x14133c0d8: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t501;

    // 0x14133c0e5: and eax, esi
    *(bytes<0>*)<sym> = t502;

    // 0x14133c0e7: or eax, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x14133c0ef: mov qword ptr [rbp - 0x228], r9
    *(uint8_t*)0x7fff001fec0f = t504;
    *(uint8_t*)0x7fff001fec0e = t505;
    *(uint8_t*)0x7fff001fec0d = t506;
    *(uint8_t*)0x7fff001fec0c = t507;
    *(uint8_t*)0x7fff001fec0b = t508;
    *(uint8_t*)0x7fff001fec0a = t509;
    *(uint8_t*)0x7fff001fec09 = t510;
    *(uint64_t*)0x7fff001fec08 = v3590;

    // 0x14133c0f6: sub esi, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x14133c0fe: and esi, edi
    *(bytes<0>*)<sym> = t512;

    // 0x14133c102: cmp esi, 3
    *(bytes<0>*)<sym> = t513;

    // 0x14133c109: mov esi, edi
    *(bytes<0>*)<sym> = t514;

    // 0x14133c10b: sub esi, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x14133c10f: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t516;

    // 0x14133c118: and ecx, edi
    *(bytes<0>*)<sym> = t517;

    // 0x14133c11a: add eax, r13d
    *(bytes<0>*)<sym> = t518;

    // 0x14133c11d: sub ecx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x14133c11f: shr ecx, 0xd
    *(bytes<0>*)<sym> = t520;

    // 0x14133c122: and ecx, 1
    *(bytes<0>*)<sym> = t521;

    // 0x14133c12c: mov edi, esi
    *(bytes<0>*)<sym> = t522;

    // 0x14133c151: movzx ecx, sil
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x14133c18a: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xe0;
    *(uint8_t*)0x7fff001fecce = 0x9f;
    *(uint8_t*)0x7fff001feccd = 0x31;
    *(uint8_t*)0x7fff001feccc = 0xd;
    *(uint8_t*)0x7fff001feccb = 0x23;
    *(uint8_t*)0x7fff001fecca = 0xb;
    *(uint8_t*)0x7fff001fecc9 = 0x9a;
    *(uint64_t*)0x7fff001fecc8 = v3910;

    // 0x14133c195: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t525;
    *(uint8_t*)0x7fff001fed4e = t526;
    *(uint8_t*)0x7fff001fed4d = t527;
    *(uint8_t*)0x7fff001fed4c = t528;
    *(uint8_t*)0x7fff001fed4b = t529;
    *(uint8_t*)0x7fff001fed4a = t530;
    *(uint8_t*)0x7fff001fed49 = t531;
    *(uint64_t*)0x7fff001fed48 = v3923;

    // 0x14133c1aa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t532;
    *(uint8_t*)0x7fff001fed46 = t533;
    *(uint8_t*)0x7fff001fed45 = t534;
    *(uint8_t*)0x7fff001fed44 = t535;
    *(uint8_t*)0x7fff001fed43 = t536;
    *(uint8_t*)0x7fff001fed42 = t537;
    *(uint8_t*)0x7fff001fed41 = t538;
    *(uint64_t*)0x7fff001fed40 = v3938;

    // 0x14133c1bf: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = t539;
    *(uint8_t*)0x7fff001fec16 = t540;
    *(uint8_t*)0x7fff001fec15 = t541;
    *(uint8_t*)0x7fff001fec14 = t542;
    *(uint8_t*)0x7fff001fec13 = t543;
    *(uint8_t*)0x7fff001fec12 = t544;
    *(uint8_t*)0x7fff001fec11 = t545;
    *(uint64_t*)0x7fff001fec10 = v3953;

    // 0x14133c1cd: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t546;
    *(uint8_t*)0x7fff001fed36 = t547;
    *(uint8_t*)0x7fff001fed35 = t548;
    *(uint8_t*)0x7fff001fed34 = t549;
    *(uint8_t*)0x7fff001fed33 = t550;
    *(uint8_t*)0x7fff001fed32 = t551;
    *(uint8_t*)0x7fff001fed31 = t552;
    *(uint64_t*)0x7fff001fed30 = v3966;

    // 0x14133c1db: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = t553;
    *(uint8_t*)0x7fff001fec2e = t554;
    *(uint8_t*)0x7fff001fec2d = t555;
    *(uint8_t*)0x7fff001fec2c = t556;
    *(uint8_t*)0x7fff001fec2b = t557;
    *(uint8_t*)0x7fff001fec2a = t558;
    *(uint8_t*)0x7fff001fec29 = t559;
    *(uint64_t*)0x7fff001fec28 = v3979;

    // 0x14133c1e9: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = t560;
    *(uint8_t*)0x7fff001fec26 = t561;
    *(uint8_t*)0x7fff001fec25 = t562;
    *(uint8_t*)0x7fff001fec24 = t563;
    *(uint8_t*)0x7fff001fec23 = t564;
    *(uint8_t*)0x7fff001fec22 = t565;
    *(uint8_t*)0x7fff001fec21 = t566;
    *(uint64_t*)0x7fff001fec20 = v3992;

    // 0x14133c1f7: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = t567;
    *(uint8_t*)0x7fff001febe6 = t568;
    *(uint8_t*)0x7fff001febe5 = t569;
    *(uint8_t*)0x7fff001febe4 = t570;
    *(uint8_t*)0x7fff001febe3 = t571;
    *(uint8_t*)0x7fff001febe2 = t572;
    *(uint8_t*)0x7fff001febe1 = t573;
    *(uint64_t*)0x7fff001febe0 = v4005;

    // 0x14133c20a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4022;

    // 0x14133c21d: mov qword ptr [rbp - 0x218], r9
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4039;

    // 0x14133c22c: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001febc8 = v3900;

    // 0x14133c241: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4073;

    // 0x14133c273: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001febcf = 0xc1;
    *(uint8_t*)0x7fff001febce = 0x16;
    *(uint8_t*)0x7fff001febcd = 0x71;
    *(uint8_t*)0x7fff001febcc = 0xd6;
    *(uint8_t*)0x7fff001febcb = 0x9b;
    *(uint8_t*)0x7fff001febca = 0x73;
    *(uint8_t*)0x7fff001febc9 = 0xe5;
    *(uint64_t*)0x7fff001febc8 = v4131;

    // 0x14133c2c1: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v3936;

    // 0x14133c32c: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = t574;
    *(uint8_t*)0x7fff001fecee = t575;
    *(uint8_t*)0x7fff001feced = t576;
    *(uint8_t*)0x7fff001fecec = t577;
    *(uint8_t*)0x7fff001feceb = t578;
    *(uint8_t*)0x7fff001fecea = t579;
    *(uint8_t*)0x7fff001fece9 = t580;
    *(uint64_t*)0x7fff001fece8 = v4207;

    // 0x14133c37b: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0xc1;
    *(uint8_t*)0x7fff001febfe = 0x16;
    *(uint8_t*)0x7fff001febfd = 0x71;
    *(uint8_t*)0x7fff001febfc = 0xd6;
    *(uint8_t*)0x7fff001febfb = 0x9b;
    *(uint8_t*)0x7fff001febfa = 0x73;
    *(uint8_t*)0x7fff001febf9 = 0xe5;
    *(uint64_t*)0x7fff001febf8 = v4439;

    // 0x14133c38a: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0xc1;
    *(uint8_t*)0x7fff001fec4e = 0x16;
    *(uint8_t*)0x7fff001fec4d = 0x71;
    *(uint8_t*)0x7fff001fec4c = 0xd6;
    *(uint8_t*)0x7fff001fec4b = 0x9b;
    *(uint8_t*)0x7fff001fec4a = 0x73;
    *(uint8_t*)0x7fff001fec49 = 0xe5;
    *(uint64_t*)0x7fff001fec48 = v4456;

    // 0x14133c39c: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0xc1;
    *(uint8_t*)0x7fff001febee = 0x16;
    *(uint8_t*)0x7fff001febed = 0x71;
    *(uint8_t*)0x7fff001febec = 0xd6;
    *(uint8_t*)0x7fff001febeb = 0x9b;
    *(uint8_t*)0x7fff001febea = 0x73;
    *(uint8_t*)0x7fff001febe9 = 0xe5;
    *(uint64_t*)0x7fff001febe8 = v4475;

    // 0x14133c3ab: mov qword ptr [rbp - 0x240], r9
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x7f;
    *(uint8_t*)0x7fff001febf4 = 0xff;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1f;
    *(uint8_t*)0x7fff001febf1 = 0xf0;
    *(uint64_t*)0x7fff001febf0 = v4492;

    // 0x14133c3dd: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3951;

    // 0x14133c47b: mov qword ptr [rbp - 0x230], r11
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4751;

    // 0x14133c498: cmp rbx, r14
    *(bytes<0>*)<sym> = v4609;

    // 0x14133c49e: cmp rdi, r14
    *(bytes<0>*)<sym> = v4640;

    // 0x14133c4b8: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133c4c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133c4f6: mov qword ptr [rbp - 0x1f0], r11
    *(uint8_t*)0x7fff001fec47 = 0xb4;
    *(uint8_t*)0x7fff001fec46 = 0x73;
    *(uint8_t*)0x7fff001fec45 = 0xee;
    *(uint8_t*)0x7fff001fec44 = 0x7a;
    *(uint8_t*)0x7fff001fec43 = 0xc7;
    *(uint8_t*)0x7fff001fec42 = 0xc8;
    *(uint8_t*)0x7fff001fec41 = 0xba;
    *(uint64_t*)0x7fff001fec40 = v4908;

    // 0x14133c5f8: mov qword ptr [rbp - 0x200], r11
    *(uint8_t*)0x7fff001fec37 = 0xb4;
    *(uint8_t*)0x7fff001fec36 = 0x73;
    *(uint8_t*)0x7fff001fec35 = 0xee;
    *(uint8_t*)0x7fff001fec34 = 0x7a;
    *(uint8_t*)0x7fff001fec33 = 0xc7;
    *(uint8_t*)0x7fff001fec32 = 0xc8;
    *(uint8_t*)0x7fff001fec31 = 0xba;
    *(uint64_t*)0x7fff001fec30 = v5226;

    // 0x14133c640: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3bcf6c090a56f45;

    // 0x14133c650: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5333;

    // 0x14133c742: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133c776: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5677;

    // 0x14133c787: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0x27;
    *(uint8_t*)0x7fff001fec3e = 0xb3;
    *(uint8_t*)0x7fff001fec3d = 0x40;
    *(uint8_t*)0x7fff001fec3c = 0xa;
    *(uint8_t*)0x7fff001fec3b = 0xca;
    *(uint8_t*)0x7fff001fec3a = 0x94;
    *(uint8_t*)0x7fff001fec39 = 0xdf;
    *(uint64_t*)0x7fff001fec38 = v5708;

    // 0x14133c861: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x46;

    // 0x14133c871: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5970;

    // 0x14133c8cf: cmp r11, rax
    *(bytes<0>*)<sym> = 0xecea64c15242ba8c;

    // 0x14133c903: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6141;

    // 0x14133c914: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = 0x24;
    *(uint8_t*)0x7fff001fec56 = 0x28;
    *(uint8_t*)0x7fff001fec55 = 0x4e;
    *(uint8_t*)0x7fff001fec54 = 0xa7;
    *(uint8_t*)0x7fff001fec53 = 0x91;
    *(uint8_t*)0x7fff001fec52 = 0x79;
    *(uint8_t*)0x7fff001fec51 = 0x93;
    *(uint64_t*)0x7fff001fec50 = v6170;

    // 0x14133c95f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6267;

    // 0x14133ca39: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6510;

    // 0x14133ca8c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3634b10386af8583;

    // 0x14133cac1: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6672;

    // 0x14133cad2: mov qword ptr [rbp - 0x1d8], r13
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xce;
    *(uint8_t*)0x7fff001fec5d = 0x5c;
    *(uint8_t*)0x7fff001fec5c = 0x7b;
    *(uint8_t*)0x7fff001fec5b = 0xda;
    *(uint8_t*)0x7fff001fec5a = 0x80;
    *(uint8_t*)0x7fff001fec59 = 0xb3;
    *(uint64_t*)0x7fff001fec58 = v6701;

    // 0x14133cb24: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xf8;
    *(uint8_t*)0x7fff001fecfe = 0xdd;
    *(uint8_t*)0x7fff001fecfd = 0x44;
    *(uint8_t*)0x7fff001fecfc = 0x8d;
    *(uint8_t*)0x7fff001fecfb = 0x77;
    *(uint8_t*)0x7fff001fecfa = 0x3a;
    *(uint8_t*)0x7fff001fecf9 = 0x8e;
    *(uint64_t*)0x7fff001fecf8 = v6815;

    // 0x14133cb32: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0xdf;
    *(uint8_t*)0x7fff001fec6e = 0xe2;
    *(uint8_t*)0x7fff001fec6d = 0x16;
    *(uint8_t*)0x7fff001fec6c = 0x17;
    *(uint8_t*)0x7fff001fec6b = 0x4d;
    *(uint8_t*)0x7fff001fec6a = 0x9;
    *(uint8_t*)0x7fff001fec69 = 0xfa;
    *(uint64_t*)0x7fff001fec68 = v6841;

    // 0x14133cb62: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0xa6;
    *(uint8_t*)0x7fff001fec66 = 0xa9;
    *(uint8_t*)0x7fff001fec65 = 0x8f;
    *(uint8_t*)0x7fff001fec64 = 0x6c;
    *(uint8_t*)0x7fff001fec63 = 0xdb;
    *(uint8_t*)0x7fff001fec62 = 0xce;
    *(uint8_t*)0x7fff001fec61 = 0x88;
    *(uint64_t*)0x7fff001fec60 = v6901;

    // 0x14133cb7b: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t581;
    *(uint8_t*)0x7fff001fec86 = t582;
    *(uint8_t*)0x7fff001fec85 = t583;
    *(uint8_t*)0x7fff001fec84 = t584;
    *(uint8_t*)0x7fff001fec83 = t585;
    *(uint8_t*)0x7fff001fec82 = t586;
    *(uint8_t*)0x7fff001fec81 = t587;
    *(uint64_t*)0x7fff001fec80 = v6920;

    // 0x14133cb90: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t588;
    *(uint8_t*)0x7fff001fec8e = t589;
    *(uint8_t*)0x7fff001fec8d = t590;
    *(uint8_t*)0x7fff001fec8c = t591;
    *(uint8_t*)0x7fff001fec8b = t592;
    *(uint8_t*)0x7fff001fec8a = t593;
    *(uint8_t*)0x7fff001fec89 = t594;
    *(uint64_t*)0x7fff001fec88 = v6937;

    // 0x14133cbc7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xda;
    *(uint8_t*)0x7fff001fed16 = 0xb4;
    *(uint8_t*)0x7fff001fed15 = 0x11;
    *(uint8_t*)0x7fff001fed14 = 0xc2;
    *(uint8_t*)0x7fff001fed13 = 0x2;
    *(uint8_t*)0x7fff001fed12 = 0x7b;
    *(uint8_t*)0x7fff001fed11 = 0x7c;
    *(uint64_t*)0x7fff001fed10 = v6984;

    // 0x14133cc12: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7025;

    // 0x14133cc1b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7013;

    // 0x14133cc47: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7124;

    // 0x14133cc59: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7162;

    // 0x14133cc6a: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14133cc85: add ecx, esi
    *(bytes<0>*)<sym> = t595;

    // 0x14133cc87: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6980;

    // 0x14133cc91: and r10d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x14133cc99: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t597;
    *(uint8_t*)0x7fff001fec76 = t598;
    *(uint8_t*)0x7fff001fec75 = t599;
    *(uint8_t*)0x7fff001fec74 = t600;
    *(uint8_t*)0x7fff001fec73 = t601;
    *(uint8_t*)0x7fff001fec72 = t602;
    *(uint8_t*)0x7fff001fec71 = t603;
    *(uint64_t*)0x7fff001fec70 = v7263;

    // 0x14133cca0: and ecx, eax
    *(bytes<0>*)<sym> = t596;

    // 0x14133cca2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t604;
    *(uint8_t*)0x7fff001fed8e = t605;
    *(uint8_t*)0x7fff001fed8d = t606;
    *(uint8_t*)0x7fff001fed8c = t607;
    *(uint8_t*)0x7fff001fed8b = t608;
    *(uint8_t*)0x7fff001fed8a = t609;
    *(uint8_t*)0x7fff001fed89 = t610;
    *(uint64_t*)0x7fff001fed88 = v7283;

    // 0x14133ccb2: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7303;

    // 0x14133ccbb: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14133ccc4: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7339;

    // 0x14133ccec: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7372;

    // 0x14133ccf3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7390;

    // 0x14133ccfe: lea r11d, [rcx + rdi]
    *(bytes<0>*)<sym> = t611;

    // 0x14133cd0f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x3;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v7439;

    // 0x14133cd27: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7482;

    // 0x14133cd3f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7518;

    // 0x14133cd57: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7563;

    // 0x14133cd5e: cmp r14d, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x14133cd6c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7600;

    // 0x14133cd8b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7649;

    // 0x14133cd9e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7682;

    // 0x14133cda5: cmp dword ptr [rbp - 0x18], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133cdad: mov dword ptr [rbp - 0x18], r14d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14133cdc1: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133cdca: cmp esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t613;

    // 0x14133cdd3: add edx, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x14133cddc: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7640;

    // 0x14133cdf6: mov dword ptr [rbp - 0x48], r15d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14133cdfa: add esi, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x14133cdfc: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t616;
    *(uint8_t*)0x7fff001fec7e = t617;
    *(uint8_t*)0x7fff001fec7d = t618;
    *(uint8_t*)0x7fff001fec7c = t619;
    *(uint8_t*)0x7fff001fec7b = t620;
    *(uint8_t*)0x7fff001fec7a = t621;
    *(uint8_t*)0x7fff001fec79 = t622;
    *(uint64_t*)0x7fff001fec78 = v7857;

    // 0x14133ce0a: and eax, edi
    *(bytes<0>*)<sym> = t623;

    // 0x14133ce10: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t624;
    *(uint8_t*)0x7fff001fecae = t625;
    *(uint8_t*)0x7fff001fecad = t626;
    *(uint8_t*)0x7fff001fecac = t627;
    *(uint8_t*)0x7fff001fecab = t628;
    *(uint8_t*)0x7fff001fecaa = t629;
    *(uint8_t*)0x7fff001feca9 = t630;
    *(uint64_t*)0x7fff001feca8 = v7888;

    // 0x14133ce25: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7908;

    // 0x14133ce2c: add r11d, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x14133ce32: and esi, edi
    *(bytes<0>*)<sym> = t631;

    // 0x14133ce36: cmp dword ptr [rbp - 0x70], esi
    *(bytes<0>*)<sym> = t632;

    // 0x14133ce41: lea r15d, [r8 + rcx]
    *(bytes<0>*)<sym> = t633;

    // 0x14133ce47: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t634;

    // 0x14133ce52: and esi, r8d
    *(bytes<0>*)<sym> = t635;

    // 0x14133ce55: or esi, edi
    *(bytes<0>*)<sym> = t636;

    // 0x14133ce5e: add ecx, edx
    *(bytes<0>*)<sym> = t637;

    // 0x14133ce60: add esi, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x14133ce62: add r11d, ebx
    *(bytes<0>*)<sym> = t639;

    // 0x14133ce67: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t640;

    // 0x14133ce72: and edi, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x14133ce81: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8056;

    // 0x14133ce90: mov dword ptr [rbp - 0x10c], ebx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14133cecf: cmp r8d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x14133ced5: or ecx, edi
    *(bytes<0>*)<sym> = t643;

    // 0x14133ced7: add ecx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x14133ced9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t645;
    *(uint8_t*)0x7fff001fedc6 = t646;
    *(uint8_t*)0x7fff001fedc5 = t647;
    *(uint8_t*)0x7fff001fedc4 = t648;
    *(uint8_t*)0x7fff001fedc3 = t649;
    *(uint8_t*)0x7fff001fedc2 = t650;
    *(uint8_t*)0x7fff001fedc1 = t651;
    *(uint64_t*)0x7fff001fedc0 = v8181;

    // 0x14133cf12: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x14133cf1c: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14133cf2d: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x14133cf48: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14133cf4f: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14133cf5d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8348;

    // 0x14133cf61: shr dword ptr [rbp - 0x7c], 0xb
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x14133cf65: shr dword ptr [rbp - 0x80], 0xb
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14133cf69: shr dword ptr [rbp - 0x84], 0xb
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14133cf93: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133cfa4: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133cfbc: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133cffb: cmp ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133d004: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133d00c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133d012: mov dword ptr [rbp - 0x24], r14d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x14133d052: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t652;
    *(uint8_t*)0x7fff001fedc6 = t653;
    *(uint8_t*)0x7fff001fedc5 = t654;
    *(uint8_t*)0x7fff001fedc4 = t655;
    *(uint8_t*)0x7fff001fedc3 = t649;
    *(uint8_t*)0x7fff001fedc2 = t650;
    *(uint8_t*)0x7fff001fedc1 = t651;
    *(uint64_t*)0x7fff001fedc0 = v8761;

    // 0x14133d05d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t656;
    *(uint8_t*)0x7fff001fede6 = t657;
    *(uint8_t*)0x7fff001fede5 = t658;
    *(uint8_t*)0x7fff001fede4 = t659;
    *(uint8_t*)0x7fff001fede3 = t660;
    *(uint8_t*)0x7fff001fede2 = t661;
    *(uint8_t*)0x7fff001fede1 = t662;
    *(uint64_t*)0x7fff001fede0 = v8787;

    // 0x14133d078: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8820;

    // 0x14133d083: mov eax, esi
    *(bytes<0>*)<sym> = t663;

    // 0x14133d085: neg eax
    *(bytes<0>*)<sym> = t664;

    // 0x14133d089: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t665;

    // 0x14133d095: add edi, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x14133d099: neg eax
    *(bytes<0>*)<sym> = t667;

    // 0x14133d09f: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t668;

    // 0x14133d0aa: and ebx, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x14133d0ac: or ebx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x14133d0b1: sub edx, esi
    *(bytes<0>*)<sym> = t671;

    // 0x14133d0b6: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v8818;

    // 0x14133d0c9: sub esi, edi
    *(bytes<0>*)<sym> = t667;

    // 0x14133d0d4: and r8d, r9d
    *(bytes<0>*)<sym> = t672;

    // 0x14133d0e0: cmp ecx, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x14133d0e7: add esi, r9d
    *(bytes<0>*)<sym> = t674;

    // 0x14133d0ec: and ecx, r12d
    *(bytes<0>*)<sym> = t675;

    // 0x14133d0f2: cmp eax, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x14133d0f8: mov eax, r9d
    *(bytes<0>*)<sym> = t677;

    // 0x14133d0fb: sub eax, edi
    *(bytes<0>*)<sym> = t678;

    // 0x14133d100: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t679;

    // 0x14133d109: and r8d, r9d
    *(bytes<0>*)<sym> = t680;

    // 0x14133d10c: or r8d, r10d
    *(bytes<0>*)<sym> = t681;

    // 0x14133d116: sub edx, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x14133d11f: and eax, r12d
    *(bytes<0>*)<sym> = t683;

    // 0x14133d125: cmp ecx, eax
    *(bytes<0>*)<sym> = t684;

    // 0x14133d12e: lea eax, [r9 + rsi]
    *(bytes<0>*)<sym> = t685;

    // 0x14133d134: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t686;

    // 0x14133d13c: and ecx, r9d
    *(bytes<0>*)<sym> = t687;

    // 0x14133d142: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9153;

    // 0x14133d156: test edi, edi
    *(bytes<0>*)<sym> = 0x3ffffe;

    // 0x14133d15c: lea r15d, [rax + rsi]
    *(bytes<0>*)<sym> = t688;

    // 0x14133d160: sub r15d, r10d
    *(bytes<0>*)<sym> = t689;

    // 0x14133d166: and eax, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x14133d172: cmp r9d, eax
    *(bytes<0>*)<sym> = t691;

    // 0x14133d17d: or eax, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x14133d17f: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t693;
    *(uint8_t*)0x7fff001fedba = t694;
    *(uint8_t*)0x7fff001fedb9 = t695;
    *(uint32_t*)0x7fff001fedb8 = v9278;

    // 0x14133d187: test r9d, r9d
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x14133d1b9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9370;

    // 0x14133d207: and edx, r12d
    *(bytes<0>*)<sym> = t683;

    // 0x14133d20c: cmp eax, edx
    *(bytes<0>*)<sym> = t696;

    // 0x14133d211: add r15d, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x14133d216: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t698;

    // 0x14133d223: add esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t699;

    // 0x14133d229: sub esi, r10d
    *(bytes<0>*)<sym> = t700;

    // 0x14133d235: and eax, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x14133d237: add esi, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x14133d23e: and r12d, esi
    *(bytes<0>*)<sym> = t703;

    // 0x14133d243: cmp r11d, r12d
    *(bytes<0>*)<sym> = t704;

    // 0x14133d249: or ecx, eax
    *(bytes<0>*)<sym> = t705;

    // 0x14133d24b: add ebx, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t706;

    // 0x14133d257: add ebx, r14d
    *(bytes<0>*)<sym> = t707;

    // 0x14133d264: add r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t708;

    // 0x14133d268: add r8d, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x14133d26b: sub r8d, ebx
    *(bytes<0>*)<sym> = t710;

    // 0x14133d271: shr eax, 0x13
    *(bytes<0>*)<sym> = t711;

    // 0x14133d274: and eax, 1
    *(bytes<0>*)<sym> = t712;

    // 0x14133d286: shr r14d, 0x13
    *(bytes<0>*)<sym> = t713;

    // 0x14133d28a: and r14d, 1
    *(bytes<0>*)<sym> = t714;

    // 0x14133d3a9: movzx ecx, r9b
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x14133d3ad: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t717;
    *(uint8_t*)0x7fff001fee16 = t718;
    *(uint8_t*)0x7fff001fee15 = t719;
    *(uint8_t*)0x7fff001fee14 = t720;
    *(uint8_t*)0x7fff001fee13 = t721;
    *(uint8_t*)0x7fff001fee12 = t722;
    *(uint8_t*)0x7fff001fee11 = t723;
    *(uint64_t*)0x7fff001fee10 = v10165;

    // 0x14133d49c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10438;

    // 0x14133d4a3: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t724;
    *(uint8_t*)0x7fff001fed2e = t725;
    *(uint8_t*)0x7fff001fed2d = t726;
    *(uint8_t*)0x7fff001fed2c = t727;
    *(uint8_t*)0x7fff001fed2b = t728;
    *(uint8_t*)0x7fff001fed2a = t729;
    *(uint8_t*)0x7fff001fed29 = t730;
    *(uint64_t*)0x7fff001fed28 = v10462;

    // 0x14133d4d5: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t731;
    *(uint8_t*)0x7fff001fed4e = t732;
    *(uint8_t*)0x7fff001fed4d = t733;
    *(uint8_t*)0x7fff001fed4c = t734;
    *(uint8_t*)0x7fff001fed4b = t735;
    *(uint8_t*)0x7fff001fed4a = t736;
    *(uint8_t*)0x7fff001fed49 = t737;
    *(uint64_t*)0x7fff001fed48 = v10526;

    // 0x14133d4fd: movzx eax, dl
    *(bytes<0>*)<sym> = t738;
    *(bytes<0>*)<sym> = t739;

    // 0x14133d500: and eax, 1
    *(bytes<0>*)<sym> = t740;

    // 0x14133d50d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t741;
    *(uint8_t*)0x7fff001fee1e = t742;
    *(uint8_t*)0x7fff001fee1d = t743;
    *(uint8_t*)0x7fff001fee1c = t744;
    *(uint8_t*)0x7fff001fee1b = t745;
    *(uint8_t*)0x7fff001fee1a = t746;
    *(uint8_t*)0x7fff001fee19 = t747;
    *(uint64_t*)0x7fff001fee18 = v10598;

    // 0x14133d51d: or ebx, r13d
    *(bytes<0>*)<sym> = t748;

    // 0x14133d520: lea edi, [r8 + r13]
    *(bytes<0>*)<sym> = t749;

    // 0x14133d527: sub edi, ebx
    *(bytes<0>*)<sym> = t750;

    // 0x14133d532: and r14d, ecx
    *(bytes<0>*)<sym> = t751;

    // 0x14133d535: and edi, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x14133d548: lea r15d, [r8 + r9]
    *(bytes<0>*)<sym> = t753;

    // 0x14133d54c: or r8d, r9d
    *(bytes<0>*)<sym> = t754;

    // 0x14133d552: cmp ebx, r14d
    *(bytes<0>*)<sym> = t755;

    // 0x14133d55b: cmp edi, r14d
    *(bytes<0>*)<sym> = t756;

    // 0x14133d561: add r15d, r10d
    *(bytes<0>*)<sym> = t757;

    // 0x14133d567: and r14d, ecx
    *(bytes<0>*)<sym> = t758;

    // 0x14133d56a: sub r15d, r8d
    *(bytes<0>*)<sym> = t759;

    // 0x14133d56d: sub r15d, ebx
    *(bytes<0>*)<sym> = t760;

    // 0x14133d570: and ecx, r15d
    *(bytes<0>*)<sym> = t761;

    // 0x14133d585: or r15d, r13d
    *(bytes<0>*)<sym> = t762;

    // 0x14133d58b: cmp r11d, r14d
    *(bytes<0>*)<sym> = t763;

    // 0x14133d592: add r9d, r10d
    *(bytes<0>*)<sym> = t764;

    // 0x14133d598: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t765;

    // 0x14133d5a3: and r11d, r10d
    *(bytes<0>*)<sym> = t766;

    // 0x14133d5a6: or r11d, r12d
    *(bytes<0>*)<sym> = t767;

    // 0x14133d5ac: cmp ecx, r14d
    *(bytes<0>*)<sym> = t768;

    // 0x14133d5b3: add r8d, ebx
    *(bytes<0>*)<sym> = t769;

    // 0x14133d5b6: neg r8d
    *(bytes<0>*)<sym> = t770;

    // 0x14133d5bc: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t771;

    // 0x14133d5c7: and r10d, ebx
    *(bytes<0>*)<sym> = t772;

    // 0x14133d5ca: or r10d, r9d
    *(bytes<0>*)<sym> = t773;

    // 0x14133d5cd: add r10d, r15d
    *(bytes<0>*)<sym> = t774;

    // 0x14133d5d0: add eax, r13d
    *(bytes<0>*)<sym> = t775;

    // 0x14133d5d3: add eax, r11d
    *(bytes<0>*)<sym> = t776;

    // 0x14133d5d6: sub eax, r10d
    *(bytes<0>*)<sym> = t777;

    // 0x14133d5fe: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t778;
    *(uint8_t*)0x7fff001fed46 = t779;
    *(uint8_t*)0x7fff001fed45 = t780;
    *(uint8_t*)0x7fff001fed44 = t781;
    *(uint8_t*)0x7fff001fed43 = t782;
    *(uint8_t*)0x7fff001fed42 = t783;
    *(uint8_t*)0x7fff001fed41 = t784;
    *(uint64_t*)0x7fff001fed40 = v11023;

    // 0x14133d6a1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t785;
    *(uint8_t*)0x7fff001fed36 = t786;
    *(uint8_t*)0x7fff001fed35 = t787;
    *(uint8_t*)0x7fff001fed34 = t788;
    *(uint8_t*)0x7fff001fed33 = t789;
    *(uint8_t*)0x7fff001fed32 = t790;
    *(uint8_t*)0x7fff001fed31 = t791;
    *(uint64_t*)0x7fff001fed30 = v11186;

    // 0x14133d6c1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t792;
    *(uint8_t*)0x7fff001fed3e = t793;
    *(uint8_t*)0x7fff001fed3d = t794;
    *(uint8_t*)0x7fff001fed3c = t795;
    *(uint8_t*)0x7fff001fed3b = t796;
    *(uint8_t*)0x7fff001fed3a = t797;
    *(uint8_t*)0x7fff001fed39 = t798;
    *(uint64_t*)0x7fff001fed38 = v11219;

    // 0x14133d6ed: sub ecx, esi
    *(bytes<0>*)<sym> = t799;

    // 0x14133d6f3: imul ecx, r13d
    *(bytes<0>*)<sym> = t800;

    // 0x14133d6f7: add r8d, ecx
    *(bytes<0>*)<sym> = t801;

    // 0x14133d6fa: add r8d, 0xed636438
    *(bytes<0>*)<sym> = t802;

    // 0x14133d70f: shr ecx, 0xe
    *(bytes<0>*)<sym> = t803;

    // 0x14133d71b: shl ebx, 8
    *(bytes<0>*)<sym> = t804;

    // 0x14133d71e: sub ecx, r11d
    *(bytes<0>*)<sym> = t805;

    // 0x14133d721: add ecx, ebx
    *(bytes<0>*)<sym> = t806;

    // 0x14133d728: lea r14d, [rax + r8]
    *(bytes<0>*)<sym> = t807;

    // 0x14133d72c: add r14d, 0x5e046a3f
    *(bytes<0>*)<sym> = t808;

    // 0x14133d73c: and r15d, r9d
    *(bytes<0>*)<sym> = t809;

    // 0x14133d749: and r14d, r9d
    *(bytes<0>*)<sym> = t810;

    // 0x14133d753: imul ecx, r13d
    *(bytes<0>*)<sym> = t811;

    // 0x14133d759: cmp r15w, r14w
    *(bytes<0>*)<sym> = t812;

    // 0x14133d775: mov qword ptr [r12 + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v11427;

    // 0x14133d779: add ecx, r11d
    *(bytes<0>*)<sym> = t813;

    // 0x14133d77f: and r11d, r9d
    *(bytes<0>*)<sym> = t814;

    // 0x14133d785: add ecx, ebx
    *(bytes<0>*)<sym> = t815;

    // 0x14133d787: and r9d, ecx
    *(bytes<0>*)<sym> = t816;

    // 0x14133d78a: shl ecx, 0xe
    *(bytes<0>*)<sym> = t817;

    // 0x14133d78d: or ecx, r14d
    *(bytes<0>*)<sym> = t818;

    // 0x14133d79d: shr edx, 6
    *(bytes<0>*)<sym> = t819;

    // 0x14133d7ab: cmp r11w, r9w
    *(bytes<0>*)<sym> = t820;

    // 0x14133d7bd: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xf8;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0x44;
    *(uint8_t*)0x7fff001fee44 = 0x8d;
    *(uint8_t*)0x7fff001fee43 = 0x77;
    *(uint8_t*)0x7fff001fee42 = 0x3a;
    *(uint8_t*)0x7fff001fee41 = 0x8e;
    *(uint64_t*)0x7fff001fee40 = v11564;

    // 0x14133d7c8: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t821;
    *(uint8_t*)0x7fff001fee4e = t822;
    *(uint8_t*)0x7fff001fee4d = t823;
    *(uint8_t*)0x7fff001fee4c = t824;
    *(uint8_t*)0x7fff001fee4b = t825;
    *(uint8_t*)0x7fff001fee4a = t826;
    *(uint8_t*)0x7fff001fee49 = t827;
    *(uint64_t*)0x7fff001fee48 = v11577;

    // 0x14133d7d4: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t828;
    *(uint8_t*)0x7fff001fee76 = t829;
    *(uint8_t*)0x7fff001fee75 = t830;
    *(uint8_t*)0x7fff001fee74 = t831;
    *(uint8_t*)0x7fff001fee73 = t832;
    *(uint8_t*)0x7fff001fee72 = t833;
    *(uint8_t*)0x7fff001fee71 = t834;
    *(uint64_t*)0x7fff001fee70 = v11590;

    // 0x14133d7dd: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t835;
    *(uint8_t*)0x7fff001feece = t836;
    *(uint8_t*)0x7fff001feecd = t837;
    *(uint8_t*)0x7fff001feecc = t838;
    *(uint8_t*)0x7fff001feecb = t839;
    *(uint8_t*)0x7fff001feeca = t840;
    *(uint8_t*)0x7fff001feec9 = t841;
    *(uint64_t*)0x7fff001feec8 = v11603;

    // 0x14133d7ec: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t842;
    *(uint8_t*)0x7fff001fef2e = t843;
    *(uint8_t*)0x7fff001fef2d = t844;
    *(uint8_t*)0x7fff001fef2c = t845;
    *(uint8_t*)0x7fff001fef2b = t846;
    *(uint8_t*)0x7fff001fef2a = t847;
    *(uint8_t*)0x7fff001fef29 = t848;
    *(uint64_t*)0x7fff001fef28 = v11616;

    // 0x14133d7f4: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v11162;

    // 0x14133d803: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t849;
    *(uint8_t*)0x7fff001fef46 = t850;
    *(uint8_t*)0x7fff001fef45 = t851;
    *(uint8_t*)0x7fff001fef44 = t852;
    *(uint8_t*)0x7fff001fef43 = t853;
    *(uint8_t*)0x7fff001fef42 = t854;
    *(uint8_t*)0x7fff001fef41 = t855;
    *(uint64_t*)0x7fff001fef40 = v11640;

    // 0x14133d815: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t856;
    *(uint8_t*)0x7fff001fef66 = t857;
    *(uint8_t*)0x7fff001fef65 = t858;
    *(uint8_t*)0x7fff001fef64 = t859;
    *(uint8_t*)0x7fff001fef63 = t860;
    *(uint8_t*)0x7fff001fef62 = t861;
    *(uint8_t*)0x7fff001fef61 = t862;
    *(uint64_t*)0x7fff001fef60 = v11655;

    // 0x14133d81d: add r8d, ebx
    *(bytes<0>*)<sym> = t863;

    // 0x14133d820: test r8d, 0x3fff
    *(bytes<0>*)<sym> = t864;

    // 0x14133d832: movzx eax, bl
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x14133d835: shl eax, 0x1c
    *(bytes<0>*)<sym> = t867;

    // 0x14133d838: and r14d, 0xfffffff
    *(bytes<0>*)<sym> = t868;

    // 0x14133d83f: or r14d, eax
    *(bytes<0>*)<sym> = t869;

    // 0x14133d93d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t870;
    *(uint8_t*)0x7fff001fefb6 = t871;
    *(uint8_t*)0x7fff001fefb5 = t872;
    *(uint8_t*)0x7fff001fefb4 = t873;
    *(uint8_t*)0x7fff001fefb3 = t874;
    *(uint8_t*)0x7fff001fefb2 = t875;
    *(uint8_t*)0x7fff001fefb1 = t876;
    *(uint64_t*)0x7fff001fefb0 = v11991;

    // 0x14133d9a2: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfa;
    *(uint8_t*)0x7fff001fefde = 0x5e;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0x5b;
    *(uint8_t*)0x7fff001fefdb = 0xf6;
    *(uint8_t*)0x7fff001fefda = 0xd4;
    *(uint8_t*)0x7fff001fefd9 = 0x23;
    *(uint64_t*)0x7fff001fefd8 = v12096;

    // 0x140451d99: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x140451d9e;

    // 0x140451da6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x140451daa;

    // 0xb473ee7ac7c8cb93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x13;
```
