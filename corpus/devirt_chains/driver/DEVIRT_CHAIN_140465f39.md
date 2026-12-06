# Devirtualized pseudocode — chain driver_140465f39

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140465f39` |
| seed | `0xd4c2b7299ecc84b5` |
| insns_emulated | `4000` |
| expected_insns | `1627` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1557 |
| raw mem_writes | 6158 |
| stmts after lifting | 3247 |
| constant-only writes before fold | 1547 |
| constant-only writes after fold  | 1547 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 969 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000401
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257d8
```

## CSE common sub-expressions

```
    t1 = (v2913 + v2055)
    t2 = (v2966 ^ v2964)
    t3 = (v2968 * v2964)
    t4 = (v2979 >> 0x3c)
    t5 = (v2988 >> 0x20)
    t6 = (v2990 >> (zext<64>(extract<7:0>(v2981)) & 0x3f))
    t7 = (v3017 ^ v3015)
    t8 = (v3019 * v3015)
    t9 = (v3030 >> 0x3c)
   t10 = (v3039 >> 0x20)
   t11 = (v3041 >> (zext<64>(extract<7:0>(v3032)) & 0x3f))
   t12 = (v2997 ^ v2975)
   t13 = (v3055 * v2964)
   t14 = (v3048 ^ v3026)
   t15 = (v3066 * v3015)
   t16 = (v3062 ^ v3073)
   t17 = (v3084 ^ v3077)
   t18 = (v3106 ^ v3093)
   t19 = (v3108 * v3093)
   t20 = (v3119 >> 0x3c)
   t21 = (v3128 >> 0x20)
   t22 = (v3130 >> (zext<64>(extract<7:0>(v3121)) & 0x3f))
   t23 = (v3137 ^ v3115)
   t24 = (v3144 * v3093)
   t25 = (v3151 ^ v3073)
   t26 = (v3162 ^ v3155)
   t27 = (v3164 | v3086)
   t28 = concat(0x0, ((v3187 == 1) ? 0x1 : 0x0))
   t29 = (v3204 ^ v3202)
   t30 = (v3206 * v3202)
   t31 = (v3217 >> 0x3c)
   t32 = (v3226 >> 0x20)
   t33 = (v3228 >> (zext<64>(extract<7:0>(v3219)) & 0x3f))
   t34 = (v3235 ^ v3213)
   t35 = (v3242 * v3202)
   t36 = (v3249 ^ v3073)
   t37 = (v3260 ^ v3253)
   t38 = concat(0x0, ((v3274 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3289)
   t40 = (v2956 * v3290)
   t41 = (v3332 - v3297)
   t42 = (v3353 - v3297)
   t43 = (v3297 + v3322)
   t44 = (v3408 + v3400)
   t45 = (v3439 * v3290)
   t46 = (v3322 + v3447)
   t47 = (v3334 - v3447)
   t48 = (v3812 ^ v3810)
   t49 = (v3814 * v3810)
   t50 = (v3825 >> 0x3c)
   t51 = (v3834 >> 0x20)
   t52 = (v3836 >> (zext<64>(extract<7:0>(v3827)) & 0x3f))
   t53 = (v3843 ^ v3821)
   t54 = (v3850 * v3810)
   t55 = (v3857 ^ v3073)
   t56 = (v4077 + v3868)
   t57 = (v4079 * v4210)
   t58 = (v4508 - v4484)
   t59 = (v4604 - v4611)
   t60 = (v4627 + v4619)
   t61 = (v4653 ^ v4649)
   t62 = (v4655 * v4649)
   t63 = (v4666 >> 0x3c)
   t64 = (v4675 >> 0x20)
   t65 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t66 = (v4693 ^ v4691)
   t67 = (v4697 * v4691)
   t68 = (v4708 >> 0x3c)
   t69 = (v4717 >> 0x20)
   t70 = (v4719 >> (zext<64>(extract<7:0>(v4710)) & 0x3f))
   t71 = (v4684 ^ v4662)
   t72 = (v4733 * v4649)
   t73 = (v4726 ^ v4704)
   t74 = (v4744 * v4691)
   t75 = (v4751 ^ v4740)
   t76 = (v4762 ^ v4755)
   t77 = (v4773 ^ v4771)
   t78 = (v4775 * v4771)
   t79 = (v4786 >> 0x3c)
   t80 = (v4795 >> 0x20)
   t81 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
   t82 = (v4804 ^ v4782)
   t83 = (v4811 * v4771)
   t84 = (v4818 ^ v4740)
   t85 = (v4829 ^ v4822)
   t86 = (v4858 - v4641)
   t87 = (v4831 | v4764)
   t88 = concat(0xbc82c2, ((v4890 == 1) ? 0x1 : 0x0))
   t89 = (v4896 ^ v4894)
   t90 = (v4900 * v4894)
   t91 = (v4911 >> 0x3c)
   t92 = (v4920 >> 0x20)
   t93 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t94 = (v4929 ^ v4907)
   t95 = (v4936 * v4894)
   t96 = (v4943 ^ v4740)
   t97 = concat(0x0, ((v4969 == 1) ? 0x1 : 0x0))
   t98 = (v4986 ^ v4984)
   t99 = (v4988 * v4984)
  t100 = (v4999 >> 0x3c)
  t101 = (v5008 >> 0x20)
  t102 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
  t103 = (v5017 ^ v4995)
  t104 = (v5024 * v4984)
  t105 = (v5031 ^ v4740)
  t106 = (v5035 - v4641)
  t107 = (v5071 * v5073)
  t108 = (v5081 ^ v5079)
  t109 = (v5083 * v5079)
  t110 = (v5094 >> 0x3c)
  t111 = (v5103 >> 0x20)
  t112 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
  t113 = (v5119 + v5061)
  t114 = (v5112 ^ v5090)
  t115 = (v5129 * v5079)
  t116 = (v5142 ^ v5140)
  t117 = (v5144 * v5140)
  t118 = (v5155 >> 0x3c)
  t119 = (v5164 >> 0x20)
  t120 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
  t121 = (v5173 ^ v5151)
  t122 = (v5180 * v5140)
  t123 = (v5187 ^ v5136)
  t124 = (v5200 ^ v5198)
  t125 = (v5202 * v5198)
  t126 = (v5213 >> 0x3c)
  t127 = (v5222 >> 0x20)
  t128 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
  t129 = (v5238 ^ v5191)
  t130 = (v5231 ^ v5209)
  t131 = (v5247 * v5198)
  t132 = (v5254 ^ v5136)
  t133 = (v5265 ^ v5258)
  t134 = (v5267 | v5240)
  t135 = (v5283 ^ v5281)
  t136 = (v5285 * v5281)
  t137 = (v5296 >> 0x3c)
  t138 = (v5305 >> 0x20)
  t139 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
  t140 = (v5314 ^ v5292)
  t141 = (v5321 * v5281)
  t142 = (v5328 ^ v5136)
  t143 = (v5339 ^ v5332)
  t144 = -(v5367)
  t145 = (v5341 | v5274)
  t146 = concat(0x0, ((v5388 == 1) ? 0x1 : 0x0))
  t147 = (v5075 ^ v5401)
  t148 = (v5403 * v5401)
  t149 = (v5414 >> 0x3c)
  t150 = (v5423 >> 0x20)
  t151 = (v5425 >> (zext<64>(extract<7:0>(v5416)) & 0x3f))
  t152 = (v5432 ^ v5410)
  t153 = (v5439 * v5401)
  t154 = (v5446 ^ v5136)
  t155 = (v5468 - v4641)
  t156 = (v5502 + v5494)
  t157 = (v4641 + v3564)
  t158 = (v5536 + v5528)
  t159 = (v5569 - v5073)
  t160 = (v5073 * v5620)
  t161 = (v5681 * v5683)
  t162 = (v5718 ^ v5714)
  t163 = (v5720 * v5714)
  t164 = (v5731 >> 0x3c)
  t165 = (v5740 >> 0x20)
  t166 = (v5742 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
  t167 = (v5749 ^ v5727)
  t168 = (v5716 ^ v5763)
  t169 = (v5765 * v5763)
  t170 = (v5776 >> 0x3c)
  t171 = (v5785 >> 0x20)
  t172 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
  t173 = (v5756 * v5714)
  t174 = (v5794 ^ v5772)
  t175 = (v5805 * v5763)
  t176 = (v5812 ^ v5801)
  t177 = (v5823 ^ v5816)
  t178 = (v5832 * v5825)
  t179 = (v5848 + v5834)
  t180 = (v5856 * v4203)
  t181 = (v5872 - v5864)
  t182 = (v5876 + v5868)
  t183 = (v5909 - v5864)
  t184 = (v5968 + v5960)
  t185 = (v5864 + v5980)
  t186 = (v6020 + v5978)
  t187 = (v6057 - v6050)
  t188 = (v6067 + v6059)
  t189 = (v6102 | v3182)
  t190 = concat(0x0, ((v6109 == 0) ? 0x1 : 0x0))
  t191 = zext<?>(v6125)
  t192 = (v6155 * v6069)
  t193 = (v6168 + v6162)
  t194 = (v6211 * v6213)
  t195 = (v6204 * v6219)
  t196 = (v6215 - v6231)
  t197 = (v6249 - v6231)
  t198 = (v6272 + v6264)
  t199 = (v6219 - v6290)
  t200 = (v6425 - v6395)
  t201 = (v6440 + v6432)
  t202 = (v6499 - v6492)
  t203 = (v6509 + v6501)
  t204 = (v6521 + v6567)
  t205 = (v6600 * v6596)
  t206 = (v6606 * v6598)
  t207 = (v6598 * v6617)
  t208 = (v6623 * v4203)
  t209 = (v6619 + v6631)
  t210 = (v6613 - v6631)
  t211 = (v6602 - v6631)
  t212 = (v7155 + v7149)
  t213 = (v7261 - v7263)
  t214 = (v7277 * v7263)
  t215 = (v7328 + v3861)
  t216 = (v7336 * v7344)
  t217 = (v7326 - v7346)
  t218 = (v7368 + v7360)
  t219 = (v7360 + v5035)
  t220 = (v7400 + v7392)
  t221 = -(v7432)
  t222 = (v7456 + v7448)
  t223 = (v7474 + v7466)
  t224 = (v7507 + v5450)
  t225 = (v7540 * v7344)
  t226 = (v7546 * v7344)
  t227 = (v7552 + v7548)
  t228 = (v7574 + v7566)
  t229 = (v7596 + v7588)
  t230 = (v7618 + v7610)
  t231 = (v7542 + v3629)
  t232 = (v7692 + v7684)
  t233 = (v7694 + v6986)
  t234 = (v7762 & v7760)
  t235 = (v7771 * v7745)
  t236 = (v7758 + v7773)
  t237 = (v7777 & v7760)
  t238 = (v7758 >> 0x26)
  t239 = (v7773 >> 0x26)
  t240 = zext<?>(v7808)
  t241 = (v7809 << 0x26)
  t242 = (v7819 | v7779)
  t243 = concat(extract<63:8>(v6986), 0x0)
  t244 = (v7899 ^ v7897)
  t245 = (v7901 * v7897)
  t246 = (v7912 >> 0x3c)
  t247 = (v7921 >> 0x20)
  t248 = (v7923 >> (zext<64>(extract<7:0>(v7914)) & 0x3f))
  t249 = (v7930 ^ v7908)
  t250 = (v7937 * v7897)
  t251 = (v7950 ^ v7948)
  t252 = (v7952 * v7948)
  t253 = (v7963 >> 0x3c)
  t254 = (v7972 >> 0x20)
  t255 = (v7974 >> (zext<64>(extract<7:0>(v7965)) & 0x3f))
  t256 = (v7981 ^ v7959)
  t257 = (v7988 * v7948)
  t258 = (v7944 ^ v7995)
  t259 = (v8008 ^ v8006)
  t260 = (v8010 * v8006)
  t261 = (v8021 >> 0x3c)
  t262 = (v8030 >> 0x20)
  t263 = (v8032 >> (zext<64>(extract<7:0>(v8023)) & 0x3f))
  t264 = (v8046 + v7999)
  t265 = (v8039 ^ v8017)
  t266 = (v8056 * v8006)
  t267 = (v8063 ^ v7995)
  t268 = (v8076 ^ v8074)
  t269 = (v8078 * v8074)
  t270 = (v8089 >> 0x3c)
  t271 = (v8098 >> 0x20)
  t272 = (v8100 >> (zext<64>(extract<7:0>(v8091)) & 0x3f))
  t273 = (v8114 ^ v8067)
  t274 = (v8107 ^ v8085)
  t275 = (v8123 * v8074)
  t276 = (v8130 ^ v7995)
  t277 = (v8141 ^ v8134)
  t278 = (v8159 - v7826)
  t279 = (v8143 | v8116)
  t280 = concat(0x0, ((v8215 == 1) ? 0x1 : 0x0))
  t281 = (v7879 ^ v8219)
  t282 = (v8221 * v8219)
  t283 = (v8232 >> 0x3c)
  t284 = (v8241 >> 0x20)
  t285 = (v8243 >> (zext<64>(extract<7:0>(v8234)) & 0x3f))
  t286 = (v8250 ^ v8228)
  t287 = (v8257 * v8219)
  t288 = (v8264 ^ v7995)
  t289 = concat(0x0, ((v8283 == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v8289)
  t291 = (v8290 * v8048)
  t292 = (v8505 + v8301)
  t293 = (v8539 * v8526)
  t294 = (v8541 + v7012)
  t295 = (v8790 - v8792)
  t296 = (v8794 + 0xb83a1)
  t297 = (v9129 - v8792)
  t298 = (v9155 - v8810)
  t299 = (v9207 + v9157)
  t300 = concat(extract<63:8>(v9209), 0x1)
  t301 = (v8792 + v8810)
  t302 = (v9419 - v9411)
  t303 = (v9635 - v9411)
  t304 = (v9642 - v9442)
  t305 = (v9658 + v9650)
  t306 = (v9672 ^ v9668)
  t307 = (v9674 * v9668)
  t308 = (v9685 >> 0x3c)
  t309 = (v9694 >> 0x20)
  t310 = (v9696 >> (zext<64>(extract<7:0>(v9687)) & 0x3f))
  t311 = (v9714 + v9411)
  t312 = (v9735 - v9727)
  t313 = (v9703 ^ v9681)
  t314 = (v9745 * v9668)
  t315 = (v9758 ^ v9756)
  t316 = (v9760 * v9756)
  t317 = (v9771 >> 0x3c)
  t318 = (v9780 >> 0x20)
  t319 = (v9782 >> (zext<64>(extract<7:0>(v9773)) & 0x3f))
  t320 = (v9789 ^ v9767)
  t321 = (v9796 * v9756)
  t322 = (v9752 ^ v9803)
  t323 = (v9814 ^ v9807)
  t324 = (v9825 ^ v9823)
  t325 = (v9827 * v9823)
  t326 = (v9838 >> 0x3c)
  t327 = (v9847 >> 0x20)
  t328 = (v9849 >> (zext<64>(extract<7:0>(v9840)) & 0x3f))
  t329 = (v9856 ^ v9834)
  t330 = (v9863 * v9823)
  t331 = (v9870 ^ v9803)
  t332 = (v9883 ^ v9881)
  t333 = (v9885 * v9881)
  t334 = (v9896 >> 0x3c)
  t335 = (v9905 >> 0x20)
  t336 = (v9907 >> (zext<64>(extract<7:0>(v9898)) & 0x3f))
  t337 = (v9921 ^ v9874)
  t338 = (v9923 | v9816)
  t339 = (v9914 ^ v9892)
  t340 = (v9937 * v9881)
  t341 = (v9944 ^ v9803)
  t342 = (v9955 ^ v9948)
  t343 = (v9957 | v9930)
  t344 = concat(0x0, ((v9993 == 1) ? 0x1 : 0x0))
  t345 = (v9670 ^ v10006)
  t346 = (v10008 * v10006)
  t347 = (v10019 >> 0x3c)
  t348 = (v10028 >> 0x20)
  t349 = (v10030 >> (zext<64>(extract<7:0>(v10021)) & 0x3f))
  t350 = (v10037 ^ v10015)
  t351 = (v10044 * v10006)
  t352 = (v10051 ^ v9803)
  t353 = (v10055 - v9411)
  t354 = (v10062 - v9442)
  t355 = (v10094 + v10086)
  t356 = (v8810 + v8507)
  t357 = (v10112 + v9714)
  t358 = (v10136 + v10128)
  t359 = concat(extract<63:8>(v10086), 0x0)
  t360 = (v10266 * v10268)
  t361 = (v10376 * v7745)
  t362 = (v10457 & v10459)
  t363 = (v10447 & v10459)
  t364 = (v10436 >> 0x26)
  t365 = zext<?>(v10491)
  t366 = zext<?>(v10507)
  t367 = zext<?>(v10531)
  t368 = (v10532 << 0x26)
  t369 = (v10554 - v10547)
  t370 = (v10589 - v10587)
  t371 = (v10622 - v8297)
  t372 = (v10638 - v10634)
  t373 = (v10648 + v10640)
  t374 = (v10673 * v10268)
  t375 = (v10689 * v10687)
  t376 = (v10691 + v10677)
  t377 = (v10683 * v10671)
  t378 = (v10766 * v10675)
  t379 = (v10768 + v10762)
  t380 = (v10675 * v10784)
  t381 = (v10786 + v10762)
  t382 = (v10695 + v10780)
  t383 = (v10790 - v10780)
  t384 = (v10634 + v8507)
  t385 = (v10882 + v10874)
  t386 = (v10967 + v10150)
  t387 = (v11151 * v11149)
  t388 = (v11157 >> 0x20)
  t389 = (v11166 >> 0x3c)
  t390 = (v11159 >> (zext<64>(extract<7:0>(v11168)) & 0x3f))
  t391 = (v11175 ^ v11153)
  t392 = (v11184 * v11149)
  t393 = (v11191 ^ v11145)
  t394 = (v11216 * v11195)
  t395 = -(v11218)
  t396 = (v11234 * v11195)
  t397 = (v11240 ^ v11145)
  t398 = (v11242 ^ v11236)
  t399 = (v11256 * v11195)
  t400 = (v11262 - v11258)
  t401 = extract<63:56>(v2048)
  t402 = extract<55:48>(v2048)
  t403 = extract<47:40>(v2048)
  t404 = extract<39:32>(v2048)
  t405 = extract<31:24>(v2048)
  t406 = extract<23:16>(v2048)
  t407 = extract<15:8>(v2048)
  t408 = extract<63:56>(v2050)
  t409 = extract<55:48>(v2050)
  t410 = extract<47:40>(v2050)
  t411 = extract<39:32>(v2050)
  t412 = extract<31:24>(v2050)
  t413 = extract<23:16>(v2050)
  t414 = extract<15:8>(v2050)
  t415 = extract<63:56>(v2054)
  t416 = extract<55:48>(v2054)
  t417 = extract<47:40>(v2054)
  t418 = extract<39:32>(v2054)
  t419 = extract<31:24>(v2054)
  t420 = extract<23:16>(v2054)
  t421 = extract<15:8>(v2054)
  t422 = extract<63:56>(v2058)
  t423 = extract<55:48>(v2058)
  t424 = extract<47:40>(v2058)
  t425 = extract<39:32>(v2058)
  t426 = extract<31:24>(v2058)
  t427 = extract<23:16>(v2058)
  t428 = extract<15:8>(v2058)
  t429 = extract<63:56>(v2056)
  t430 = extract<55:48>(v2056)
  t431 = extract<47:40>(v2056)
  t432 = extract<39:32>(v2056)
  t433 = extract<31:24>(v2056)
  t434 = extract<23:16>(v2056)
  t435 = extract<15:8>(v2056)
  t436 = extract<63:56>(v2051)
  t437 = extract<55:48>(v2051)
  t438 = extract<47:40>(v2051)
  t439 = extract<39:32>(v2051)
  t440 = extract<31:24>(v2051)
  t441 = extract<23:16>(v2051)
  t442 = extract<15:8>(v2051)
  t443 = extract<63:56>(v2053)
  t444 = extract<55:48>(v2053)
  t445 = extract<47:40>(v2053)
  t446 = extract<39:32>(v2053)
  t447 = extract<31:24>(v2053)
  t448 = extract<23:16>(v2053)
  t449 = extract<15:8>(v2053)
  t450 = extract<63:56>(v2055)
  t451 = extract<55:48>(v2055)
  t452 = extract<47:40>(v2055)
  t453 = extract<39:32>(v2055)
  t454 = extract<31:24>(v2055)
  t455 = extract<23:16>(v2055)
  t456 = extract<15:8>(v2055)
  t457 = extract<63:56>(v2057)
  t458 = extract<55:48>(v2057)
  t459 = extract<47:40>(v2057)
  t460 = extract<39:32>(v2057)
  t461 = extract<31:24>(v2057)
  t462 = extract<23:16>(v2057)
  t463 = extract<15:8>(v2057)
  t464 = extract<63:56>(v2403)
  t465 = extract<55:48>(v2403)
  t466 = extract<47:40>(v2403)
  t467 = extract<39:32>(v2403)
  t468 = extract<31:24>(v2403)
  t469 = extract<23:16>(v2403)
  t470 = extract<15:8>(v2403)
  t471 = extract<63:56>(v2059)
  t472 = extract<55:48>(v2059)
  t473 = extract<47:40>(v2059)
  t474 = extract<39:32>(v2059)
  t475 = extract<31:24>(v2059)
  t476 = extract<23:16>(v2059)
  t477 = extract<15:8>(v2059)
  t478 = extract<63:56>(v2049)
  t479 = extract<55:48>(v2049)
  t480 = extract<47:40>(v2049)
  t481 = extract<39:32>(v2049)
  t482 = extract<31:24>(v2049)
  t483 = extract<23:16>(v2049)
  t484 = extract<15:8>(v2049)
  t485 = extract<63:56>(v2917)
  t486 = extract<55:48>(v2917)
  t487 = extract<47:40>(v2917)
  t488 = extract<39:32>(v2917)
  t489 = extract<31:24>(v2917)
  t490 = extract<23:16>(v2917)
  t491 = extract<15:8>(v2917)
  t492 = extract<63:56>(v3182)
  t493 = extract<55:48>(v3182)
  t494 = extract<47:40>(v3182)
  t495 = extract<39:32>(v3182)
  t496 = extract<31:24>(v3182)
  t497 = extract<23:16>(v3182)
  t498 = extract<15:8>(v3182)
  t499 = extract<63:56>(v3269)
  t500 = extract<55:48>(v3269)
  t501 = extract<47:40>(v3269)
  t502 = extract<39:32>(v3269)
  t503 = extract<31:24>(v3269)
  t504 = extract<23:16>(v3269)
  t505 = extract<15:8>(v3269)
  t506 = (extract<31:0>(v3287) & extract<31:0>(v3200))
  t507 = extract<63:56>(v3381)
  t508 = extract<55:48>(v3381)
  t509 = extract<47:40>(v3381)
  t510 = extract<39:32>(v3381)
  t511 = extract<31:24>(v3381)
  t512 = extract<23:16>(v3381)
  t513 = extract<15:8>(v3381)
  t514 = extract<63:56>(v3451)
  t515 = extract<55:48>(v3451)
  t516 = extract<47:40>(v3451)
  t517 = extract<39:32>(v3451)
  t518 = extract<31:24>(v3451)
  t519 = extract<23:16>(v3451)
  t520 = extract<15:8>(v3451)
  t521 = extract<63:56>(v3577)
  t522 = extract<55:48>(v3577)
  t523 = extract<47:40>(v3577)
  t524 = extract<39:32>(v3577)
  t525 = extract<31:24>(v3577)
  t526 = extract<23:16>(v3577)
  t527 = extract<15:8>(v3577)
  t528 = extract<63:56>(v3590)
  t529 = extract<55:48>(v3590)
  t530 = extract<47:40>(v3590)
  t531 = extract<39:32>(v3590)
  t532 = extract<31:24>(v3590)
  t533 = extract<23:16>(v3590)
  t534 = extract<15:8>(v3590)
  t535 = extract<63:56>(v3603)
  t536 = extract<55:48>(v3603)
  t537 = extract<47:40>(v3603)
  t538 = extract<39:32>(v3603)
  t539 = extract<31:24>(v3603)
  t540 = extract<23:16>(v3603)
  t541 = extract<15:8>(v3603)
  t542 = extract<63:56>(v3616)
  t543 = extract<55:48>(v3616)
  t544 = extract<47:40>(v3616)
  t545 = extract<39:32>(v3616)
  t546 = extract<31:24>(v3616)
  t547 = extract<23:16>(v3616)
  t548 = extract<15:8>(v3616)
  t549 = extract<63:56>(v3644)
  t550 = extract<55:48>(v3644)
  t551 = extract<47:40>(v3644)
  t552 = extract<39:32>(v3644)
  t553 = extract<31:24>(v3644)
  t554 = extract<23:16>(v3644)
  t555 = extract<15:8>(v3644)
  t556 = extract<63:56>(v3657)
  t557 = extract<55:48>(v3657)
  t558 = extract<47:40>(v3657)
  t559 = extract<39:32>(v3657)
  t560 = extract<31:24>(v3657)
  t561 = extract<23:16>(v3657)
  t562 = extract<15:8>(v3657)
  t563 = extract<63:56>(v3670)
  t564 = extract<55:48>(v3670)
  t565 = extract<47:40>(v3670)
  t566 = extract<39:32>(v3670)
  t567 = extract<31:24>(v3670)
  t568 = extract<23:16>(v3670)
  t569 = extract<15:8>(v3670)
  t570 = extract<63:56>(v3683)
  t571 = extract<55:48>(v3683)
  t572 = extract<47:40>(v3683)
  t573 = extract<39:32>(v3683)
  t574 = extract<31:24>(v3683)
  t575 = extract<23:16>(v3683)
  t576 = extract<15:8>(v3683)
  t577 = extract<63:56>(v3696)
  t578 = extract<55:48>(v3696)
  t579 = extract<47:40>(v3696)
  t580 = extract<39:32>(v3696)
  t581 = extract<31:24>(v3696)
  t582 = extract<23:16>(v3696)
  t583 = extract<15:8>(v3696)
  t584 = extract<63:56>(v3861)
  t585 = extract<55:48>(v3861)
  t586 = extract<47:40>(v3861)
  t587 = extract<39:32>(v3861)
  t588 = extract<31:24>(v3861)
  t589 = extract<23:16>(v3861)
  t590 = extract<15:8>(v3861)
  t591 = extract<63:56>(v4203)
  t592 = extract<55:48>(v4203)
  t593 = extract<47:40>(v4203)
  t594 = extract<39:32>(v4203)
  t595 = extract<31:24>(v3289)
  t596 = extract<23:16>(v3289)
  t597 = extract<15:8>(v3289)
  t598 = (v4954 - v4961)
  t599 = extract<63:56>(v5035)
  t600 = extract<55:48>(v5035)
  t601 = extract<47:40>(v5035)
  t602 = extract<39:32>(v5035)
  t603 = extract<31:24>(v5035)
  t604 = extract<23:16>(v5035)
  t605 = extract<15:8>(v5035)
  t606 = extract<63:56>(v5450)
  t607 = extract<55:48>(v5450)
  t608 = extract<47:40>(v5450)
  t609 = extract<39:32>(v5450)
  t610 = extract<31:24>(v5450)
  t611 = extract<23:16>(v5450)
  t612 = extract<15:8>(v5450)
  t613 = extract<63:56>(v5550)
  t614 = extract<55:48>(v5550)
  t615 = extract<47:40>(v5550)
  t616 = extract<39:32>(v5550)
  t617 = extract<31:24>(v5550)
  t618 = extract<23:16>(v5550)
  t619 = extract<15:8>(v5550)
  t620 = extract<63:56>(v5662)
  t621 = extract<55:48>(v5662)
  t622 = extract<47:40>(v5662)
  t623 = extract<39:32>(v5662)
  t624 = extract<31:24>(v5662)
  t625 = extract<23:16>(v5662)
  t626 = extract<15:8>(v5662)
  t627 = extract<63:56>(v5695)
  t628 = extract<55:48>(v5695)
  t629 = extract<47:40>(v5695)
  t630 = extract<39:32>(v5695)
  t631 = extract<31:24>(v5695)
  t632 = extract<23:16>(v5695)
  t633 = extract<15:8>(v5695)
  t634 = (extract<31:0>(v6123) & 0x1)
  t635 = extract<63:56>(v6176)
  t636 = extract<55:48>(v6176)
  t637 = extract<47:40>(v6176)
  t638 = extract<39:32>(v6176)
  t639 = extract<31:24>(v6176)
  t640 = extract<23:16>(v6176)
  t641 = extract<15:8>(v6176)
  t642 = extract<63:56>(v6343)
  t643 = extract<55:48>(v6343)
  t644 = extract<47:40>(v6343)
  t645 = extract<39:32>(v6343)
  t646 = extract<31:24>(v6343)
  t647 = extract<23:16>(v6343)
  t648 = extract<15:8>(v6343)
  t649 = extract<63:56>(v6571)
  t650 = extract<55:48>(v6571)
  t651 = extract<47:40>(v6571)
  t652 = extract<39:32>(v6571)
  t653 = extract<31:24>(v6571)
  t654 = extract<23:16>(v6571)
  t655 = extract<15:8>(v6571)
  t656 = extract<63:56>(v6986)
  t657 = extract<55:48>(v6986)
  t658 = extract<47:40>(v6986)
  t659 = extract<39:32>(v6986)
  t660 = extract<31:24>(v6986)
  t661 = extract<23:16>(v6986)
  t662 = extract<15:8>(v6986)
  t663 = extract<63:56>(v6999)
  t664 = extract<55:48>(v6999)
  t665 = extract<47:40>(v6999)
  t666 = extract<39:32>(v6999)
  t667 = extract<31:24>(v6999)
  t668 = extract<23:16>(v6999)
  t669 = extract<15:8>(v6999)
  t670 = extract<63:56>(v7012)
  t671 = extract<55:48>(v7012)
  t672 = extract<47:40>(v7012)
  t673 = extract<39:32>(v7012)
  t674 = extract<31:24>(v7012)
  t675 = extract<23:16>(v7012)
  t676 = extract<15:8>(v7012)
  t677 = extract<63:56>(v6040)
  t678 = extract<55:48>(v6040)
  t679 = extract<47:40>(v6040)
  t680 = extract<39:32>(v6040)
  t681 = extract<31:24>(v6040)
  t682 = extract<23:16>(v6040)
  t683 = extract<15:8>(v6040)
  t684 = extract<63:56>(v7036)
  t685 = extract<55:48>(v7036)
  t686 = extract<47:40>(v7036)
  t687 = extract<39:32>(v7036)
  t688 = extract<31:24>(v7036)
  t689 = extract<23:16>(v7036)
  t690 = extract<15:8>(v7036)
  t691 = extract<63:56>(v7049)
  t692 = extract<55:48>(v7049)
  t693 = extract<47:40>(v7049)
  t694 = extract<39:32>(v7049)
  t695 = extract<31:24>(v7049)
  t696 = extract<23:16>(v7049)
  t697 = extract<15:8>(v7049)
  t698 = extract<63:56>(v6482)
  t699 = extract<55:48>(v6482)
  t700 = extract<47:40>(v6482)
  t701 = extract<39:32>(v6482)
  t702 = extract<31:24>(v6482)
  t703 = extract<23:16>(v6482)
  t704 = extract<15:8>(v6482)
  t705 = extract<63:56>(v7086)
  t706 = extract<55:48>(v7086)
  t707 = extract<47:40>(v7086)
  t708 = extract<39:32>(v7086)
  t709 = extract<31:24>(v7086)
  t710 = extract<23:16>(v7086)
  t711 = extract<15:8>(v7086)
  t712 = extract<63:56>(v7207)
  t713 = extract<55:48>(v7207)
  t714 = extract<47:40>(v7207)
  t715 = extract<39:32>(v7207)
  t716 = extract<31:24>(v7207)
  t717 = extract<23:16>(v7207)
  t718 = extract<15:8>(v7207)
  t719 = extract<63:56>(v7242)
  t720 = extract<55:48>(v7242)
  t721 = extract<47:40>(v7242)
  t722 = extract<39:32>(v7242)
  t723 = extract<31:24>(v7242)
  t724 = extract<23:16>(v7242)
  t725 = extract<15:8>(v7242)
  t726 = extract<63:56>(v7305)
  t727 = extract<55:48>(v7305)
  t728 = extract<47:40>(v7305)
  t729 = extract<39:32>(v7305)
  t730 = extract<31:24>(v7305)
  t731 = extract<23:16>(v7305)
  t732 = extract<15:8>(v7305)
  t733 = extract<63:56>(v7488)
  t734 = extract<55:48>(v7488)
  t735 = extract<47:40>(v7488)
  t736 = extract<39:32>(v7488)
  t737 = extract<31:24>(v7488)
  t738 = extract<23:16>(v7488)
  t739 = extract<15:8>(v7488)
  t740 = extract<63:56>(v7718)
  t741 = extract<55:48>(v7718)
  t742 = extract<47:40>(v7718)
  t743 = extract<39:32>(v7718)
  t744 = extract<31:24>(v7718)
  t745 = extract<23:16>(v7718)
  t746 = extract<15:8>(v7718)
  t747 = extract<63:56>(v7745)
  t748 = extract<55:48>(v7745)
  t749 = extract<47:40>(v7745)
  t750 = extract<39:32>(v7745)
  t751 = extract<31:24>(v7745)
  t752 = extract<23:16>(v7745)
  t753 = extract<15:8>(v7745)
  t754 = (v7779 - v7764)
  t755 = ((extract<31:0>(v7793) + extract<31:0>(v7786)) + zext<?>(v7802))
  t756 = (v8268 - v8275)
  t757 = (extract<31:0>(v8287) & extract<31:0>(v8217))
  t758 = extract<63:56>(v8297)
  t759 = extract<55:48>(v8297)
  t760 = extract<47:40>(v8297)
  t761 = extract<39:32>(v8297)
  t762 = extract<31:24>(v8297)
  t763 = extract<23:16>(v8297)
  t764 = extract<15:8>(v8297)
  t765 = extract<63:56>(v8507)
  t766 = extract<55:48>(v8507)
  t767 = extract<47:40>(v8507)
  t768 = extract<39:32>(v8507)
  t769 = extract<31:24>(v8507)
  t770 = extract<23:16>(v8507)
  t771 = extract<15:8>(v8507)
  t772 = extract<63:56>(v8526)
  t773 = extract<55:48>(v8526)
  t774 = extract<47:40>(v8526)
  t775 = extract<39:32>(v8526)
  t776 = extract<31:24>(v8526)
  t777 = extract<23:16>(v8526)
  t778 = extract<15:8>(v8526)
  t779 = extract<63:56>(v8545)
  t780 = extract<55:48>(v8545)
  t781 = extract<47:40>(v8545)
  t782 = extract<39:32>(v8545)
  t783 = extract<31:24>(v8545)
  t784 = extract<23:16>(v8545)
  t785 = extract<15:8>(v8545)
  t786 = extract<63:56>(v8821)
  t787 = extract<55:48>(v8821)
  t788 = extract<47:40>(v8821)
  t789 = extract<39:32>(v8821)
  t790 = extract<31:24>(v8821)
  t791 = extract<23:16>(v8821)
  t792 = extract<15:8>(v8821)
  t793 = extract<63:56>(v8834)
  t794 = extract<55:48>(v8834)
  t795 = extract<47:40>(v8834)
  t796 = extract<39:32>(v8834)
  t797 = extract<31:24>(v8834)
  t798 = extract<23:16>(v8834)
  t799 = extract<15:8>(v8834)
  t800 = extract<63:56>(v8847)
  t801 = extract<55:48>(v8847)
  t802 = extract<47:40>(v8847)
  t803 = extract<39:32>(v8847)
  t804 = extract<31:24>(v8847)
  t805 = extract<23:16>(v8847)
  t806 = extract<15:8>(v8847)
  t807 = extract<63:56>(v8860)
  t808 = extract<55:48>(v8860)
  t809 = extract<47:40>(v8860)
  t810 = extract<39:32>(v8860)
  t811 = extract<31:24>(v8860)
  t812 = extract<23:16>(v8860)
  t813 = extract<15:8>(v8860)
  t814 = extract<63:56>(v8873)
  t815 = extract<55:48>(v8873)
  t816 = extract<47:40>(v8873)
  t817 = extract<39:32>(v8873)
  t818 = extract<31:24>(v8873)
  t819 = extract<23:16>(v8873)
  t820 = extract<15:8>(v8873)
  t821 = extract<63:56>(v8886)
  t822 = extract<55:48>(v8886)
  t823 = extract<47:40>(v8886)
  t824 = extract<39:32>(v8886)
  t825 = extract<31:24>(v8886)
  t826 = extract<23:16>(v8886)
  t827 = extract<15:8>(v8886)
  t828 = extract<63:56>(v8899)
  t829 = extract<55:48>(v8899)
  t830 = extract<47:40>(v8899)
  t831 = extract<39:32>(v8899)
  t832 = extract<31:24>(v8899)
  t833 = extract<23:16>(v8899)
  t834 = extract<15:8>(v8899)
  t835 = extract<63:56>(v9136)
  t836 = extract<55:48>(v9136)
  t837 = extract<47:40>(v9136)
  t838 = extract<39:32>(v9136)
  t839 = extract<31:24>(v9136)
  t840 = extract<23:16>(v9136)
  t841 = extract<15:8>(v9136)
  t842 = extract<63:56>(v9714)
  t843 = extract<55:48>(v9714)
  t844 = extract<47:40>(v9714)
  t845 = extract<39:32>(v9714)
  t846 = extract<31:24>(v9714)
  t847 = extract<23:16>(v9714)
  t848 = extract<15:8>(v9714)
  t849 = extract<63:56>(v10150)
  t850 = extract<55:48>(v10150)
  t851 = extract<47:40>(v10150)
  t852 = extract<39:32>(v10150)
  t853 = extract<31:24>(v10150)
  t854 = extract<23:16>(v10150)
  t855 = extract<15:8>(v10150)
  t856 = extract<63:56>(v10158)
  t857 = extract<55:48>(v10158)
  t858 = extract<47:40>(v10158)
  t859 = extract<39:32>(v10158)
  t860 = extract<31:24>(v10158)
  t861 = extract<23:16>(v10158)
  t862 = extract<15:8>(v10158)
  t863 = extract<63:56>(v10280)
  t864 = extract<55:48>(v10280)
  t865 = extract<47:40>(v10280)
  t866 = extract<39:32>(v10280)
  t867 = extract<31:24>(v10280)
  t868 = extract<23:16>(v10280)
  t869 = extract<15:8>(v10280)
  t870 = extract<63:56>(v10384)
  t871 = extract<55:48>(v10384)
  t872 = extract<47:40>(v10384)
  t873 = extract<39:32>(v10384)
  t874 = extract<31:24>(v10384)
  t875 = extract<23:16>(v10384)
  t876 = extract<15:8>(v10384)
  t877 = extract<31:0>(v10482)
  t878 = (v10468 - v10461)
  t879 = (extract<31:0>(v10482) + zext<?>(v10501))
  t880 = (v10507 - (v10491 + zext<?>(v10525)))
  t881 = extract<63:56>(v10568)
  t882 = extract<55:48>(v10568)
  t883 = extract<47:40>(v10568)
  t884 = extract<39:32>(v10568)
  t885 = extract<31:24>(v10568)
  t886 = extract<23:16>(v10568)
  t887 = extract<15:8>(v10568)
  t888 = extract<63:56>(v10603)
  t889 = extract<55:48>(v10603)
  t890 = extract<47:40>(v10603)
  t891 = extract<39:32>(v10603)
  t892 = extract<31:24>(v10603)
  t893 = extract<23:16>(v10603)
  t894 = extract<15:8>(v10603)
  t895 = extract<63:56>(v10820)
  t896 = extract<55:48>(v10820)
  t897 = extract<47:40>(v10820)
  t898 = extract<39:32>(v10820)
  t899 = extract<31:24>(v10820)
  t900 = extract<23:16>(v10820)
  t901 = extract<15:8>(v10820)
  t902 = extract<63:56>(v10892)
  t903 = extract<55:48>(v10892)
  t904 = extract<47:40>(v10892)
  t905 = extract<39:32>(v10892)
  t906 = extract<31:24>(v10892)
  t907 = extract<23:16>(v10892)
  t908 = extract<15:8>(v10892)
  t909 = extract<63:56>(v11031)
  t910 = extract<55:48>(v11031)
  t911 = extract<47:40>(v11031)
  t912 = extract<39:32>(v11031)
  t913 = extract<31:24>(v11031)
  t914 = extract<23:16>(v11031)
  t915 = extract<15:8>(v11031)
  t916 = extract<63:56>(v11063)
  t917 = extract<55:48>(v11063)
  t918 = extract<47:40>(v11063)
  t919 = extract<39:32>(v11063)
  t920 = extract<31:24>(v11063)
  t921 = extract<23:16>(v11063)
  t922 = extract<15:8>(v11063)
  t923 = extract<63:56>(v11061)
  t924 = extract<55:48>(v11061)
  t925 = extract<47:40>(v11061)
  t926 = extract<39:32>(v11061)
  t927 = extract<31:24>(v11061)
  t928 = extract<23:16>(v11061)
  t929 = extract<15:8>(v11061)
  t930 = extract<7:0>(v11209)
  t931 = (0x2 * extract<7:0>(v11209))
  t932 = (0x3 * extract<7:0>(v11209))
  t933 = (0x4 * extract<7:0>(v11209))
  t934 = (0x5 * extract<7:0>(v11209))
  t935 = (0x6 * extract<7:0>(v11209))
  t936 = (0x7 * extract<7:0>(v11209))
  t937 = (0x8 * extract<7:0>(v11209))
  t938 = (0x9 * extract<7:0>(v11209))
  t939 = (0xa * extract<7:0>(v11209))
  t940 = (0xb * extract<7:0>(v11209))
  t941 = (0xc * extract<7:0>(v11209))
  t942 = (0xd * extract<7:0>(v11209))
  t943 = (0xe * extract<7:0>(v11209))
  t944 = (0xf * extract<7:0>(v11209))
  t945 = (0x10 * extract<7:0>(v11209))
  t946 = (0x11 * extract<7:0>(v11209))
  t947 = (0x12 * extract<7:0>(v11209))
  t948 = (0x13 * extract<7:0>(v11209))
  t949 = (0x14 * extract<7:0>(v11209))
  t950 = (0x15 * extract<7:0>(v11209))
  t951 = (0x16 * extract<7:0>(v11209))
  t952 = (0x17 * extract<7:0>(v11209))
  t953 = (0x18 * extract<7:0>(v11209))
  t954 = (0x19 * extract<7:0>(v11209))
  t955 = (0x1a * extract<7:0>(v11209))
  t956 = (0x1b * extract<7:0>(v11209))
  t957 = (0x1c * extract<7:0>(v11209))
  t958 = (0x1d * extract<7:0>(v11209))
  t959 = (0x1e * extract<7:0>(v11209))
  t960 = (0x1f * extract<7:0>(v11209))
  t961 = (0x20 * extract<7:0>(v11209))
  t962 = (0x21 * extract<7:0>(v11209))
  t963 = (0x22 * extract<7:0>(v11209))
  t964 = (0x23 * extract<7:0>(v11209))
  t965 = (0x24 * extract<7:0>(v11209))
  t966 = (0x25 * extract<7:0>(v11209))
  t967 = (0x26 * extract<7:0>(v11209))
  t968 = (0x27 * extract<7:0>(v11209))
  t969 = (0x28 * extract<7:0>(v11209))
  t970 = (0x29 * extract<7:0>(v11209))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14150131b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141981b98: mov rbp, rsp
    rbp = v2770;

    // 0x141981bab: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141981bd8: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141981bf4: mov rcx, rsi
    rcx = v2840;

    // 0x141981bf7: mov rdi, rsi
    rdi = v2840;

    // 0x141981c2f: add rax, qword ptr [r12 + 0x100]
    rax = t1;

    // 0x141981c4b: mov rdx, rdi
    rdx = v2855;

    // 0x141981c6b: mov r15, rax
    r15 = v2917;

    // 0x141981c6e: xor r15, rdi
    r15 = t2;

    // 0x141981c71: imul r15, rdi
    r15 = t3;

    // 0x141981c75: mov rcx, r15
    rcx = v2975;

    // 0x141981c78: shr rcx, 0x3c
    rcx = t4;

    // 0x141981c7c: mov rsi, r15
    rsi = v2975;

    // 0x141981c7f: shr rsi, 0x20
    rsi = t5;

    // 0x141981c83: shr rsi, cl
    rsi = t6;

    // 0x141981c97: mov r13, rax
    r13 = v2917;

    // 0x141981c9a: xor r13, r12
    r13 = t7;

    // 0x141981c9d: imul r13, r12
    r13 = t8;

    // 0x141981ca1: mov rcx, r13
    rcx = v3026;

    // 0x141981ca4: shr rcx, 0x3c
    rcx = t9;

    // 0x141981ca8: mov r10, r13
    r10 = v3026;

    // 0x141981cab: shr r10, 0x20
    r10 = t10;

    // 0x141981caf: shr r10, cl
    r10 = t11;

    // 0x141981cb2: xor rsi, r15
    rsi = t12;

    // 0x141981cb5: imul rsi, rdi
    rsi = t13;

    // 0x141981cb9: xor r10, r13
    r10 = t14;

    // 0x141981cbc: imul r10, r12
    r10 = t15;

    // 0x141981cc0: xor rsi, r10
    rsi = t16;

    // 0x141981ccd: xor rdi, rsi
    rdi = t17;

    // 0x141981cde: mov r15, rax
    r15 = v2917;

    // 0x141981ce1: xor r15, rsi
    r15 = t18;

    // 0x141981ce4: imul r15, rsi
    r15 = t19;

    // 0x141981ce8: mov rcx, r15
    rcx = v3115;

    // 0x141981ceb: shr rcx, 0x3c
    rcx = t20;

    // 0x141981cef: mov r12, r15
    r12 = v3115;

    // 0x141981cf2: shr r12, 0x20
    r12 = t21;

    // 0x141981cf6: shr r12, cl
    r12 = t22;

    // 0x141981cf9: xor r12, r15
    r12 = t23;

    // 0x141981cfc: imul r12, rsi
    r12 = t24;

    // 0x141981d00: xor r12, r10
    r12 = t25;

    // 0x141981d0d: xor rcx, r12
    rcx = t26;

    // 0x141981d16: or rcx, rdi
    rcx = t27;

    // 0x141981d1d: sete sil
    rsi = t28;

    // 0x141981d2b: mov r15, rax
    r15 = v2917;

    // 0x141981d2e: xor r15, rdi
    r15 = t29;

    // 0x141981d31: imul r15, rdi
    r15 = t30;

    // 0x141981d35: mov rcx, r15
    rcx = v3213;

    // 0x141981d38: shr rcx, 0x3c
    rcx = t31;

    // 0x141981d3c: mov r12, r15
    r12 = v3213;

    // 0x141981d3f: shr r12, 0x20
    r12 = t32;

    // 0x141981d43: shr r12, cl
    r12 = t33;

    // 0x141981d46: xor r12, r15
    r12 = t34;

    // 0x141981d49: imul r12, rdi
    r12 = t35;

    // 0x141981d4d: xor r12, r10
    r12 = t36;

    // 0x141981d5c: xor rcx, r12
    rcx = t37;

    // 0x141981d63: sete dil
    rdi = t38;

    // 0x141981d67: and edi, esi
    rdi = t39;

    // 0x141981d69: imul rbx, rdi
    rbx = t40;

    // 0x141981d80: mov r15, r8
    r15 = v2851;

    // 0x141981d8d: mov rcx, r15
    rcx = v3324;

    // 0x141981d90: mov r13, r15
    r13 = v3324;

    // 0x141981d93: sub rcx, rbx
    rcx = t41;

    // 0x141981da6: sub r15, rbx
    r15 = t42;

    // 0x141981da9: add rbx, r12
    rbx = t43;

    // 0x141981db0: add rbx, rcx
    rbx = v3369;

    // 0x141981dba: sub r15, rcx
    r15 = v3361;

    // 0x141981dc7: add rcx, r15
    rcx = t44;

    // 0x141981dca: mov rbx, rcx
    rbx = v3410;

    // 0x141981dea: imul rdx, rdi
    rdx = t45;

    // 0x141981dee: add r12, rdx
    r12 = t46;

    // 0x141981df8: sub r13, rdx
    r13 = t47;

    // 0x141981dfb: mov rax, r11
    rax = v2838;

    // 0x141981e49: mov r11, qword ptr [rbp - 0x90]
    r11 = v2673;

    // 0x141981e50: mov r15, qword ptr [r11]
    r15 = v2710;

    // 0x141981e5a: mov r15, qword ptr [r11 + 8]
    r15 = v2048;

    // 0x141981e62: mov r15, qword ptr [r11 + 0x30]
    r15 = v2050;

    // 0x141981e6a: mov r15, qword ptr [r11 + 0x50]
    r15 = v2054;

    // 0x141981e75: mov r15, qword ptr [r11 + 0x88]
    r15 = v2058;

    // 0x141981e83: mov r15, qword ptr [r11 + 0xc0]
    r15 = v2390;

    // 0x141981e91: mov r13, qword ptr [r11 + 0xf0]
    r13 = v2406;

    // 0x141981e98: mov r12, qword ptr [r11 + 0xf8]
    r12 = v2053;

    // 0x141981ea3: mov r12, qword ptr [r11 + 0x120]
    r12 = v2057;

    // 0x141981eae: mov r12, qword ptr [r11 + 0x150]
    r12 = v2403;

    // 0x141981eb9: mov r12, qword ptr [r11 + 0x158]
    r12 = v2059;

    // 0x141981ec7: mov r12, qword ptr [r11 + 0x170]
    r12 = v2049;

    // 0x141981ef6: imul r9, r8
    r9 = v3732;

    // 0x141981f32: mov r9, qword ptr [rbp - 0x28]
    r9 = v2917;

    // 0x141981f36: xor r9, r8
    r9 = t48;

    // 0x141981f39: imul r9, r8
    r9 = t49;

    // 0x141981f3d: mov rcx, r9
    rcx = v3821;

    // 0x141981f40: shr rcx, 0x3c
    rcx = t50;

    // 0x141981f44: mov r11, r9
    r11 = v3821;

    // 0x141981f47: shr r11, 0x20
    r11 = t51;

    // 0x141981f4b: shr r11, cl
    r11 = t52;

    // 0x141981f4e: xor r11, r9
    r11 = t53;

    // 0x141981f51: imul r11, r8
    r11 = t54;

    // 0x141981f55: xor r11, r10
    r11 = t55;

    // 0x141981f58: mov r15, r11
    r15 = v3861;

    // 0x141981f6c: mov r10, r13
    r10 = v3642;

    // 0x141981f6f: xor r10, r8
    r10 = v3881;

    // 0x141981f76: mov rcx, r10
    rcx = v3892;

    // 0x141981f7d: mov r9, r10
    r9 = v3892;

    // 0x141981f94: mov rbx, r13
    rbx = v3642;

    // 0x141981f97: xor rbx, r11
    rbx = v3928;

    // 0x141981f9e: mov rcx, rbx
    rcx = v3939;

    // 0x141981fa5: mov r10, rbx
    r10 = v3939;

    // 0x141981fc7: mov r11, r13
    r11 = v3642;

    // 0x141981fd1: xor r11, r8
    r11 = v3990;

    // 0x141981fd8: mov rcx, r11
    rcx = v4012;

    // 0x141981fdf: mov rbx, r11
    rbx = v4012;

    // 0x141982017: add r8, r15
    r8 = t56;

    // 0x141982033: mov r11, r13
    r11 = v3642;

    // 0x141982036: xor r11, r10
    r11 = v4114;

    // 0x14198203d: mov rcx, r11
    rcx = v4125;

    // 0x141982044: mov r15, r11
    r15 = v4125;

    // 0x141982076: or ecx, edi
    rcx = t39;

    // 0x141982078: mov rax, rcx
    rax = v4203;

    // 0x141982089: mov r13, qword ptr [rbp - 0x18]
    r13 = v2792;

    // 0x14198208d: mov r10, r13
    r10 = v4225;

    // 0x141982097: mov rcx, r10
    rcx = v4236;

    // 0x14198209e: mov rdi, r10
    rdi = v4236;

    // 0x1419820b5: mov rbx, r13
    rbx = v4225;

    // 0x1419820bf: mov rcx, rbx
    rcx = v4283;

    // 0x1419820c6: mov r10, rbx
    r10 = v4283;

    // 0x1419820e8: mov r11, r13
    r11 = v4225;

    // 0x1419820f2: mov rcx, r11
    rcx = v4345;

    // 0x1419820f9: mov rbx, r11
    rbx = v4345;

    // 0x141982100: shr rbx, cl
    rbx = v4360;

    // 0x141982134: mov r11, r13
    r11 = v4225;

    // 0x14198213e: mov rcx, r11
    rcx = v4428;

    // 0x141982145: mov rbx, r11
    rbx = v4428;

    // 0x141982166: imul r8, rax
    r8 = t57;

    // 0x14198217d: sub r10, r8
    r10 = t58;

    // 0x141982191: mov rax, rcx
    rax = v4533;

    // 0x1419821a2: mov r9, r13
    r9 = v4225;

    // 0x1419821ac: mov rcx, r9
    rcx = v4564;

    // 0x1419821b3: mov r11, r9
    r11 = v4564;

    // 0x1419821c7: add r10, r8
    r10 = v4484;

    // 0x1419821ca: sub r11, r10
    r11 = t59;

    // 0x1419821d7: add r9, r11
    r9 = t60;

    // 0x1419821de: add r9, r10
    r9 = v4611;

    // 0x1419821eb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3683;

    // 0x1419821f2: mov r8, rbx
    r8 = v4651;

    // 0x1419821f5: xor r8, rsi
    r8 = t61;

    // 0x1419821f8: imul r8, rsi
    r8 = t62;

    // 0x1419821fc: mov rcx, r8
    rcx = v4662;

    // 0x1419821ff: shr rcx, 0x3c
    rcx = t63;

    // 0x141982203: mov rdi, r8
    rdi = v4662;

    // 0x141982206: shr rdi, 0x20
    rdi = t64;

    // 0x14198220a: shr rdi, cl
    rdi = t65;

    // 0x141982217: mov r11, rbx
    r11 = v4651;

    // 0x14198221a: mov rax, rbx
    rax = v4651;

    // 0x14198221d: xor r11, r10
    r11 = t66;

    // 0x141982220: imul r11, r10
    r11 = t67;

    // 0x141982224: mov rcx, r11
    rcx = v4704;

    // 0x141982227: shr rcx, 0x3c
    rcx = t68;

    // 0x14198222b: mov rbx, r11
    rbx = v4704;

    // 0x14198222e: shr rbx, 0x20
    rbx = t69;

    // 0x141982232: shr rbx, cl
    rbx = t70;

    // 0x141982235: xor rdi, r8
    rdi = t71;

    // 0x141982238: imul rdi, rsi
    rdi = t72;

    // 0x14198223c: xor rbx, r11
    rbx = t73;

    // 0x14198223f: imul rbx, r10
    rbx = t74;

    // 0x141982243: xor rbx, rdi
    rbx = t75;

    // 0x141982250: xor r8, rbx
    r8 = t76;

    // 0x14198225d: mov r10, rax
    r10 = v4695;

    // 0x141982260: xor r10, rsi
    r10 = t77;

    // 0x141982263: imul r10, rsi
    r10 = t78;

    // 0x141982267: mov rcx, r10
    rcx = v4782;

    // 0x14198226a: shr rcx, 0x3c
    rcx = t79;

    // 0x14198226e: mov r11, r10
    r11 = v4782;

    // 0x141982271: shr r11, 0x20
    r11 = t80;

    // 0x141982275: shr r11, cl
    r11 = t81;

    // 0x141982278: xor r11, r10
    r11 = t82;

    // 0x14198227b: imul r11, rsi
    r11 = t83;

    // 0x14198227f: xor r11, rdi
    r11 = t84;

    // 0x14198228c: xor rcx, r11
    rcx = t85;

    // 0x1419822a5: sub rsi, r9
    rsi = t86;

    // 0x1419822b4: or rcx, r8
    rcx = t87;

    // 0x1419822b7: sete bl
    rbx = t88;

    // 0x1419822c4: mov r10, rax
    r10 = v4695;

    // 0x1419822c7: mov r15, rax
    r15 = v4695;

    // 0x1419822ca: xor r10, r8
    r10 = t89;

    // 0x1419822cd: imul r10, r8
    r10 = t90;

    // 0x1419822d1: mov rcx, r10
    rcx = v4907;

    // 0x1419822d4: shr rcx, 0x3c
    rcx = t91;

    // 0x1419822d8: mov r11, r10
    r11 = v4907;

    // 0x1419822db: shr r11, 0x20
    r11 = t92;

    // 0x1419822df: shr r11, cl
    r11 = t93;

    // 0x1419822e2: xor r11, r10
    r11 = t94;

    // 0x1419822e5: imul r11, r8
    r11 = t95;

    // 0x1419822eb: xor r11, rdi
    r11 = t96;

    // 0x141982300: sete al
    rax = t97;

    // 0x141982312: mov r8, r15
    r8 = v4898;

    // 0x141982315: xor r8, rdx
    r8 = t98;

    // 0x141982318: imul r8, rdx
    r8 = t99;

    // 0x14198231c: mov rcx, r8
    rcx = v4995;

    // 0x14198231f: shr rcx, 0x3c
    rcx = t100;

    // 0x141982323: mov r11, r8
    r11 = v4995;

    // 0x141982326: shr r11, 0x20
    r11 = t101;

    // 0x14198232a: shr r11, cl
    r11 = t102;

    // 0x14198232d: xor r11, r8
    r11 = t103;

    // 0x141982330: imul r11, rdx
    r11 = t104;

    // 0x141982334: xor r11, rdi
    r11 = t105;

    // 0x14198233e: sub r11, r9
    r11 = t106;

    // 0x141982341: sub r11, rsi
    r11 = v5053;

    // 0x141982352: mov r13, qword ptr [rbp - 8]
    r13 = v3577;

    // 0x141982356: imul rdi, r13
    rdi = t107;

    // 0x141982364: mov r15, rdi
    r15 = v5075;

    // 0x141982367: xor r15, rbx
    r15 = t108;

    // 0x14198236a: imul r15, rbx
    r15 = t109;

    // 0x14198236e: mov rcx, r15
    rcx = v5090;

    // 0x141982371: shr rcx, 0x3c
    rcx = t110;

    // 0x141982375: mov r10, r15
    r10 = v5090;

    // 0x141982378: shr r10, 0x20
    r10 = t111;

    // 0x14198237c: shr r10, cl
    r10 = t112;

    // 0x141982389: add r8, r11
    r8 = t113;

    // 0x14198238c: xor r10, r15
    r10 = t114;

    // 0x14198238f: imul r10, rbx
    r10 = t115;

    // 0x14198239d: mov r15, rdi
    r15 = v5075;

    // 0x1419823a0: xor r15, rbx
    r15 = t116;

    // 0x1419823a3: imul r15, rbx
    r15 = t117;

    // 0x1419823a7: mov rcx, r15
    rcx = v5151;

    // 0x1419823aa: shr rcx, 0x3c
    rcx = t118;

    // 0x1419823ae: mov r11, r15
    r11 = v5151;

    // 0x1419823b1: shr r11, 0x20
    r11 = t119;

    // 0x1419823b5: shr r11, cl
    r11 = t120;

    // 0x1419823b8: xor r11, r15
    r11 = t121;

    // 0x1419823bb: imul r11, rbx
    r11 = t122;

    // 0x1419823bf: xor r11, r10
    r11 = t123;

    // 0x1419823cc: mov r15, rdi
    r15 = v5075;

    // 0x1419823cf: xor r15, rbx
    r15 = t124;

    // 0x1419823d2: imul r15, rbx
    r15 = t125;

    // 0x1419823d6: mov rcx, r15
    rcx = v5209;

    // 0x1419823d9: shr rcx, 0x3c
    rcx = t126;

    // 0x1419823dd: mov r12, r15
    r12 = v5209;

    // 0x1419823e0: shr r12, 0x20
    r12 = t127;

    // 0x1419823e4: shr r12, cl
    r12 = t128;

    // 0x1419823f1: xor rcx, r11
    rcx = t129;

    // 0x1419823f4: xor r12, r15
    r12 = t130;

    // 0x1419823f7: imul r12, rbx
    r12 = t131;

    // 0x1419823fb: xor r12, r10
    r12 = t132;

    // 0x141982408: xor r15, r12
    r15 = t133;

    // 0x14198240b: or r15, rcx
    r15 = t134;

    // 0x141982418: mov rbx, rdi
    rbx = v5075;

    // 0x14198241b: xor rbx, r11
    rbx = t135;

    // 0x14198241e: imul rbx, r11
    rbx = t136;

    // 0x141982422: mov rcx, rbx
    rcx = v5292;

    // 0x141982425: shr rcx, 0x3c
    rcx = t137;

    // 0x141982429: mov r12, rbx
    r12 = v5292;

    // 0x14198242c: shr r12, 0x20
    r12 = t138;

    // 0x141982430: shr r12, cl
    r12 = t139;

    // 0x141982433: xor r12, rbx
    r12 = t140;

    // 0x141982436: imul r12, r11
    r12 = t141;

    // 0x14198243a: xor r12, r10
    r12 = t142;

    // 0x141982447: xor rcx, r12
    rcx = t143;

    // 0x14198244a: mov rdx, rax
    rdx = v4977;

    // 0x141982454: mov rax, qword ptr [rbp - 0x10]
    rax = v2838;

    // 0x14198245f: lea r11, [r9 + rbx]
    r11 = v4641;

    // 0x141982463: neg r11
    r11 = t144;

    // 0x14198246e: or rcx, r15
    rcx = t145;

    // 0x141982477: sete r14b
    r14 = t146;

    // 0x141982488: xor rdi, r15
    rdi = t147;

    // 0x14198248b: imul rdi, r15
    rdi = t148;

    // 0x14198248f: mov rcx, rdi
    rcx = v5410;

    // 0x141982492: shr rcx, 0x3c
    rcx = t149;

    // 0x141982496: mov rax, rdi
    rax = v5410;

    // 0x141982499: shr rax, 0x20
    rax = t150;

    // 0x14198249d: shr rax, cl
    rax = t151;

    // 0x1419824a0: xor rax, rdi
    rax = t152;

    // 0x1419824a3: imul rax, r15
    rax = t153;

    // 0x1419824a7: xor rax, r10
    rax = t154;

    // 0x1419824b1: mov rcx, rax
    rcx = v5450;

    // 0x1419824b4: sub rcx, r9
    rcx = t155;

    // 0x1419824b7: sub rcx, rsi
    rcx = v5470;

    // 0x1419824ba: sub rcx, r8
    rcx = v5478;

    // 0x1419824bd: sub rcx, r11
    rcx = v5486;

    // 0x1419824ca: add rsi, rcx
    rsi = t156;

    // 0x1419824cd: add r9, qword ptr [rbp - 0x98]
    r9 = t157;

    // 0x1419824d4: add r9, rbx
    r9 = v5512;

    // 0x1419824d7: add r9, r11
    r9 = v5520;

    // 0x1419824e4: add rax, r9
    rax = t158;

    // 0x1419824eb: add rax, rsi
    rax = v5538;

    // 0x1419824f5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3670;

    // 0x1419824f9: sub rcx, r13
    rcx = t159;

    // 0x1419824fc: mov rax, rdx
    rax = v5348;

    // 0x1419824ff: mov r9, rdx
    r9 = v5348;

    // 0x141982509: mov r15, qword ptr [rbp - 0x80]
    r15 = v4868;

    // 0x14198250d: or rax, r15
    rax = v5594;

    // 0x141982518: lea rsi, [rcx + r13]
    rsi = v5073;

    // 0x141982526: imul r13, rax
    r13 = t160;

    // 0x14198252a: sub r13, rcx
    r13 = v5622;

    // 0x14198252d: mov rax, r14
    rax = v5394;

    // 0x141982530: mov rbx, r14
    rbx = v5394;

    // 0x141982537: or rax, r12
    rax = v5377;

    // 0x14198253e: mov rcx, rax
    rcx = v5649;

    // 0x141982541: add r13, rsi
    r13 = v5618;

    // 0x141982552: mov rax, qword ptr [rbp - 0x30]
    rax = v3590;

    // 0x141982556: imul rdx, rax
    rdx = t161;

    // 0x14198255e: mov r13, rcx
    r13 = v5660;

    // 0x141982561: add rdx, rax
    rdx = v5683;

    // 0x141982572: mov rax, qword ptr [rbp - 0x28]
    rax = v2917;

    // 0x141982576: mov rdi, rax
    rdi = v5716;

    // 0x141982579: xor rdi, rdx
    rdi = t162;

    // 0x14198257c: imul rdi, rdx
    rdi = t163;

    // 0x141982580: mov rcx, rdi
    rcx = v5727;

    // 0x141982583: shr rcx, 0x3c
    rcx = t164;

    // 0x141982587: mov rsi, rdi
    rsi = v5727;

    // 0x14198258a: shr rsi, 0x20
    rsi = t165;

    // 0x14198258e: shr rsi, cl
    rsi = t166;

    // 0x141982591: xor rsi, rdi
    rsi = t167;

    // 0x14198259e: xor rax, rdi
    rax = t168;

    // 0x1419825a1: imul rax, rdi
    rax = t169;

    // 0x1419825a5: mov rcx, rax
    rcx = v5772;

    // 0x1419825a8: shr rcx, 0x3c
    rcx = t170;

    // 0x1419825ac: mov r8, rax
    r8 = v5772;

    // 0x1419825af: shr r8, 0x20
    r8 = t171;

    // 0x1419825b3: shr r8, cl
    r8 = t172;

    // 0x1419825b6: imul rsi, rdx
    rsi = t173;

    // 0x1419825ba: xor r8, rax
    r8 = t174;

    // 0x1419825bd: imul r8, rdi
    r8 = t175;

    // 0x1419825c1: xor r8, rsi
    r8 = t176;

    // 0x1419825ce: xor rax, r8
    rax = t177;

    // 0x1419825db: imul rcx, rax
    rcx = t178;

    // 0x1419825e9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2792;

    // 0x1419825fe: add r10, rcx
    r10 = t179;

    // 0x141982601: imul r10, qword ptr [rbp - 0x60]
    r10 = t180;

    // 0x141982618: sub rax, r10
    rax = t181;

    // 0x14198261b: add rax, rdx
    rax = t182;

    // 0x14198261e: mov rcx, rsi
    rcx = v5840;

    // 0x14198262f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2805;

    // 0x14198263c: mov r11, qword ptr [rbp - 0x78]
    r11 = v4490;

    // 0x141982640: mov rdi, r11
    rdi = v5917;

    // 0x141982643: or rdi, r15
    rdi = v5594;

    // 0x141982646: mov r8, qword ptr [rbp - 0x70]
    r8 = v4533;

    // 0x14198264a: or rdi, r8
    rdi = v5928;

    // 0x14198264d: or rdi, r9
    rdi = v5581;

    // 0x141982650: mov rsi, rax
    rsi = v5884;

    // 0x141982657: mov r9, rdi
    r9 = v5937;

    // 0x14198265a: sub rdx, r10
    rdx = t183;

    // 0x14198265d: sub rdx, rsi
    rdx = v5952;

    // 0x14198266a: add rdi, rdx
    rdi = t184;

    // 0x14198267b: add r10, rcx
    r10 = t185;

    // 0x14198267e: sub rax, rsi
    rax = v5884;

    // 0x141982681: add r10, rsi
    r10 = v5984;

    // 0x141982688: sub rax, rdi
    rax = v5992;

    // 0x14198268b: add r10, rdi
    r10 = v6000;

    // 0x14198268e: add r10, rdx
    r10 = t186;

    // 0x141982695: add r10, rax
    r10 = v6028;

    // 0x1419826a5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3603;

    // 0x1419826ac: sub rax, rcx
    rax = t187;

    // 0x1419826b9: add rsi, rax
    rsi = t188;

    // 0x1419826be: mov rax, qword ptr [rbp - 0xd8]
    rax = v4174;

    // 0x1419826d2: mov rax, qword ptr [rbp - 0x40]
    rax = v3269;

    // 0x1419826d6: or rax, qword ptr [rbp - 0x48]
    rax = t189;

    // 0x1419826da: mov rax, qword ptr [rbp - 0x118]
    rax = v3381;

    // 0x1419826e1: mov r15, qword ptr [rbp - 0x100]
    r15 = v3491;

    // 0x1419826ec: mov rax, qword ptr [rbp - 0x108]
    rax = v3451;

    // 0x1419826f3: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3506;

    // 0x1419826fe: setne dl
    rdx = t190;

    // 0x141982701: and edx, edi
    rdx = t191;

    // 0x14198270a: mov rdi, r13
    rdi = v5693;

    // 0x14198270d: or rdi, r9
    rdi = v5950;

    // 0x141982710: mov r15, r9
    r15 = v5950;

    // 0x141982713: or rdi, rdx
    rdi = v6126;

    // 0x141982716: imul rdi, rsi
    rdi = t192;

    // 0x141982727: add rsi, rdi
    rsi = t193;

    // 0x14198272e: mov rcx, r8
    rcx = v5928;

    // 0x141982731: or rcx, r11
    rcx = v5917;

    // 0x141982734: or rcx, rdx
    rcx = v6126;

    // 0x141982741: mov r11, qword ptr [rbp - 0x110]
    r11 = v3616;

    // 0x141982748: imul rsi, r11
    rsi = t194;

    // 0x14198274c: sub r11, rbx
    r11 = v6213;

    // 0x14198274f: imul rcx, r11
    rcx = t195;

    // 0x141982753: lea rdx, [rcx + rbx]
    rdx = v6227;

    // 0x141982757: sub rsi, rdx
    rsi = t196;

    // 0x14198275a: mov r9, qword ptr [rbp - 0x10]
    r9 = v5596;

    // 0x14198276f: sub rdi, rdx
    rdi = t197;

    // 0x141982772: sub rdi, rsi
    rdi = v6256;

    // 0x14198277f: add r8, rdi
    r8 = t198;

    // 0x141982782: add rdx, rsi
    rdx = v6231;

    // 0x141982785: add rsi, rcx
    rsi = v6227;

    // 0x141982788: sub r11, rsi
    r11 = t199;

    // 0x141982796: add rdx, r8
    rdx = v6282;

    // 0x141982799: sub r11, r8
    r11 = v6298;

    // 0x14198279c: mov r8, qword ptr [rbp - 0x68]
    r8 = v5394;

    // 0x1419827a4: add r11, rdx
    r11 = v6321;

    // 0x1419827b5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3642;

    // 0x1419827c4: add rdx, rcx
    rdx = v6364;

    // 0x1419827cb: mov rdx, r9
    rdx = v6241;

    // 0x1419827ce: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3644;

    // 0x1419827f2: add rcx, rsi
    rcx = v6395;

    // 0x1419827ff: mov rdi, r14
    rdi = v5900;

    // 0x141982805: sub rdx, rsi
    rdx = t200;

    // 0x141982812: add rsi, rdx
    rsi = t201;

    // 0x141982815: add rsi, r11
    rsi = v6442;

    // 0x14198281c: add rcx, rsi
    rcx = v6413;

    // 0x14198281f: sub r11, rsi
    r11 = v6409;

    // 0x141982826: add r11, rcx
    r11 = v6462;

    // 0x141982836: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3657;

    // 0x14198283a: sub rsi, rcx
    rsi = t202;

    // 0x141982847: add rdx, rsi
    rdx = t203;

    // 0x141982864: or rcx, r8
    rcx = v6542;

    // 0x14198286b: imul rdx, rcx
    rdx = v6511;

    // 0x14198286f: add rsi, rdx
    rsi = t204;

    // 0x14198288e: mov r9, qword ptr [rbp - 0x20]
    r9 = v3670;

    // 0x141982892: mov rdi, r9
    rdi = v6598;

    // 0x141982895: imul rdi, rdx
    rdi = t205;

    // 0x14198289c: imul rdx, r9
    rdx = t206;

    // 0x1419828aa: imul r9, rax
    r9 = t207;

    // 0x1419828ae: add rsi, rdi
    rsi = v6602;

    // 0x1419828b1: imul rsi, qword ptr [rbp - 0x60]
    rsi = t208;

    // 0x1419828b6: add r9, rsi
    r9 = t209;

    // 0x1419828b9: sub rdx, rsi
    rdx = t210;

    // 0x1419828bc: sub rdi, rsi
    rdi = t211;

    // 0x1419828bf: mov rax, r15
    rax = v6153;

    // 0x1419828ca: add r9, rax
    r9 = v6635;

    // 0x1419828fa: mov r14, rbx
    r14 = v6115;

    // 0x14198290a: mov r13, rbx
    r13 = v6115;

    // 0x141982940: mov r15, rbx
    r15 = v6115;

    // 0x141982962: mov r12, qword ptr [rbp - 0x130]
    r12 = v3753;

    // 0x141982969: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3791;

    // 0x141982991: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x141982998: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5550;

    // 0x1419829a3: mov rsi, qword ptr [rbp - 8]
    rsi = v5662;

    // 0x1419829ac: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5695;

    // 0x1419829ba: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6176;

    // 0x1419829c3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6343;

    // 0x1419829cf: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6374;

    // 0x1419829e3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6571;

    // 0x141982a1f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6661;

    // 0x141982a23: sub rdi, rcx
    rdi = v6651;

    // 0x141982a26: add rdi, rax
    rdi = t212;

    // 0x141982a29: sub rdx, rcx
    rdx = v6643;

    // 0x141982a2c: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5377;

    // 0x141982a37: add r9, rdi
    r9 = v6676;

    // 0x141982a3a: sub rdx, rdi
    rdx = v7171;

    // 0x141982a3d: mov r15, qword ptr [rbp - 0x68]
    r15 = v5394;

    // 0x141982a45: add rdx, r9
    rdx = v7185;

    // 0x141982a50: mov rax, qword ptr [rbp - 0x88]
    rax = v3683;

    // 0x141982a57: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3709;

    // 0x141982a5e: sub rax, rcx
    rax = v7226;

    // 0x141982a61: imul rax, qword ptr [rbp - 0x58]
    rax = v7230;

    // 0x141982a66: add rax, rcx
    rax = v7238;

    // 0x141982a71: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3603;

    // 0x141982a78: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3696;

    // 0x141982a7f: sub rdx, rcx
    rdx = t213;

    // 0x141982a91: imul rax, rcx
    rax = t214;

    // 0x141982a95: add rcx, rdx
    rcx = v7263;

    // 0x141982a98: sub rax, rdx
    rax = v7279;

    // 0x141982a9b: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5693;

    // 0x141982aa6: add rax, rcx
    rax = v7283;

    // 0x141982abb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3564;

    // 0x141982ac5: add rax, qword ptr [rbp - 0x128]
    rax = t215;

    // 0x141982acc: mov r8, qword ptr [rbp - 0x60]
    r8 = v4203;

    // 0x141982ad0: imul rax, r8
    rax = t216;

    // 0x141982ae1: sub rdx, rax
    rdx = t217;

    // 0x141982aee: add rsi, rdx
    rsi = t218;

    // 0x141982af1: add rdx, qword ptr [rbp - 0xf0]
    rdx = t219;

    // 0x141982af8: mov r9, qword ptr [rbp - 0x78]
    r9 = v4490;

    // 0x141982b00: sub rdx, rsi
    rdx = v7378;

    // 0x141982b0d: add rdi, rdx
    rdi = t220;

    // 0x141982b10: add rsi, rax
    rsi = v7346;

    // 0x141982b13: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5348;

    // 0x141982b1e: add rsi, rdi
    rsi = v7410;

    // 0x141982b21: mov rax, rsi
    rax = v7424;

    // 0x141982b24: neg rax
    rax = t221;

    // 0x141982b27: mov rdi, r14
    rdi = v7179;

    // 0x141982b2e: sub rax, rdi
    rax = v7434;

    // 0x141982b3b: add rdx, rax
    rdx = t222;

    // 0x141982b3e: add rdi, rsi
    rdi = v7424;

    // 0x141982b4b: add rax, rdi
    rax = t223;

    // 0x141982b52: add rax, rdx
    rax = v7476;

    // 0x141982b67: add rax, qword ptr [rbp - 0xd0]
    rax = t224;

    // 0x141982b72: add rcx, rax
    rcx = v7352;

    // 0x141982b87: imul rax, r8
    rax = t225;

    // 0x141982b95: imul rcx, r8
    rcx = t226;

    // 0x141982ba3: add rdx, rcx
    rdx = t227;

    // 0x141982baa: sub rcx, rdx
    rcx = v7548;

    // 0x141982bb7: add rsi, rcx
    rsi = t228;

    // 0x141982bbf: sub rcx, rsi
    rcx = v7566;

    // 0x141982bcc: add rdi, rcx
    rdi = t229;

    // 0x141982bd4: sub rcx, rdi
    rcx = v7588;

    // 0x141982be1: add r8, rcx
    r8 = t230;

    // 0x141982be8: sub rcx, r8
    rcx = v7610;

    // 0x141982bef: add rax, qword ptr [rbp - 0x148]
    rax = t231;

    // 0x141982bf6: add rax, rdx
    rax = v7644;

    // 0x141982bf9: add rax, rsi
    rax = v7652;

    // 0x141982bfc: add rax, rdi
    rax = v7660;

    // 0x141982bff: add rax, r8
    rax = v7668;

    // 0x141982c02: add rax, rcx
    rax = v7676;

    // 0x141982c0f: add rcx, rax
    rcx = t232;

    // 0x141982c12: add rcx, rbx
    rcx = t233;

    // 0x141982c1c: pop rbp
    rbp = v2057;

    // 0x140c9c237: mov rbp, rsp
    rbp = v7723;

    // 0x140c9c241: mov rsi, qword ptr [r12 + 0x48]
    rsi = v6040;

    // 0x140c9c24a: mov rax, qword ptr [r12 + 0x158]
    rax = v7242;

    // 0x140c9c25c: mov rcx, rax
    rcx = v7758;

    // 0x140c9c25f: and rcx, rdi
    rcx = t234;

    // 0x140c9c26c: imul rdx, rsi
    rdx = t235;

    // 0x140c9c270: lea rsi, [rax + rdx]
    rsi = t236;

    // 0x140c9c274: and rsi, rdi
    rsi = t237;

    // 0x140c9c277: shr rax, 0x26
    rax = t238;

    // 0x140c9c27b: shr rdx, 0x26
    rdx = t239;

    // 0x140c9c282: adc edx, eax
    rdx = t240;

    // 0x140c9c284: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v7521;

    // 0x140c9c28c: shl rdx, 0x26
    rdx = t241;

    // 0x140c9c290: or rdx, rsi
    rdx = t242;

    // 0x140c9c2a5: mov r14, rcx
    r14 = v7850;

    // 0x140c9c2bd: mov rax, qword ptr [r12 + 0x88]
    rax = v7049;

    // 0x140c9c2d2: setb bl
    rbx = t243;

    // 0x140c9c2e2: mov rdi, rax
    rdi = v7879;

    // 0x140c9c2e5: xor rdi, rsi
    rdi = t244;

    // 0x140c9c2e8: imul rdi, rsi
    rdi = t245;

    // 0x140c9c2ec: mov rcx, rdi
    rcx = v7908;

    // 0x140c9c2ef: shr rcx, 0x3c
    rcx = t246;

    // 0x140c9c2f3: mov r8, rdi
    r8 = v7908;

    // 0x140c9c2f6: shr r8, 0x20
    r8 = t247;

    // 0x140c9c2fa: shr r8, cl
    r8 = t248;

    // 0x140c9c2fd: xor r8, rdi
    r8 = t249;

    // 0x140c9c300: imul r8, rsi
    r8 = t250;

    // 0x140c9c30e: mov r9, rax
    r9 = v7879;

    // 0x140c9c311: xor r9, rdi
    r9 = t251;

    // 0x140c9c314: imul r9, rdi
    r9 = t252;

    // 0x140c9c318: mov rcx, r9
    rcx = v7959;

    // 0x140c9c31b: shr rcx, 0x3c
    rcx = t253;

    // 0x140c9c31f: mov rsi, r9
    rsi = v7959;

    // 0x140c9c322: shr rsi, 0x20
    rsi = t254;

    // 0x140c9c326: shr rsi, cl
    rsi = t255;

    // 0x140c9c329: xor rsi, r9
    rsi = t256;

    // 0x140c9c32c: imul rsi, rdi
    rsi = t257;

    // 0x140c9c330: xor r8, rsi
    r8 = t258;

    // 0x140c9c33d: mov r11, rax
    r11 = v7879;

    // 0x140c9c340: xor r11, r10
    r11 = t259;

    // 0x140c9c343: imul r11, r10
    r11 = t260;

    // 0x140c9c347: mov rcx, r11
    rcx = v8017;

    // 0x140c9c34a: shr rcx, 0x3c
    rcx = t261;

    // 0x140c9c34e: mov r9, r11
    r9 = v8017;

    // 0x140c9c351: shr r9, 0x20
    r9 = t262;

    // 0x140c9c355: shr r9, cl
    r9 = t263;

    // 0x140c9c362: add rdi, r8
    rdi = t264;

    // 0x140c9c365: xor r9, r11
    r9 = t265;

    // 0x140c9c368: imul r9, r10
    r9 = t266;

    // 0x140c9c36c: xor r9, rsi
    r9 = t267;

    // 0x140c9c379: mov r10, rax
    r10 = v7879;

    // 0x140c9c37c: xor r10, r8
    r10 = t268;

    // 0x140c9c37f: imul r10, r8
    r10 = t269;

    // 0x140c9c383: mov rcx, r10
    rcx = v8085;

    // 0x140c9c386: shr rcx, 0x3c
    rcx = t270;

    // 0x140c9c38a: mov r11, r10
    r11 = v8085;

    // 0x140c9c38d: shr r11, 0x20
    r11 = t271;

    // 0x140c9c391: shr r11, cl
    r11 = t272;

    // 0x140c9c39e: xor rcx, r9
    rcx = t273;

    // 0x140c9c3a1: xor r11, r10
    r11 = t274;

    // 0x140c9c3a4: imul r11, r8
    r11 = t275;

    // 0x140c9c3a8: xor r11, rsi
    r11 = t276;

    // 0x140c9c3b5: xor r10, r11
    r10 = t277;

    // 0x140c9c3b8: or bl, r14b
    rbx = t243;

    // 0x140c9c3c2: mov r9, r8
    r9 = v8157;

    // 0x140c9c3c5: sub r9, rdx
    r9 = t278;

    // 0x140c9c3eb: or r10, rcx
    r10 = t279;

    // 0x140c9c3ee: sete r9b
    r9 = t280;

    // 0x140c9c3fc: xor rax, r10
    rax = t281;

    // 0x140c9c3ff: imul rax, r10
    rax = t282;

    // 0x140c9c403: mov rcx, rax
    rcx = v8228;

    // 0x140c9c406: shr rcx, 0x3c
    rcx = t283;

    // 0x140c9c40a: mov r11, rax
    r11 = v8228;

    // 0x140c9c40d: shr r11, 0x20
    r11 = t284;

    // 0x140c9c411: shr r11, cl
    r11 = t285;

    // 0x140c9c414: xor r11, rax
    r11 = t286;

    // 0x140c9c417: imul r11, r10
    r11 = t287;

    // 0x140c9c41b: xor r11, rsi
    r11 = t288;

    // 0x140c9c430: sete al
    rax = t289;

    // 0x140c9c433: and eax, r9d
    rax = t290;

    // 0x140c9c436: imul rax, rdi
    rax = t291;

    // 0x140c9c43a: mov r10, rax
    r10 = v8297;

    // 0x140c9c44e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140c9c456: mov rax, r8
    rax = v8157;

    // 0x140c9c45c: mov rcx, rax
    rcx = v8327;

    // 0x140c9c476: add rdi, rsi
    rdi = v8359;

    // 0x140c9c49a: mov rsi, r9
    rsi = v8323;

    // 0x140c9c4a7: add r11, rcx
    r11 = v8419;

    // 0x140c9c4be: add r9, r14
    r9 = v8195;

    // 0x140c9c4cb: mov r8, r15
    r8 = v7817;

    // 0x140c9c4e5: mov rax, qword ptr [r12]
    rax = v6986;

    // 0x140c9c4e9: add rax, r10
    rax = t292;

    // 0x140c9c4f0: mov rax, qword ptr [r12 + 0x150]
    rax = v7207;

    // 0x140c9c509: imul rcx, rax
    rcx = t293;

    // 0x140c9c50d: add rcx, qword ptr [r12 + 0x30]
    rcx = t294;

    // 0x140c9c52b: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7062;

    // 0x140c9c53d: mov rsi, r8
    rsi = v8583;

    // 0x140c9c540: xor rsi, rax
    rsi = v8585;

    // 0x140c9c547: mov rcx, rsi
    rcx = v8596;

    // 0x140c9c54e: mov r13, rsi
    r13 = v8596;

    // 0x140c9c569: mov r10, r8
    r10 = v8583;

    // 0x140c9c56c: xor r10, rsi
    r10 = v8636;

    // 0x140c9c573: mov rcx, r10
    rcx = v8647;

    // 0x140c9c57a: mov rax, r10
    rax = v8647;

    // 0x140c9c598: mov r10, r8
    r10 = v8583;

    // 0x140c9c59b: xor r10, rsi
    r10 = v8694;

    // 0x140c9c5a2: mov rcx, r10
    rcx = v8705;

    // 0x140c9c5a9: mov r14, r10
    r14 = v8705;

    // 0x140c9c5d7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7817;

    // 0x140c9c5ee: mov r14, qword ptr [rbp - 0x38]
    r14 = v8297;

    // 0x140c9c5f2: sub r10, r14
    r10 = t295;

    // 0x140c9c5f5: add r10, 0xb83a1
    r10 = t296;

    // 0x140c9c5fc: imul r10, rsi
    r10 = v8802;

    // 0x140c9c603: mov rax, qword ptr [r12 + 8]
    rax = v6999;

    // 0x140c9c60c: mov rax, qword ptr [r12 + 0x50]
    rax = v7036;

    // 0x140c9c618: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c9c627: mov rax, qword ptr [r12 + 0xf8]
    rax = v6482;

    // 0x140c9c636: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140c9c645: mov rax, qword ptr [r12 + 0x170]
    rax = v7305;

    // 0x140c9c654: mov rax, qword ptr [r12 + 0x198]
    rax = v7488;

    // 0x140c9c663: mov rax, qword ptr [rbp - 0x18]
    rax = v8171;

    // 0x140c9c6a3: mov rsi, r8
    rsi = v8583;

    // 0x140c9c6a6: xor rsi, rdx
    rsi = v8959;

    // 0x140c9c6ad: mov rcx, rsi
    rcx = v8970;

    // 0x140c9c6b4: mov rdi, rsi
    rdi = v8970;

    // 0x140c9c6ea: mov rdx, rcx
    rdx = v9054;

    // 0x140c9c6f7: xor r8, rax
    r8 = v9058;

    // 0x140c9c6fe: mov rcx, r8
    rcx = v9067;

    // 0x140c9c705: mov rsi, r8
    rsi = v9067;

    // 0x140c9c714: mov r9, rdx
    r9 = v9098;

    // 0x140c9c725: sub rsi, r14
    rsi = t297;

    // 0x140c9c72f: mov rdx, rsi
    rdx = v9136;

    // 0x140c9c732: sub rdx, r10
    rdx = t298;

    // 0x140c9c73f: mov r8, qword ptr [rbp - 0x18]
    r8 = v8914;

    // 0x140c9c743: mov rdi, r8
    rdi = v9167;

    // 0x140c9c746: xor rdi, rsi
    rdi = v9165;

    // 0x140c9c74d: mov rcx, rdi
    rcx = v9178;

    // 0x140c9c754: mov rax, rdi
    rax = v9178;

    // 0x140c9c768: add rbx, rdx
    rbx = t299;

    // 0x140c9c77c: mov rdi, r8
    rdi = v9167;

    // 0x140c9c77f: xor rdi, rsi
    rdi = v9228;

    // 0x140c9c786: mov rcx, rdi
    rcx = v9239;

    // 0x140c9c78d: mov rdx, rdi
    rdx = v9239;

    // 0x140c9c794: shr rdx, cl
    rdx = v9254;

    // 0x140c9c7ab: mov rdi, r8
    rdi = v9167;

    // 0x140c9c7ae: mov r11, r8
    r11 = v9167;

    // 0x140c9c7b1: xor rdi, rsi
    rdi = v9286;

    // 0x140c9c7b8: mov rcx, rdi
    rcx = v9299;

    // 0x140c9c7bf: mov r8, rdi
    r8 = v9299;

    // 0x140c9c7c6: shr r8, cl
    r8 = v9314;

    // 0x140c9c7ed: mov rdi, rdx
    rdi = v9357;

    // 0x140c9c7f0: mov r8, rbx
    r8 = v9209;

    // 0x140c9c7fb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7817;

    // 0x140c9c809: mov bl, byte ptr [rbp - 0x10]
    rbx = t300;

    // 0x140c9c80e: lea r13, [r14 + r10]
    r13 = t301;

    // 0x140c9c812: add r13, r8
    r13 = v9409;

    // 0x140c9c81f: sub r14, r13
    r14 = t302;

    // 0x140c9c829: imul r14, rdx
    r14 = v9421;

    // 0x140c9c841: mov rdi, r11
    rdi = v9290;

    // 0x140c9c844: mov r9, r11
    r9 = v9290;

    // 0x140c9c847: xor rdi, rsi
    rdi = v9466;

    // 0x140c9c84e: mov rcx, rdi
    rcx = v9479;

    // 0x140c9c855: mov r11, rdi
    r11 = v9479;

    // 0x140c9c881: mov r8, rcx
    r8 = v9560;

    // 0x140c9c88e: mov rdi, r9
    rdi = v9470;

    // 0x140c9c891: xor rdi, rsi
    rdi = v9564;

    // 0x140c9c898: mov rcx, rdi
    rcx = v9575;

    // 0x140c9c89f: mov r11, rdi
    r11 = v9575;

    // 0x140c9c8bd: sub r11, r13
    r11 = t303;

    // 0x140c9c8c0: sub r11, r14
    r11 = t304;

    // 0x140c9c8cd: add rbx, r11
    rbx = t305;

    // 0x140c9c8da: mov r15, qword ptr [rbp - 0x40]
    r15 = v7745;

    // 0x140c9c8de: mov r11, r15
    r11 = v9670;

    // 0x140c9c8e1: xor r11, rdx
    r11 = t306;

    // 0x140c9c8e4: imul r11, rdx
    r11 = t307;

    // 0x140c9c8e8: mov rcx, r11
    rcx = v9681;

    // 0x140c9c8eb: shr rcx, 0x3c
    rcx = t308;

    // 0x140c9c8ef: mov rax, r11
    rax = v9681;

    // 0x140c9c8f2: shr rax, 0x20
    rax = t309;

    // 0x140c9c8f6: shr rax, cl
    rax = t310;

    // 0x140c9c8fd: lea rcx, [r14 + rbx]
    rcx = v9442;

    // 0x140c9c905: add rcx, r13
    rcx = t311;

    // 0x140c9c912: sub r9, rcx
    r9 = t312;

    // 0x140c9c915: xor rax, r11
    rax = t313;

    // 0x140c9c918: imul rax, rdx
    rax = t314;

    // 0x140c9c926: mov rdx, r15
    rdx = v9670;

    // 0x140c9c929: xor rdx, r11
    rdx = t315;

    // 0x140c9c92c: imul rdx, r11
    rdx = t316;

    // 0x140c9c930: mov rcx, rdx
    rcx = v9767;

    // 0x140c9c933: shr rcx, 0x3c
    rcx = t317;

    // 0x140c9c937: mov rsi, rdx
    rsi = v9767;

    // 0x140c9c93a: shr rsi, 0x20
    rsi = t318;

    // 0x140c9c93e: shr rsi, cl
    rsi = t319;

    // 0x140c9c941: xor rsi, rdx
    rsi = t320;

    // 0x140c9c944: imul rsi, r11
    rsi = t321;

    // 0x140c9c948: xor rax, rsi
    rax = t322;

    // 0x140c9c955: xor r11, rax
    r11 = t323;

    // 0x140c9c962: mov rdx, r15
    rdx = v9670;

    // 0x140c9c965: xor rdx, rdi
    rdx = t324;

    // 0x140c9c968: imul rdx, rdi
    rdx = t325;

    // 0x140c9c96c: mov rcx, rdx
    rcx = v9834;

    // 0x140c9c96f: shr rcx, 0x3c
    rcx = t326;

    // 0x140c9c973: mov rax, rdx
    rax = v9834;

    // 0x140c9c976: shr rax, 0x20
    rax = t327;

    // 0x140c9c97a: shr rax, cl
    rax = t328;

    // 0x140c9c97d: xor rax, rdx
    rax = t329;

    // 0x140c9c980: imul rax, rdi
    rax = t330;

    // 0x140c9c984: xor rax, rsi
    rax = t331;

    // 0x140c9c991: mov rdx, r15
    rdx = v9670;

    // 0x140c9c994: xor rdx, r8
    rdx = t332;

    // 0x140c9c997: imul rdx, r8
    rdx = t333;

    // 0x140c9c99b: mov rcx, rdx
    rcx = v9892;

    // 0x140c9c99e: shr rcx, 0x3c
    rcx = t334;

    // 0x140c9c9a2: mov rdi, rdx
    rdi = v9892;

    // 0x140c9c9a5: shr rdi, 0x20
    rdi = t335;

    // 0x140c9c9a9: shr rdi, cl
    rdi = t336;

    // 0x140c9c9b6: xor rcx, rax
    rcx = t337;

    // 0x140c9c9b9: or rcx, r11
    rcx = t338;

    // 0x140c9c9bc: xor rdi, rdx
    rdi = t339;

    // 0x140c9c9bf: imul rdi, r8
    rdi = t340;

    // 0x140c9c9c3: xor rdi, rsi
    rdi = t341;

    // 0x140c9c9d0: xor rax, rdi
    rax = t342;

    // 0x140c9c9d3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7817;

    // 0x140c9c9d7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7850;

    // 0x140c9c9e8: or rax, rcx
    rax = t343;

    // 0x140c9c9eb: sete dl
    rdx = t344;

    // 0x140c9c9f0: mov r8, rdi
    r8 = v9997;

    // 0x140c9c9fd: xor r15, rax
    r15 = t345;

    // 0x140c9ca00: imul r15, rax
    r15 = t346;

    // 0x140c9ca04: mov rcx, r15
    rcx = v10015;

    // 0x140c9ca07: shr rcx, 0x3c
    rcx = t347;

    // 0x140c9ca0b: mov rdi, r15
    rdi = v10015;

    // 0x140c9ca0e: shr rdi, 0x20
    rdi = t348;

    // 0x140c9ca12: shr rdi, cl
    rdi = t349;

    // 0x140c9ca15: xor rdi, r15
    rdi = t350;

    // 0x140c9ca18: imul rdi, rax
    rdi = t351;

    // 0x140c9ca1c: xor rdi, rsi
    rdi = t352;

    // 0x140c9ca1f: sub rdi, r13
    rdi = t353;

    // 0x140c9ca22: sub rdi, r14
    rdi = t354;

    // 0x140c9ca25: sub rdi, rbx
    rdi = v10070;

    // 0x140c9ca28: sub rdi, r9
    rdi = v10078;

    // 0x140c9ca35: add rax, rdi
    rax = t355;

    // 0x140c9ca38: add r10, qword ptr [rbp - 0x48]
    r10 = t356;

    // 0x140c9ca3c: add r10, qword ptr [rbp - 0x28]
    r10 = v10104;

    // 0x140c9ca40: add r10, qword ptr [rbp - 0x50]
    r10 = t357;

    // 0x140c9ca44: add r10, r9
    r10 = v10120;

    // 0x140c9ca51: add rcx, r10
    rcx = t358;

    // 0x140c9ca58: add rcx, rax
    rcx = v10138;

    // 0x140c9ca5b: mov r9, rcx
    r9 = v10150;

    // 0x140c9ca62: or r8, r11
    r8 = v9975;

    // 0x140c9ca65: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7817;

    // 0x140c9ca6f: mov rsi, r12
    rsi = v8940;

    // 0x140c9ca75: mov rax, qword ptr [rbp - 0x70]
    rax = v8821;

    // 0x140c9ca79: sub rax, rsi
    rax = v10204;

    // 0x140c9ca7c: mov dil, byte ptr [rbp - 2]
    rdi = t359;

    // 0x140c9ca90: or r13, r8
    r13 = v10171;

    // 0x140c9ca93: mov r10, r8
    r10 = v10171;

    // 0x140c9ca96: or r13, qword ptr [rbp - 0x10]
    r13 = v9606;

    // 0x140c9ca9e: add rax, rsi
    rax = v10197;

    // 0x140c9caa1: mov rdx, rax
    rdx = v10256;

    // 0x140c9caae: mov rax, qword ptr [rbp - 0xb8]
    rax = v8526;

    // 0x140c9cab5: imul rsi, rax
    rsi = t360;

    // 0x140c9cab9: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8545;

    // 0x140c9cac4: add r8, rsi
    r8 = v10270;

    // 0x140c9cac7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9542;

    // 0x140c9cacf: mov r15, qword ptr [rbp - 0x78]
    r15 = v6984;

    // 0x140c9cae9: or rcx, r10
    rcx = v10243;

    // 0x140c9cb08: add rcx, rsi
    rcx = v10374;

    // 0x140c9cb0b: imul rcx, qword ptr [rbp - 0x40]
    rcx = t361;

    // 0x140c9cb14: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8834;

    // 0x140c9cb1b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8914;

    // 0x140c9cb1f: sub rcx, rsi
    rcx = v10399;

    // 0x140c9cb26: add rcx, rsi
    rcx = v10401;

    // 0x140c9cb2d: mov rcx, r12
    rcx = v8940;

    // 0x140c9cb30: mov r9, qword ptr [rbp - 0x90]
    r9 = v8860;

    // 0x140c9cb37: or rcx, r9
    rcx = v10436;

    // 0x140c9cb3a: lea rsi, [r12 + r9]
    rsi = v10436;

    // 0x140c9cb3e: mov rdi, rsi
    rdi = v10445;

    // 0x140c9cb44: mov rcx, r9
    rcx = v10436;

    // 0x140c9cb51: and rcx, r8
    rcx = t362;

    // 0x140c9cb54: and rdi, r8
    rdi = t363;

    // 0x140c9cb5b: shr r9, 0x26
    r9 = t364;

    // 0x140c9cb62: or ebx, r9d
    rbx = t365;

    // 0x140c9cb68: adc r12d, r9d
    r12 = t366;

    // 0x140c9cb71: sbb r12d, ebx
    r12 = t367;

    // 0x140c9cb74: shl r12, 0x26
    r12 = t368;

    // 0x140c9cb78: or r12, rsi
    r12 = v10540;

    // 0x140c9cb7b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8847;

    // 0x140c9cb82: sub rcx, r12
    rcx = t369;

    // 0x140c9cb89: add rcx, r12
    rcx = v10547;

    // 0x140c9cb93: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8873;

    // 0x140c9cb9a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8899;

    // 0x140c9cba1: sub rsi, rcx
    rsi = t370;

    // 0x140c9cba8: add rsi, rcx
    rsi = v10587;

    // 0x140c9cbbc: sub rcx, qword ptr [rbp - 0x38]
    rcx = t371;

    // 0x140c9cbc0: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8772;

    // 0x140c9cbc7: imul rcx, r8
    rcx = v10624;

    // 0x140c9cbcb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9136;

    // 0x140c9cbd2: sub rsi, rcx
    rsi = t372;

    // 0x140c9cbdf: add rdi, rsi
    rdi = t373;

    // 0x140c9cbe2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9098;

    // 0x140c9cbea: or rsi, r8
    rsi = v10632;

    // 0x140c9cbfb: mov rbx, rax
    rbx = v10268;

    // 0x140c9cbfe: imul r8, rax
    r8 = t374;

    // 0x140c9cc02: mov r10, rsi
    r10 = v10664;

    // 0x140c9cc05: imul r10, rax
    r10 = v10268;

    // 0x140c9cc13: mov rax, r10
    rax = v10683;

    // 0x140c9cc16: imul rax, rdx
    rax = t375;

    // 0x140c9cc1a: add rax, r8
    rax = t376;

    // 0x140c9cc27: imul r8, rsi
    r8 = v10703;

    // 0x140c9cc35: imul rsi, r9
    rsi = v10709;

    // 0x140c9cc46: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9429;

    // 0x140c9cc4a: imul r9, rdx
    r9 = v10717;

    // 0x140c9cc5e: mov r12, qword ptr [rbp - 0x10]
    r12 = v9606;

    // 0x140c9cc66: or r12, rdx
    r12 = v10725;

    // 0x140c9cc69: imul r10, r14
    r10 = t377;

    // 0x140c9cc77: imul r14, rbx
    r14 = t378;

    // 0x140c9cc7b: add r14, r10
    r14 = t379;

    // 0x140c9cc7e: imul r14, r12
    r14 = v10772;

    // 0x140c9cc8c: imul rbx, rdx
    rbx = t380;

    // 0x140c9cc90: add rbx, r10
    rbx = t381;

    // 0x140c9cc93: add rax, r14
    rax = t382;

    // 0x140c9cc96: sub rbx, r14
    rbx = t383;

    // 0x140c9cc99: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10243;

    // 0x140c9cca1: add rbx, rax
    rbx = v10798;

    // 0x140c9ccab: mov rax, qword ptr [rbp - 0xd8]
    rax = v8886;

    // 0x140c9ccb2: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8944;

    // 0x140c9ccb9: sub rax, r10
    rax = v10839;

    // 0x140c9ccc0: add rax, r10
    rax = v10841;

    // 0x140c9ccca: add rcx, qword ptr [rbp - 0x48]
    rcx = t384;

    // 0x140c9ccd8: add rax, rcx
    rax = t385;

    // 0x140c9ccdb: add rax, rdi
    rax = v10884;

    // 0x140c9cce5: sub rsi, r11
    rsi = v10731;

    // 0x140c9cd03: add r8, r11
    r8 = v10941;

    // 0x140c9cd06: add r8, rax
    r8 = v10949;

    // 0x140c9cd16: add rax, qword ptr [rbp - 0x28]
    rax = t386;

    // 0x140c9cd1a: mov r12, r15
    r12 = v10297;

    // 0x140c9cd24: pop rbp
    rbp = v7718;

    // 0x140447b27: mov rsp, r12
    rsp = v10983;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10264;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10280;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10384;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10415;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7049;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10568;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7062;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6482;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10603;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7086;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10820;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7242;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10855;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11017;

    // 0x14014ff7b: mov rax, rcx
    rax = v11011;

    // 0x14014ff88: mov r10, rsi
    r10 = v11145;

    // 0x14014ff8b: imul r10, r8
    r10 = t387;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11153;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t388;

    // 0x14014ff96: mov rcx, r10
    rcx = v11153;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t389;

    // 0x14014ff9d: shr rbx, cl
    rbx = t390;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11067;

    // 0x14014ffa3: xor rbx, r10
    rbx = t391;

    // 0x14014ffa6: imul rbx, r8
    rbx = t392;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t393;

    // 0x14014ffb1: or rax, r9
    rax = v11041;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t394;

    // 0x14014ffc9: neg rcx
    rcx = t395;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t396;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t397;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t398;

    // 0x14014fff8: imul rdx, rbx
    rdx = t399;

    // 0x140150003: sub r9, rdx
    r9 = t400;

    // 0x140150006: mov rdx, rax
    rdx = v11209;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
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
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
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
    *(uint8_t*)0x7fff001fee97 = t415;
    *(uint8_t*)0x7fff001fee96 = t416;
    *(uint8_t*)0x7fff001fee95 = t417;
    *(uint8_t*)0x7fff001fee94 = t418;
    *(uint8_t*)0x7fff001fee93 = t419;
    *(uint8_t*)0x7fff001fee92 = t420;
    *(uint8_t*)0x7fff001fee91 = t421;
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
    *(uint8_t*)0x7fff001feecf = t422;
    *(uint8_t*)0x7fff001feece = t423;
    *(uint8_t*)0x7fff001feecd = t424;
    *(uint8_t*)0x7fff001feecc = t425;
    *(uint8_t*)0x7fff001feecb = t426;
    *(uint8_t*)0x7fff001feeca = t427;
    *(uint8_t*)0x7fff001feec9 = t428;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t429;
    *(uint8_t*)0x7fff001fee26 = t430;
    *(uint8_t*)0x7fff001fee25 = t431;
    *(uint8_t*)0x7fff001fee24 = t432;
    *(uint8_t*)0x7fff001fee23 = t433;
    *(uint8_t*)0x7fff001fee22 = t434;
    *(uint8_t*)0x7fff001fee21 = t435;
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
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t443;
    *(uint8_t*)0x7fff001fef3e = t444;
    *(uint8_t*)0x7fff001fef3d = t445;
    *(uint8_t*)0x7fff001fef3c = t446;
    *(uint8_t*)0x7fff001fef3b = t447;
    *(uint8_t*)0x7fff001fef3a = t448;
    *(uint8_t*)0x7fff001fef39 = t449;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t450;
    *(uint8_t*)0x7fff001fef46 = t451;
    *(uint8_t*)0x7fff001fef45 = t452;
    *(uint8_t*)0x7fff001fef44 = t453;
    *(uint8_t*)0x7fff001fef43 = t454;
    *(uint8_t*)0x7fff001fef42 = t455;
    *(uint8_t*)0x7fff001fef41 = t456;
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
    *(uint8_t*)0x7fff001fef67 = t457;
    *(uint8_t*)0x7fff001fef66 = t458;
    *(uint8_t*)0x7fff001fef65 = t459;
    *(uint8_t*)0x7fff001fef64 = t460;
    *(uint8_t*)0x7fff001fef63 = t461;
    *(uint8_t*)0x7fff001fef62 = t462;
    *(uint8_t*)0x7fff001fef61 = t463;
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
    *(uint8_t*)0x7fff001fef97 = t464;
    *(uint8_t*)0x7fff001fef96 = t465;
    *(uint8_t*)0x7fff001fef95 = t466;
    *(uint8_t*)0x7fff001fef94 = t467;
    *(uint8_t*)0x7fff001fef93 = t468;
    *(uint8_t*)0x7fff001fef92 = t469;
    *(uint8_t*)0x7fff001fef91 = t470;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t471;
    *(uint8_t*)0x7fff001fef9e = t472;
    *(uint8_t*)0x7fff001fef9d = t473;
    *(uint8_t*)0x7fff001fef9c = t474;
    *(uint8_t*)0x7fff001fef9b = t475;
    *(uint8_t*)0x7fff001fef9a = t476;
    *(uint8_t*)0x7fff001fef99 = t477;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t478;
    *(uint8_t*)0x7fff001fefb6 = t479;
    *(uint8_t*)0x7fff001fefb5 = t480;
    *(uint8_t*)0x7fff001fefb4 = t481;
    *(uint8_t*)0x7fff001fefb3 = t482;
    *(uint8_t*)0x7fff001fefb2 = t483;
    *(uint8_t*)0x7fff001fefb1 = t484;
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

    // 0x140465f50: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14150132c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14150133d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141981b97: push rbp
    *(uint8_t*)0x7fff001fee37 = t457;
    *(uint8_t*)0x7fff001fee36 = t458;
    *(uint8_t*)0x7fff001fee35 = t459;
    *(uint8_t*)0x7fff001fee34 = t460;
    *(uint8_t*)0x7fff001fee33 = t461;
    *(uint8_t*)0x7fff001fee32 = t462;
    *(uint8_t*)0x7fff001fee31 = t463;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141981ba7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141981bbd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x61b44a4d8b72c665;

    // 0x141981bd1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x61b44a4d8b72c666;

    // 0x141981bfa: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2840;

    // 0x141981c86: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x141981cda: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v2917;

    // 0x141981d19: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t492;
    *(uint8_t*)0x7fff001fedee = t493;
    *(uint8_t*)0x7fff001feded = t494;
    *(uint8_t*)0x7fff001fedec = t495;
    *(uint8_t*)0x7fff001fedeb = t496;
    *(uint8_t*)0x7fff001fedea = t497;
    *(uint8_t*)0x7fff001fede9 = t498;
    *(uint64_t*)0x7fff001fede8 = v3182;

    // 0x141981d5f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t499;
    *(uint8_t*)0x7fff001fedf6 = t500;
    *(uint8_t*)0x7fff001fedf5 = t501;
    *(uint8_t*)0x7fff001fedf4 = t502;
    *(uint8_t*)0x7fff001fedf3 = t503;
    *(uint8_t*)0x7fff001fedf2 = t504;
    *(uint8_t*)0x7fff001fedf1 = t505;
    *(uint64_t*)0x7fff001fedf0 = v3269;

    // 0x141981d67: and edi, esi
    *(bytes<0>*)<sym> = t506;

    // 0x141981d79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe5289190cd590044;

    // 0x141981db3: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t507;
    *(uint8_t*)0x7fff001fed1e = t508;
    *(uint8_t*)0x7fff001fed1d = t509;
    *(uint8_t*)0x7fff001fed1c = t510;
    *(uint8_t*)0x7fff001fed1b = t511;
    *(uint8_t*)0x7fff001fed1a = t512;
    *(uint8_t*)0x7fff001fed19 = t513;
    *(uint64_t*)0x7fff001fed18 = v3381;

    // 0x141981df1: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t514;
    *(uint8_t*)0x7fff001fed2e = t515;
    *(uint8_t*)0x7fff001fed2d = t516;
    *(uint8_t*)0x7fff001fed2c = t517;
    *(uint8_t*)0x7fff001fed2b = t518;
    *(uint8_t*)0x7fff001fed2a = t519;
    *(uint8_t*)0x7fff001fed29 = t520;
    *(uint64_t*)0x7fff001fed28 = v3451;

    // 0x141981dfe: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x141981e06: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3491;

    // 0x141981e11: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3506;

    // 0x141981e2f: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x845a4cd3fdfce0b6;

    // 0x141981e3f: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x845a4cd3fdfce0b5;

    // 0x141981e53: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3564;

    // 0x141981e5e: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t521;
    *(uint8_t*)0x7fff001fee2e = t522;
    *(uint8_t*)0x7fff001fee2d = t523;
    *(uint8_t*)0x7fff001fee2c = t524;
    *(uint8_t*)0x7fff001fee2b = t525;
    *(uint8_t*)0x7fff001fee2a = t526;
    *(uint8_t*)0x7fff001fee29 = t527;
    *(uint64_t*)0x7fff001fee28 = v3577;

    // 0x141981e66: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t528;
    *(uint8_t*)0x7fff001fee06 = t529;
    *(uint8_t*)0x7fff001fee05 = t530;
    *(uint8_t*)0x7fff001fee04 = t531;
    *(uint8_t*)0x7fff001fee03 = t532;
    *(uint8_t*)0x7fff001fee02 = t533;
    *(uint8_t*)0x7fff001fee01 = t534;
    *(uint64_t*)0x7fff001fee00 = v3590;

    // 0x141981e6e: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t535;
    *(uint8_t*)0x7fff001fed96 = t536;
    *(uint8_t*)0x7fff001fed95 = t537;
    *(uint8_t*)0x7fff001fed94 = t538;
    *(uint8_t*)0x7fff001fed93 = t539;
    *(uint8_t*)0x7fff001fed92 = t540;
    *(uint8_t*)0x7fff001fed91 = t541;
    *(uint64_t*)0x7fff001fed90 = v3603;

    // 0x141981e7c: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t542;
    *(uint8_t*)0x7fff001fed26 = t543;
    *(uint8_t*)0x7fff001fed25 = t544;
    *(uint8_t*)0x7fff001fed24 = t545;
    *(uint8_t*)0x7fff001fed23 = t546;
    *(uint8_t*)0x7fff001fed22 = t547;
    *(uint8_t*)0x7fff001fed21 = t548;
    *(uint64_t*)0x7fff001fed20 = v3616;

    // 0x141981e8a: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3629;

    // 0x141981e9f: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t549;
    *(uint8_t*)0x7fff001fedfe = t550;
    *(uint8_t*)0x7fff001fedfd = t551;
    *(uint8_t*)0x7fff001fedfc = t552;
    *(uint8_t*)0x7fff001fedfb = t553;
    *(uint8_t*)0x7fff001fedfa = t554;
    *(uint8_t*)0x7fff001fedf9 = t555;
    *(uint64_t*)0x7fff001fedf8 = v3644;

    // 0x141981eaa: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t556;
    *(uint8_t*)0x7fff001fede6 = t557;
    *(uint8_t*)0x7fff001fede5 = t558;
    *(uint8_t*)0x7fff001fede4 = t559;
    *(uint8_t*)0x7fff001fede3 = t560;
    *(uint8_t*)0x7fff001fede2 = t561;
    *(uint8_t*)0x7fff001fede1 = t562;
    *(uint64_t*)0x7fff001fede0 = v3657;

    // 0x141981eb5: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t563;
    *(uint8_t*)0x7fff001fee16 = t564;
    *(uint8_t*)0x7fff001fee15 = t565;
    *(uint8_t*)0x7fff001fee14 = t566;
    *(uint8_t*)0x7fff001fee13 = t567;
    *(uint8_t*)0x7fff001fee12 = t568;
    *(uint8_t*)0x7fff001fee11 = t569;
    *(uint64_t*)0x7fff001fee10 = v3670;

    // 0x141981ec0: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t570;
    *(uint8_t*)0x7fff001fedae = t571;
    *(uint8_t*)0x7fff001fedad = t572;
    *(uint8_t*)0x7fff001fedac = t573;
    *(uint8_t*)0x7fff001fedab = t574;
    *(uint8_t*)0x7fff001fedaa = t575;
    *(uint8_t*)0x7fff001feda9 = t576;
    *(uint64_t*)0x7fff001feda8 = v3683;

    // 0x141981ece: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t577;
    *(uint8_t*)0x7fff001fecf6 = t578;
    *(uint8_t*)0x7fff001fecf5 = t579;
    *(uint8_t*)0x7fff001fecf4 = t580;
    *(uint8_t*)0x7fff001fecf3 = t581;
    *(uint8_t*)0x7fff001fecf2 = t582;
    *(uint8_t*)0x7fff001fecf1 = t583;
    *(uint64_t*)0x7fff001fecf0 = v3696;

    // 0x141981ed9: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3709;

    // 0x141981efd: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xc7;
    *(uint8_t*)0x7fff001fed06 = 0x91;
    *(uint8_t*)0x7fff001fed05 = 0xce;
    *(uint8_t*)0x7fff001fed04 = 0xad;
    *(uint8_t*)0x7fff001fed03 = 0x46;
    *(uint8_t*)0x7fff001fed02 = 0x68;
    *(uint8_t*)0x7fff001fed01 = 0x6a;
    *(uint64_t*)0x7fff001fed00 = v3753;

    // 0x141981f21: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x86;
    *(uint8_t*)0x7fff001fed16 = 0x1b;
    *(uint8_t*)0x7fff001fed15 = 0xb8;
    *(uint8_t*)0x7fff001fed14 = 0x3f;
    *(uint8_t*)0x7fff001fed13 = 0xad;
    *(uint8_t*)0x7fff001fed12 = 0xea;
    *(uint8_t*)0x7fff001fed11 = 0xf3;
    *(uint64_t*)0x7fff001fed10 = v3791;

    // 0x141981f5b: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t584;
    *(uint8_t*)0x7fff001fed0e = t585;
    *(uint8_t*)0x7fff001fed0d = t586;
    *(uint8_t*)0x7fff001fed0c = t587;
    *(uint8_t*)0x7fff001fed0b = t588;
    *(uint8_t*)0x7fff001fed0a = t589;
    *(uint8_t*)0x7fff001fed09 = t590;
    *(uint64_t*)0x7fff001fed08 = v3861;

    // 0x141981fca: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3642;

    // 0x14198201f: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4094;

    // 0x141982065: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4174;

    // 0x14198207b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t591;
    *(uint8_t*)0x7fff001fedd6 = t592;
    *(uint8_t*)0x7fff001fedd5 = t593;
    *(uint8_t*)0x7fff001fedd4 = t594;
    *(uint8_t*)0x7fff001fedd3 = t595;
    *(uint8_t*)0x7fff001fedd2 = t596;
    *(uint8_t*)0x7fff001fedd1 = t597;
    *(uint64_t*)0x7fff001fedd0 = v4203;

    // 0x14198216f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4490;

    // 0x141982194: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4533;

    // 0x141982292: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1419822ac: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4868;

    // 0x1419822f8: cmp r11, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x141982337: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t599;
    *(uint8_t*)0x7fff001fed46 = t600;
    *(uint8_t*)0x7fff001fed45 = t601;
    *(uint8_t*)0x7fff001fed44 = t602;
    *(uint8_t*)0x7fff001fed43 = t603;
    *(uint8_t*)0x7fff001fed42 = t604;
    *(uint8_t*)0x7fff001fed41 = t605;
    *(uint64_t*)0x7fff001fed40 = v5035;

    // 0x1419824aa: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t606;
    *(uint8_t*)0x7fff001fed66 = t607;
    *(uint8_t*)0x7fff001fed65 = t608;
    *(uint8_t*)0x7fff001fed64 = t609;
    *(uint8_t*)0x7fff001fed63 = t610;
    *(uint8_t*)0x7fff001fed62 = t611;
    *(uint8_t*)0x7fff001fed61 = t612;
    *(uint64_t*)0x7fff001fed60 = v5450;

    // 0x1419824ee: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t613;
    *(uint8_t*)0x7fff001fed76 = t614;
    *(uint8_t*)0x7fff001fed75 = t615;
    *(uint8_t*)0x7fff001fed74 = t616;
    *(uint8_t*)0x7fff001fed73 = t617;
    *(uint8_t*)0x7fff001fed72 = t618;
    *(uint8_t*)0x7fff001fed71 = t619;
    *(uint64_t*)0x7fff001fed70 = v5550;

    // 0x141982502: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5348;

    // 0x141982510: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5596;

    // 0x141982533: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v5394;

    // 0x141982544: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t620;
    *(uint8_t*)0x7fff001fee2e = t621;
    *(uint8_t*)0x7fff001fee2d = t622;
    *(uint8_t*)0x7fff001fee2c = t623;
    *(uint8_t*)0x7fff001fee2b = t624;
    *(uint8_t*)0x7fff001fee2a = t625;
    *(uint8_t*)0x7fff001fee29 = t626;
    *(uint64_t*)0x7fff001fee28 = v5662;

    // 0x141982564: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t627;
    *(uint8_t*)0x7fff001fee06 = t628;
    *(uint8_t*)0x7fff001fee05 = t629;
    *(uint8_t*)0x7fff001fee04 = t630;
    *(uint8_t*)0x7fff001fee03 = t631;
    *(uint8_t*)0x7fff001fee02 = t632;
    *(uint8_t*)0x7fff001fee01 = t633;
    *(uint64_t*)0x7fff001fee00 = v5695;

    // 0x141982701: and edx, edi
    *(bytes<0>*)<sym> = t634;

    // 0x141982703: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v5693;

    // 0x14198272a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t635;
    *(uint8_t*)0x7fff001fee0e = t636;
    *(uint8_t*)0x7fff001fee0d = t637;
    *(uint8_t*)0x7fff001fee0c = t638;
    *(uint8_t*)0x7fff001fee0b = t639;
    *(uint8_t*)0x7fff001fee0a = t640;
    *(uint8_t*)0x7fff001fee09 = t641;
    *(uint64_t*)0x7fff001fee08 = v6176;

    // 0x14198278b: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v5377;

    // 0x1419827a7: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t642;
    *(uint8_t*)0x7fff001fee1e = t643;
    *(uint8_t*)0x7fff001fee1d = t644;
    *(uint8_t*)0x7fff001fee1c = t645;
    *(uint8_t*)0x7fff001fee1b = t646;
    *(uint8_t*)0x7fff001fee1a = t647;
    *(uint8_t*)0x7fff001fee19 = t648;
    *(uint64_t*)0x7fff001fee18 = v6343;

    // 0x1419827c7: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6374;

    // 0x141982867: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6549;

    // 0x141982872: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t649;
    *(uint8_t*)0x7fff001fede6 = t650;
    *(uint8_t*)0x7fff001fede5 = t651;
    *(uint8_t*)0x7fff001fede4 = t652;
    *(uint8_t*)0x7fff001fede3 = t653;
    *(uint8_t*)0x7fff001fede2 = t654;
    *(uint8_t*)0x7fff001fede1 = t655;
    *(uint64_t*)0x7fff001fede0 = v6571;

    // 0x1419828c6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6661;

    // 0x141982907: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14198291a: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141982920: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x72a32b6b;

    // 0x14198294e: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v6884;

    // 0x141982952: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141982970: mov qword ptr [rsi + r12], rbx
    *(uint8_t*)0x7fff001fecdf = 0x86;
    *(uint8_t*)0x7fff001fecde = 0x1b;
    *(uint8_t*)0x7fff001fecdd = 0xb8;
    *(uint8_t*)0x7fff001fecdc = 0x3f;
    *(uint8_t*)0x7fff001fecdb = 0xad;
    *(uint8_t*)0x7fff001fecda = 0xea;
    *(uint8_t*)0x7fff001fecd9 = 0xf3;
    *(uint64_t*)0x7fff001fecd8 = v6916;

    // 0x14198297a: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198298d: cmp r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x23ef694c;

    // 0x14198299f: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t656;
    *(uint8_t*)0x7fff001fee46 = t657;
    *(uint8_t*)0x7fff001fee45 = t658;
    *(uint8_t*)0x7fff001fee44 = t659;
    *(uint8_t*)0x7fff001fee43 = t660;
    *(uint8_t*)0x7fff001fee42 = t661;
    *(uint8_t*)0x7fff001fee41 = t662;
    *(uint64_t*)0x7fff001fee40 = v6986;

    // 0x1419829a7: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t663;
    *(uint8_t*)0x7fff001fee4e = t664;
    *(uint8_t*)0x7fff001fee4d = t665;
    *(uint8_t*)0x7fff001fee4c = t666;
    *(uint8_t*)0x7fff001fee4b = t667;
    *(uint8_t*)0x7fff001fee4a = t668;
    *(uint8_t*)0x7fff001fee49 = t669;
    *(uint64_t*)0x7fff001fee48 = v6999;

    // 0x1419829b0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t670;
    *(uint8_t*)0x7fff001fee76 = t671;
    *(uint8_t*)0x7fff001fee75 = t672;
    *(uint8_t*)0x7fff001fee74 = t673;
    *(uint8_t*)0x7fff001fee73 = t674;
    *(uint8_t*)0x7fff001fee72 = t675;
    *(uint8_t*)0x7fff001fee71 = t676;
    *(uint64_t*)0x7fff001fee70 = v7012;

    // 0x1419829b5: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t677;
    *(uint8_t*)0x7fff001fee8e = t678;
    *(uint8_t*)0x7fff001fee8d = t679;
    *(uint8_t*)0x7fff001fee8c = t680;
    *(uint8_t*)0x7fff001fee8b = t681;
    *(uint8_t*)0x7fff001fee8a = t682;
    *(uint8_t*)0x7fff001fee89 = t683;
    *(uint64_t*)0x7fff001fee88 = v6040;

    // 0x1419829be: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t684;
    *(uint8_t*)0x7fff001fee96 = t685;
    *(uint8_t*)0x7fff001fee95 = t686;
    *(uint8_t*)0x7fff001fee94 = t687;
    *(uint8_t*)0x7fff001fee93 = t688;
    *(uint8_t*)0x7fff001fee92 = t689;
    *(uint8_t*)0x7fff001fee91 = t690;
    *(uint64_t*)0x7fff001fee90 = v7036;

    // 0x1419829c7: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t691;
    *(uint8_t*)0x7fff001feece = t692;
    *(uint8_t*)0x7fff001feecd = t693;
    *(uint8_t*)0x7fff001feecc = t694;
    *(uint8_t*)0x7fff001feecb = t695;
    *(uint8_t*)0x7fff001feeca = t696;
    *(uint8_t*)0x7fff001feec9 = t697;
    *(uint64_t*)0x7fff001feec8 = v7049;

    // 0x1419829d3: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7062;

    // 0x1419829db: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t698;
    *(uint8_t*)0x7fff001fef3e = t699;
    *(uint8_t*)0x7fff001fef3d = t700;
    *(uint8_t*)0x7fff001fef3c = t701;
    *(uint8_t*)0x7fff001fef3b = t702;
    *(uint8_t*)0x7fff001fef3a = t703;
    *(uint8_t*)0x7fff001fef39 = t704;
    *(uint64_t*)0x7fff001fef38 = v6482;

    // 0x1419829e7: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t705;
    *(uint8_t*)0x7fff001fef66 = t706;
    *(uint8_t*)0x7fff001fef65 = t707;
    *(uint8_t*)0x7fff001fef64 = t708;
    *(uint8_t*)0x7fff001fef63 = t709;
    *(uint8_t*)0x7fff001fef62 = t710;
    *(uint8_t*)0x7fff001fef61 = t711;
    *(uint64_t*)0x7fff001fef60 = v7086;

    // 0x141982a48: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t712;
    *(uint8_t*)0x7fff001fef96 = t713;
    *(uint8_t*)0x7fff001fef95 = t714;
    *(uint8_t*)0x7fff001fef94 = t715;
    *(uint8_t*)0x7fff001fef93 = t716;
    *(uint8_t*)0x7fff001fef92 = t717;
    *(uint8_t*)0x7fff001fef91 = t718;
    *(uint64_t*)0x7fff001fef90 = v7207;

    // 0x141982a69: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t719;
    *(uint8_t*)0x7fff001fef9e = t720;
    *(uint8_t*)0x7fff001fef9d = t721;
    *(uint8_t*)0x7fff001fef9c = t722;
    *(uint8_t*)0x7fff001fef9b = t723;
    *(uint8_t*)0x7fff001fef9a = t724;
    *(uint8_t*)0x7fff001fef99 = t725;
    *(uint64_t*)0x7fff001fef98 = v7242;

    // 0x141982aa9: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t726;
    *(uint8_t*)0x7fff001fefb6 = t727;
    *(uint8_t*)0x7fff001fefb5 = t728;
    *(uint8_t*)0x7fff001fefb4 = t729;
    *(uint8_t*)0x7fff001fefb3 = t730;
    *(uint8_t*)0x7fff001fefb2 = t731;
    *(uint8_t*)0x7fff001fefb1 = t732;
    *(uint64_t*)0x7fff001fefb0 = v7305;

    // 0x141982b55: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t733;
    *(uint8_t*)0x7fff001fefde = t734;
    *(uint8_t*)0x7fff001fefdd = t735;
    *(uint8_t*)0x7fff001fefdc = t736;
    *(uint8_t*)0x7fff001fefdb = t737;
    *(uint8_t*)0x7fff001fefda = t738;
    *(uint8_t*)0x7fff001fefd9 = t739;
    *(uint64_t*)0x7fff001fefd8 = v7488;

    // 0x141982b75: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7521;

    // 0x140c9c236: push rbp
    *(uint8_t*)0x7fff001fee37 = t740;
    *(uint8_t*)0x7fff001fee36 = t741;
    *(uint8_t*)0x7fff001fee35 = t742;
    *(uint8_t*)0x7fff001fee34 = t743;
    *(uint8_t*)0x7fff001fee33 = t744;
    *(uint8_t*)0x7fff001fee32 = t745;
    *(uint8_t*)0x7fff001fee31 = t746;
    *(uint64_t*)0x7fff001fee30 = v7718;

    // 0x140c9c246: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t747;
    *(uint8_t*)0x7fff001fedf6 = t748;
    *(uint8_t*)0x7fff001fedf5 = t749;
    *(uint8_t*)0x7fff001fedf4 = t750;
    *(uint8_t*)0x7fff001fedf3 = t751;
    *(uint8_t*)0x7fff001fedf2 = t752;
    *(uint8_t*)0x7fff001fedf1 = t753;
    *(uint64_t*)0x7fff001fedf0 = v7745;

    // 0x140c9c27f: cmp rsi, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x140c9c282: adc edx, eax
    *(bytes<0>*)<sym> = t755;

    // 0x140c9c29f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfffbc7537805eeea;

    // 0x140c9c2a8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7850;

    // 0x140c9c2b6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x20f5c0d05bcd2b6a;

    // 0x140c9c2cf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x20f5c0d05bcd2b69;

    // 0x140c9c2d5: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140c9c3cf: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v8171;

    // 0x140c9c428: cmp r11, rax
    *(bytes<0>*)<sym> = t756;

    // 0x140c9c433: and eax, r9d
    *(bytes<0>*)<sym> = t757;

    // 0x140c9c43d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t758;
    *(uint8_t*)0x7fff001fedfe = t759;
    *(uint8_t*)0x7fff001fedfd = t760;
    *(uint8_t*)0x7fff001fedfc = t761;
    *(uint8_t*)0x7fff001fedfb = t762;
    *(uint8_t*)0x7fff001fedfa = t763;
    *(uint8_t*)0x7fff001fedf9 = t764;
    *(uint64_t*)0x7fff001fedf8 = v8297;

    // 0x140c9c49d: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v8323;

    // 0x140c9c4ce: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x95;
    *(uint8_t*)0x7fff001fee16 = 0xf4;
    *(uint8_t*)0x7fff001fee15 = 0x46;
    *(uint8_t*)0x7fff001fee14 = 0x31;
    *(uint8_t*)0x7fff001fee13 = 0xe6;
    *(uint8_t*)0x7fff001fee12 = 0xfe;
    *(uint8_t*)0x7fff001fee11 = 0x9f;
    *(uint64_t*)0x7fff001fee10 = v7817;

    // 0x140c9c4ec: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t765;
    *(uint8_t*)0x7fff001fedee = t766;
    *(uint8_t*)0x7fff001feded = t767;
    *(uint8_t*)0x7fff001fedec = t768;
    *(uint8_t*)0x7fff001fedeb = t769;
    *(uint8_t*)0x7fff001fedea = t770;
    *(uint8_t*)0x7fff001fede9 = t771;
    *(uint64_t*)0x7fff001fede8 = v8507;

    // 0x140c9c4f8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t772;
    *(uint8_t*)0x7fff001fed7e = t773;
    *(uint8_t*)0x7fff001fed7d = t774;
    *(uint8_t*)0x7fff001fed7c = t775;
    *(uint8_t*)0x7fff001fed7b = t776;
    *(uint8_t*)0x7fff001fed7a = t777;
    *(uint8_t*)0x7fff001fed79 = t778;
    *(uint64_t*)0x7fff001fed78 = v8526;

    // 0x140c9c512: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t779;
    *(uint8_t*)0x7fff001fed76 = t780;
    *(uint8_t*)0x7fff001fed75 = t781;
    *(uint8_t*)0x7fff001fed74 = t782;
    *(uint8_t*)0x7fff001fed73 = t783;
    *(uint8_t*)0x7fff001fed72 = t784;
    *(uint8_t*)0x7fff001fed71 = t785;
    *(uint64_t*)0x7fff001fed70 = v8545;

    // 0x140c9c525: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5098d5a7a8919556;

    // 0x140c9c5dd: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8772;

    // 0x140c9c608: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t786;
    *(uint8_t*)0x7fff001fedc6 = t787;
    *(uint8_t*)0x7fff001fedc5 = t788;
    *(uint8_t*)0x7fff001fedc4 = t789;
    *(uint8_t*)0x7fff001fedc3 = t790;
    *(uint8_t*)0x7fff001fedc2 = t791;
    *(uint8_t*)0x7fff001fedc1 = t792;
    *(uint64_t*)0x7fff001fedc0 = v8821;

    // 0x140c9c611: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t793;
    *(uint8_t*)0x7fff001fedae = t794;
    *(uint8_t*)0x7fff001fedad = t795;
    *(uint8_t*)0x7fff001fedac = t796;
    *(uint8_t*)0x7fff001fedab = t797;
    *(uint8_t*)0x7fff001fedaa = t798;
    *(uint8_t*)0x7fff001feda9 = t799;
    *(uint64_t*)0x7fff001feda8 = v8834;

    // 0x140c9c620: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t800;
    *(uint8_t*)0x7fff001fed96 = t801;
    *(uint8_t*)0x7fff001fed95 = t802;
    *(uint8_t*)0x7fff001fed94 = t803;
    *(uint8_t*)0x7fff001fed93 = t804;
    *(uint8_t*)0x7fff001fed92 = t805;
    *(uint8_t*)0x7fff001fed91 = t806;
    *(uint64_t*)0x7fff001fed90 = v8847;

    // 0x140c9c62f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t807;
    *(uint8_t*)0x7fff001feda6 = t808;
    *(uint8_t*)0x7fff001feda5 = t809;
    *(uint8_t*)0x7fff001feda4 = t810;
    *(uint8_t*)0x7fff001feda3 = t811;
    *(uint8_t*)0x7fff001feda2 = t812;
    *(uint8_t*)0x7fff001feda1 = t813;
    *(uint64_t*)0x7fff001feda0 = v8860;

    // 0x140c9c63e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t814;
    *(uint8_t*)0x7fff001fed86 = t815;
    *(uint8_t*)0x7fff001fed85 = t816;
    *(uint8_t*)0x7fff001fed84 = t817;
    *(uint8_t*)0x7fff001fed83 = t818;
    *(uint8_t*)0x7fff001fed82 = t819;
    *(uint8_t*)0x7fff001fed81 = t820;
    *(uint64_t*)0x7fff001fed80 = v8873;

    // 0x140c9c64d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t821;
    *(uint8_t*)0x7fff001fed5e = t822;
    *(uint8_t*)0x7fff001fed5d = t823;
    *(uint8_t*)0x7fff001fed5c = t824;
    *(uint8_t*)0x7fff001fed5b = t825;
    *(uint8_t*)0x7fff001fed5a = t826;
    *(uint8_t*)0x7fff001fed59 = t827;
    *(uint64_t*)0x7fff001fed58 = v8886;

    // 0x140c9c65c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t828;
    *(uint8_t*)0x7fff001fed8e = t829;
    *(uint8_t*)0x7fff001fed8d = t830;
    *(uint8_t*)0x7fff001fed8c = t831;
    *(uint8_t*)0x7fff001fed8b = t832;
    *(uint8_t*)0x7fff001fed8a = t833;
    *(uint8_t*)0x7fff001fed89 = t834;
    *(uint64_t*)0x7fff001fed88 = v8899;

    // 0x140c9c66b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8914;

    // 0x140c9c679: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v6984;

    // 0x140c9c68f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8944;

    // 0x140c9c6c8: mov qword ptr [rcx + r9], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8497;

    // 0x140c9c6e4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2f5e064c076a7995;

    // 0x140c9c717: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9098;

    // 0x140c9c728: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t835;
    *(uint8_t*)0x7fff001fed9e = t836;
    *(uint8_t*)0x7fff001fed9d = t837;
    *(uint8_t*)0x7fff001fed9c = t838;
    *(uint8_t*)0x7fff001fed9b = t839;
    *(uint8_t*)0x7fff001fed9a = t840;
    *(uint8_t*)0x7fff001fed99 = t841;
    *(uint64_t*)0x7fff001fed98 = v9136;

    // 0x140c9c7f7: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9368;

    // 0x140c9c804: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x50;

    // 0x140c9c825: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9429;

    // 0x140c9c830: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xdf;
    *(uint8_t*)0x7fff001fedd6 = 0x39;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xbe;
    *(uint8_t*)0x7fff001fedd3 = 0xef;
    *(uint8_t*)0x7fff001fedd2 = 0xe7;
    *(uint8_t*)0x7fff001fedd1 = 0xf7;
    *(uint64_t*)0x7fff001fedd0 = v9446;

    // 0x140c9c87a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0x76;
    *(uint8_t*)0x7fff001feddd = 0x78;
    *(uint8_t*)0x7fff001feddc = 0x66;
    *(uint8_t*)0x7fff001feddb = 0xb3;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9542;

    // 0x140c9c8af: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9606;

    // 0x140c9c901: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t842;
    *(uint8_t*)0x7fff001fede6 = t843;
    *(uint8_t*)0x7fff001fede5 = t844;
    *(uint8_t*)0x7fff001fede4 = t845;
    *(uint8_t*)0x7fff001fede3 = t846;
    *(uint8_t*)0x7fff001fede2 = t847;
    *(uint8_t*)0x7fff001fede1 = t848;
    *(uint64_t*)0x7fff001fede0 = v9714;

    // 0x140c9ca5e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t849;
    *(uint8_t*)0x7fff001fee0e = t850;
    *(uint8_t*)0x7fff001fee0d = t851;
    *(uint8_t*)0x7fff001fee0c = t852;
    *(uint8_t*)0x7fff001fee0b = t853;
    *(uint8_t*)0x7fff001fee0a = t854;
    *(uint8_t*)0x7fff001fee09 = t855;
    *(uint64_t*)0x7fff001fee08 = v10150;

    // 0x140c9cad3: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t856;
    *(uint8_t*)0x7fff001fee46 = t857;
    *(uint8_t*)0x7fff001fee45 = t858;
    *(uint8_t*)0x7fff001fee44 = t859;
    *(uint8_t*)0x7fff001fee43 = t860;
    *(uint8_t*)0x7fff001fee42 = t861;
    *(uint8_t*)0x7fff001fee41 = t862;
    *(uint64_t*)0x7fff001fee40 = v10158;

    // 0x140c9cad6: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10264;

    // 0x140c9cada: mov qword ptr [r15 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t863;
    *(uint8_t*)0x7fff001fee76 = t864;
    *(uint8_t*)0x7fff001fee75 = t865;
    *(uint8_t*)0x7fff001fee74 = t866;
    *(uint8_t*)0x7fff001fee73 = t867;
    *(uint8_t*)0x7fff001fee72 = t868;
    *(uint8_t*)0x7fff001fee71 = t869;
    *(uint64_t*)0x7fff001fee70 = v10280;

    // 0x140c9caec: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10243;

    // 0x140c9cb10: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t870;
    *(uint8_t*)0x7fff001fee8e = t871;
    *(uint8_t*)0x7fff001fee8d = t872;
    *(uint8_t*)0x7fff001fee8c = t873;
    *(uint8_t*)0x7fff001fee8b = t874;
    *(uint8_t*)0x7fff001fee8a = t875;
    *(uint8_t*)0x7fff001fee89 = t876;
    *(uint64_t*)0x7fff001fee88 = v10384;

    // 0x140c9cb29: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v10415;

    // 0x140c9cb62: or ebx, r9d
    *(bytes<0>*)<sym> = t877;

    // 0x140c9cb65: cmp rdi, rcx
    *(bytes<0>*)<sym> = t878;

    // 0x140c9cb68: adc r12d, r9d
    *(bytes<0>*)<sym> = t879;

    // 0x140c9cb6e: cmp rdi, rsi
    *(bytes<0>*)<sym> = v10468;

    // 0x140c9cb71: sbb r12d, ebx
    *(bytes<0>*)<sym> = t880;

    // 0x140c9cb8c: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t881;
    *(uint8_t*)0x7fff001fef2e = t882;
    *(uint8_t*)0x7fff001fef2d = t883;
    *(uint8_t*)0x7fff001fef2c = t884;
    *(uint8_t*)0x7fff001fef2b = t885;
    *(uint8_t*)0x7fff001fef2a = t886;
    *(uint8_t*)0x7fff001fef29 = t887;
    *(uint64_t*)0x7fff001fef28 = v10568;

    // 0x140c9cbab: mov qword ptr [r15 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t888;
    *(uint8_t*)0x7fff001fef46 = t889;
    *(uint8_t*)0x7fff001fef45 = t890;
    *(uint8_t*)0x7fff001fef44 = t891;
    *(uint8_t*)0x7fff001fef43 = t892;
    *(uint8_t*)0x7fff001fef42 = t893;
    *(uint8_t*)0x7fff001fef41 = t894;
    *(uint64_t*)0x7fff001fef40 = v10603;

    // 0x140c9cca4: mov qword ptr [r15 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t895;
    *(uint8_t*)0x7fff001fef96 = t896;
    *(uint8_t*)0x7fff001fef95 = t897;
    *(uint8_t*)0x7fff001fef94 = t898;
    *(uint8_t*)0x7fff001fef93 = t899;
    *(uint8_t*)0x7fff001fef92 = t900;
    *(uint8_t*)0x7fff001fef91 = t901;
    *(uint64_t*)0x7fff001fef90 = v10820;

    // 0x140c9ccc3: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10855;

    // 0x140c9ccde: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t902;
    *(uint8_t*)0x7fff001fefde = t903;
    *(uint8_t*)0x7fff001fefdd = t904;
    *(uint8_t*)0x7fff001fefdc = t905;
    *(uint8_t*)0x7fff001fefdb = t906;
    *(uint8_t*)0x7fff001fefda = t907;
    *(uint8_t*)0x7fff001fefd9 = t908;
    *(uint64_t*)0x7fff001fefd8 = v10892;

    // 0x140447b2a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x140447b2f;

    // 0x140447b37: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x140447b3b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v11023;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t909;
    *(uint8_t*)0x7fff001fefee = t910;
    *(uint8_t*)0x7fff001fefed = t911;
    *(uint8_t*)0x7fff001fefec = t912;
    *(uint8_t*)0x7fff001fefeb = t913;
    *(uint8_t*)0x7fff001fefea = t914;
    *(uint8_t*)0x7fff001fefe9 = t915;
    *(uint64_t*)0x7fff001fefe8 = v11031;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t916;
    *(uint8_t*)0x7fff001fefe6 = t917;
    *(uint8_t*)0x7fff001fefe5 = t918;
    *(uint8_t*)0x7fff001fefe4 = t919;
    *(uint8_t*)0x7fff001fefe3 = t920;
    *(uint8_t*)0x7fff001fefe2 = t921;
    *(uint8_t*)0x7fff001fefe1 = t922;
    *(uint64_t*)0x7fff001fefe0 = v11063;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t923;
    *(uint8_t*)0x7fff001fefde = t924;
    *(uint8_t*)0x7fff001fefdd = t925;
    *(uint8_t*)0x7fff001fefdc = t926;
    *(uint8_t*)0x7fff001fefdb = t927;
    *(uint8_t*)0x7fff001fefda = t928;
    *(uint8_t*)0x7fff001fefd9 = t929;
    *(uint64_t*)0x7fff001fefd8 = v11061;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;
```
