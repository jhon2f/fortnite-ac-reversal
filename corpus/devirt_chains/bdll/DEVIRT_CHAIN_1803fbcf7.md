# Devirtualized pseudocode — chain bdll_1803fbcf7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fbcf7` |
| seed | `0x9ede95064faa0d94` |
| insns_emulated | `1567` |
| expected_insns | `1506` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803e4a24` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1360 |
| raw mem_writes | 1920 |
| stmts after lifting | 3280 |
| constant-only writes before fold | 1369 |
| constant-only writes after fold  | 1369 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 990 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3636 ^ v3634)
    t2 = (v3638 * v3634)
    t3 = (v3649 >> 0x3c)
    t4 = (v3658 >> 0x20)
    t5 = (v3660 >> (zext<64>(extract<7:0>(v3651)) & 0x3f))
    t6 = (v3667 ^ v3645)
    t7 = (v3682 * v3634)
    t8 = (v3695 ^ v3693)
    t9 = (v3697 * v3693)
   t10 = (v3708 >> 0x3c)
   t11 = (v3717 >> 0x20)
   t12 = (v3719 >> (zext<64>(extract<7:0>(v3710)) & 0x3f))
   t13 = (v3726 ^ v3704)
   t14 = (v3733 * v3693)
   t15 = (v3740 ^ v3689)
   t16 = (v3751 + v3744)
   t17 = (v3763 ^ v3761)
   t18 = (v3765 * v3761)
   t19 = (v3776 >> 0x3c)
   t20 = (v3785 >> 0x20)
   t21 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t22 = (v3794 ^ v3772)
   t23 = (v3801 * v3761)
   t24 = (v3808 ^ v3689)
   t25 = (v3821 ^ v3819)
   t26 = (v3823 * v3819)
   t27 = (v3834 >> 0x3c)
   t28 = (v3843 >> 0x20)
   t29 = (v3845 >> (zext<64>(extract<7:0>(v3836)) & 0x3f))
   t30 = (v3859 ^ v3812)
   t31 = (v3852 ^ v3830)
   t32 = (v3868 * v3819)
   t33 = (v3875 ^ v3689)
   t34 = (v3886 ^ v3879)
   t35 = (v3888 | v3861)
   t36 = concat(0x0, ((v3907 == 1) ? 0x1 : 0x0))
   t37 = (v3061 ^ v3911)
   t38 = (v3913 * v3911)
   t39 = (v3924 >> 0x3c)
   t40 = (v3933 >> 0x20)
   t41 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t42 = (v3942 ^ v3920)
   t43 = (v3964 * v3911)
   t44 = (v3971 ^ v3689)
   t45 = concat(0x0, ((v3990 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3996)
   t47 = (v3997 * v3753)
   t48 = (v4014 ^ v4010)
   t49 = (v4016 * v4010)
   t50 = (v4027 >> 0x3c)
   t51 = (v4036 >> 0x20)
   t52 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t53 = (v4045 ^ v4023)
   t54 = (v4061 ^ v4059)
   t55 = (v4063 * v4059)
   t56 = (v4074 >> 0x3c)
   t57 = (v4083 >> 0x20)
   t58 = (v4085 >> (zext<64>(extract<7:0>(v4076)) & 0x3f))
   t59 = (v4052 * v4010)
   t60 = (v4092 ^ v4070)
   t61 = (v4103 * v4059)
   t62 = (v4110 ^ v4099)
   t63 = (v4123 ^ v4121)
   t64 = (v4127 * v4121)
   t65 = (v4138 >> 0x3c)
   t66 = (v4147 >> 0x20)
   t67 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t68 = (v4163 ^ v4114)
   t69 = (v4156 ^ v4134)
   t70 = (v4172 * v4121)
   t71 = (v4179 ^ v4099)
   t72 = (v4190 ^ v4183)
   t73 = (v4219 - v4008)
   t74 = (v4234 + 0x6b0ab)
   t75 = (v4192 | v4165)
   t76 = concat(extract<63:8>(v4254), ((v4259 == 1) ? 0x1 : 0x0))
   t77 = (v4265 ^ v4263)
   t78 = (v4267 * v4263)
   t79 = (v4278 >> 0x3c)
   t80 = (v4287 >> 0x20)
   t81 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t82 = (v4296 ^ v4274)
   t83 = (v4303 * v4263)
   t84 = (v4310 ^ v4099)
   t85 = concat(0x0, ((v4354 == 1) ? 0x1 : 0x0))
   t86 = (v4362 ^ v4360)
   t87 = (v4364 * v4360)
   t88 = (v4375 >> 0x3c)
   t89 = (v4384 >> 0x20)
   t90 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t91 = (v4393 ^ v4371)
   t92 = (v4420 * v4360)
   t93 = (v4427 ^ v4099)
   t94 = (v4431 - v4438)
   t95 = (v4454 + v4446)
   t96 = (v4674 - v4468)
   t97 = (v4879 - v4468)
   t98 = (v4904 + v4894)
   t99 = (v4941 ^ v4937)
  t100 = (v4943 * v4937)
  t101 = (v4954 >> 0x3c)
  t102 = (v4963 >> 0x20)
  t103 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
  t104 = (v4972 ^ v4950)
  t105 = (v4994 * v4937)
  t106 = (v5007 ^ v5005)
  t107 = (v5009 * v5005)
  t108 = (v5020 >> 0x3c)
  t109 = (v5029 >> 0x20)
  t110 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
  t111 = (v5038 ^ v5016)
  t112 = (v5045 * v5005)
  t113 = (v5001 ^ v5052)
  t114 = (v5065 ^ v5063)
  t115 = (v5067 * v5063)
  t116 = (v5078 >> 0x3c)
  t117 = (v5087 >> 0x20)
  t118 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
  t119 = (v5103 ^ v5056)
  t120 = (v5096 ^ v5074)
  t121 = (v5112 * v5063)
  t122 = (v5119 ^ v5052)
  t123 = (v5130 ^ v5123)
  t124 = (v5132 | v5105)
  t125 = (v5148 ^ v5146)
  t126 = (v5150 * v5146)
  t127 = (v5161 >> 0x3c)
  t128 = (v5170 >> 0x20)
  t129 = (v5172 >> (zext<64>(extract<7:0>(v5163)) & 0x3f))
  t130 = (v5179 ^ v5157)
  t131 = (v5186 * v5146)
  t132 = (v5193 ^ v5052)
  t133 = (v5204 ^ v5197)
  t134 = (v5234 - v5226)
  t135 = (v5206 | v5139)
  t136 = concat(0x0, ((v5264 == 1) ? 0x1 : 0x0))
  t137 = (v5290 ^ v5288)
  t138 = (v5292 * v5288)
  t139 = (v5303 >> 0x3c)
  t140 = (v5312 >> 0x20)
  t141 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
  t142 = (v5321 ^ v5299)
  t143 = (v5328 * v5288)
  t144 = (v5335 ^ v5052)
  t145 = (v5226 + v5346)
  t146 = (v5405 + v5339)
  t147 = (v5339 - v4468)
  t148 = (v5463 + v5455)
  t149 = (v5481 + v5473)
  t150 = (v5600 - v5602)
  t151 = (v5612 + v5602)
  t152 = -(v5602)
  t153 = (v5645 + v5602)
  t154 = (v5602 - v4939)
  t155 = (v5678 + v4939)
  t156 = -(v5668)
  t157 = (v5700 + v5668)
  t158 = (v5668 - v5712)
  t159 = (v5722 + v5712)
  t160 = (v5817 - v5518)
  t161 = (v5827 + v5819)
  t162 = (v5843 + v5837)
  t163 = (v5887 - v5870)
  t164 = (v5889 + v5897)
  t165 = (v5922 - v5916)
  t166 = (v5930 + v5897)
  t167 = (v5960 + v5952)
  t168 = (v5899 - v5916)
  t169 = (v5916 + v5870)
  t170 = (v6019 + v6011)
  t171 = (v6154 + v4008)
  t172 = (v6258 + v5497)
  t173 = zext<?>(v6314)
  t174 = zext<?>(v6375)
  t175 = zext<?>(v6496)
  t176 = zext<?>(v6527)
  t177 = zext<?>(v6618)
  t178 = zext<?>(v6709)
  t179 = zext<?>(v6740)
  t180 = zext<?>(v6771)
  t181 = zext<?>(v6832)
  t182 = zext<?>(v6863)
  t183 = zext<?>(v6984)
  t184 = zext<?>(v7075)
  t185 = (v7128 + v7126)
  t186 = (v7149 + v7126)
  t187 = (v7130 + 0x17fffb669)
  t188 = (v7178 + v7170)
  t189 = (v7255 ^ v7253)
  t190 = (v7274 - v7257)
  t191 = (v7284 + v7276)
  t192 = concat(0x0, (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0))
  t194 = concat(0x55c2c16203c366, ((v7336 == 1) ? 0x1 : 0x0))
  t195 = concat(0x55c2c16203c366, (((v7336 == 1) ? 0x1 : 0x0) | (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0)))
  t196 = zext<?>(v7369)
  t197 = (v7286 * v7370)
  t198 = (v7257 + v7251)
  t199 = (v7376 + v7372)
  t200 = (v7511 ^ v7253)
  t201 = (v7520 - v7513)
  t202 = (v7530 + v7522)
  t203 = (v7532 * v7370)
  t204 = (v7513 + v7251)
  t205 = (v7544 + v7540)
  t206 = (v7575 ^ v7253)
  t207 = (v7584 - v7577)
  t208 = (v7594 + v7586)
  t209 = (v7596 * v7370)
  t210 = (v7577 + v7251)
  t211 = (v7608 + v7604)
  t212 = (v7639 ^ v7253)
  t213 = (v7648 ^ v7253)
  t214 = (v7650 - v7641)
  t215 = (v7665 + v7657)
  t216 = (v7667 * v7330)
  t217 = (v7679 - v7641)
  t218 = (v7681 - v7675)
  t219 = (v7697 + v7689)
  t220 = (v7641 + v7251)
  t221 = (v7707 + v7675)
  t222 = (v7699 * v7355)
  t223 = (v7715 + v7723)
  t224 = (v7750 ^ v7253)
  t225 = (v7759 - v7752)
  t226 = (v7769 + v7761)
  t227 = (v7771 * v7370)
  t228 = (v7752 + v7251)
  t229 = (v7783 + v7779)
  t230 = (v7799 ^ v7253)
  t231 = (v7808 + v7801)
  t232 = (v7831 ^ v7253)
  t233 = (v7840 - v7833)
  t234 = (v7850 + v7842)
  t235 = (v7852 * v7370)
  t236 = (v7833 + v7251)
  t237 = (v7864 + v7860)
  t238 = (v7893 ^ v7253)
  t239 = (v7902 - v7895)
  t240 = (v7912 + v7904)
  t241 = (v7914 * v7370)
  t242 = (v7895 + v7251)
  t243 = (v7926 + v7922)
  t244 = (v7942 ^ v7253)
  t245 = (v7951 - v7944)
  t246 = (v7961 + v7953)
  t247 = (v7963 * v7370)
  t248 = (v7944 + v7251)
  t249 = (v7988 + v7971)
  t250 = (v8004 ^ v7253)
  t251 = (v7266 - v8006)
  t252 = (v8021 + v8013)
  t253 = (v8023 * v7370)
  t254 = (v8006 + v7975)
  t255 = (v8045 ^ v8043)
  t256 = (v8047 * v8043)
  t257 = (v8058 >> 0x3c)
  t258 = (v8067 >> 0x20)
  t259 = (v8069 >> (zext<64>(extract<7:0>(v8060)) & 0x3f))
  t260 = (v8035 + v8031)
  t261 = (v8076 ^ v8054)
  t262 = (v8091 * v8043)
  t263 = (v8104 ^ v8102)
  t264 = (v8106 * v8102)
  t265 = (v8117 >> 0x3c)
  t266 = (v8126 >> 0x20)
  t267 = (v8128 >> (zext<64>(extract<7:0>(v8119)) & 0x3f))
  t268 = (v8135 ^ v8113)
  t269 = (v8142 * v8102)
  t270 = (v8149 ^ v8098)
  t271 = (v8160 + v8153)
  t272 = (v8172 ^ v8170)
  t273 = (v8174 * v8170)
  t274 = (v8185 >> 0x3c)
  t275 = (v8194 >> 0x20)
  t276 = (v8196 >> (zext<64>(extract<7:0>(v8187)) & 0x3f))
  t277 = (v8203 ^ v8181)
  t278 = (v8210 * v8170)
  t279 = (v8217 ^ v8098)
  t280 = (v8230 ^ v8228)
  t281 = (v8232 * v8228)
  t282 = (v8243 >> 0x3c)
  t283 = (v8252 >> 0x20)
  t284 = (v8254 >> (zext<64>(extract<7:0>(v8245)) & 0x3f))
  t285 = (v8268 ^ v8221)
  t286 = (v8261 ^ v8239)
  t287 = (v8277 * v8228)
  t288 = (v8284 ^ v8098)
  t289 = (v8295 ^ v8288)
  t290 = (v8297 | v8270)
  t291 = concat(0x0, ((v8316 == 1) ? 0x1 : 0x0))
  t292 = (v7470 ^ v8320)
  t293 = (v8322 * v8320)
  t294 = (v8333 >> 0x3c)
  t295 = (v8342 >> 0x20)
  t296 = (v8344 >> (zext<64>(extract<7:0>(v8335)) & 0x3f))
  t297 = (v8351 ^ v8329)
  t298 = (v8373 * v8320)
  t299 = (v8380 ^ v8098)
  t300 = concat(0x0, ((v8399 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v8405)
  t302 = (v8406 * v8162)
  t303 = (v8423 ^ v8419)
  t304 = (v8425 * v8419)
  t305 = (v8436 >> 0x3c)
  t306 = (v8445 >> 0x20)
  t307 = (v8447 >> (zext<64>(extract<7:0>(v8438)) & 0x3f))
  t308 = (v8454 ^ v8432)
  t309 = (v8470 ^ v8468)
  t310 = (v8472 * v8468)
  t311 = (v8483 >> 0x3c)
  t312 = (v8492 >> 0x20)
  t313 = (v8494 >> (zext<64>(extract<7:0>(v8485)) & 0x3f))
  t314 = (v8461 * v8419)
  t315 = (v8501 ^ v8479)
  t316 = (v8512 * v8468)
  t317 = (v8519 ^ v8508)
  t318 = (v8532 ^ v8530)
  t319 = (v8536 * v8530)
  t320 = (v8547 >> 0x3c)
  t321 = (v8556 >> 0x20)
  t322 = (v8558 >> (zext<64>(extract<7:0>(v8549)) & 0x3f))
  t323 = (v8572 ^ v8523)
  t324 = (v8565 ^ v8543)
  t325 = (v8581 * v8530)
  t326 = (v8588 ^ v8508)
  t327 = (v8599 ^ v8592)
  t328 = zext<?>(v8608)
  t329 = zext<?>(v8611)
  t330 = (v8630 - v8417)
  t331 = (v8645 + 0x6b0ab)
  t332 = (v8653 * v8612)
  t333 = (v8601 | v8574)
  t334 = concat(extract<63:8>(v8665), ((v8670 == 1) ? 0x1 : 0x0))
  t335 = (v8676 ^ v8674)
  t336 = (v8678 * v8674)
  t337 = (v8689 >> 0x3c)
  t338 = (v8698 >> 0x20)
  t339 = (v8700 >> (zext<64>(extract<7:0>(v8691)) & 0x3f))
  t340 = (v8707 ^ v8685)
  t341 = (v8714 * v8674)
  t342 = concat(0x0, ((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & ((v8670 == 1) ? 0x1 : 0x0)))
  t343 = (v8721 ^ v8508)
  t344 = concat(0x0, ((v8765 == 1) ? 0x1 : 0x0))
  t345 = (v8773 ^ v8771)
  t346 = (v8775 * v8771)
  t347 = (v8786 >> 0x3c)
  t348 = (v8795 >> 0x20)
  t349 = (v8797 >> (zext<64>(extract<7:0>(v8788)) & 0x3f))
  t350 = zext<?>(v8812)
  t351 = zext<?>(v8815)
  t352 = (v8804 ^ v8782)
  t353 = (v8834 * v8771)
  t354 = (v8841 ^ v8508)
  t355 = (v8661 + v8632)
  t356 = (v8845 - v8852)
  t357 = (v8868 + v8860)
  t358 = (v8870 * v8816)
  t359 = (v8878 + v8852)
  t360 = (v8894 ^ v8890)
  t361 = (v8896 * v8890)
  t362 = (v8907 >> 0x3c)
  t363 = (v8916 >> 0x20)
  t364 = (v8918 >> (zext<64>(extract<7:0>(v8909)) & 0x3f))
  t365 = (v8925 ^ v8903)
  t366 = (v8941 ^ v8939)
  t367 = (v8943 * v8939)
  t368 = (v8954 >> 0x3c)
  t369 = (v8963 >> 0x20)
  t370 = (v8965 >> (zext<64>(extract<7:0>(v8956)) & 0x3f))
  t371 = (v8932 * v8890)
  t372 = (v8972 ^ v8950)
  t373 = (v8983 * v8939)
  t374 = (v8979 ^ v8990)
  t375 = (v9003 ^ v9001)
  t376 = (v9005 * v9001)
  t377 = (v9016 >> 0x3c)
  t378 = (v9025 >> 0x20)
  t379 = (v9027 >> (zext<64>(extract<7:0>(v9018)) & 0x3f))
  t380 = (v9041 ^ v8994)
  t381 = (v9034 ^ v9012)
  t382 = (v9050 * v9001)
  t383 = (v9057 ^ v8990)
  t384 = (v9068 ^ v9061)
  t385 = zext<?>(v9077)
  t386 = concat(extract<63:8>(v9078), (extract<7:0>(v7253) & (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0)))
  t387 = (v9089 - v8882)
  t388 = zext<?>(v9100)
  t389 = (v9091 * v9101)
  t390 = (v9070 | v9043)
  t391 = concat(extract<63:8>(v9120), ((v9125 == 1) ? 0x1 : 0x0))
  t392 = (v9131 ^ v9129)
  t393 = (v9133 * v9129)
  t394 = (v9144 >> 0x3c)
  t395 = (v9153 >> 0x20)
  t396 = (v9155 >> (zext<64>(extract<7:0>(v9146)) & 0x3f))
  t397 = concat(extract<63:8>(v9120), (((v9125 == 1) ? 0x1 : 0x0) & (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0)))
  t398 = (v9162 ^ v9140)
  t399 = (v9191 * v9129)
  t400 = (v9198 ^ v8990)
  t401 = concat(0x0, ((v9217 == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v9224)
  t403 = zext<?>(v9227)
  t404 = (v9250 ^ v9248)
  t405 = (v9252 * v9248)
  t406 = (v9263 >> 0x3c)
  t407 = (v9272 >> 0x20)
  t408 = (v9274 >> (zext<64>(extract<7:0>(v9265)) & 0x3f))
  t409 = (v9281 ^ v9259)
  t410 = (v9288 * v9248)
  t411 = (v9295 ^ v8990)
  t412 = (v9299 - v8882)
  t413 = (v9306 - v9118)
  t414 = (v9324 + v9314)
  t415 = (v9326 * v9235)
  t416 = concat(0x0, (((~(v9349) & ~(v9353)) == 1) ? 0x1 : 0x0))
  t417 = (v9361 ^ v9357)
  t418 = (v9363 * v9357)
  t419 = (v9374 >> 0x3c)
  t420 = (v9383 >> 0x20)
  t421 = (v9385 >> (zext<64>(extract<7:0>(v9376)) & 0x3f))
  t422 = (v9392 ^ v9370)
  t423 = (v9414 * v9357)
  t424 = (v9427 ^ v9425)
  t425 = (v9429 * v9425)
  t426 = (v9440 >> 0x3c)
  t427 = (v9449 >> 0x20)
  t428 = (v9451 >> (zext<64>(extract<7:0>(v9442)) & 0x3f))
  t429 = (v9458 ^ v9436)
  t430 = (v9465 * v9425)
  t431 = (v9421 ^ v9472)
  t432 = (v9485 ^ v9483)
  t433 = (v9487 * v9483)
  t434 = (v9498 >> 0x3c)
  t435 = (v9507 >> 0x20)
  t436 = (v9509 >> (zext<64>(extract<7:0>(v9500)) & 0x3f))
  t437 = (v9523 ^ v9476)
  t438 = (v9516 ^ v9494)
  t439 = (v9532 * v9483)
  t440 = (v9539 ^ v9472)
  t441 = (v9550 ^ v9543)
  t442 = (v9552 | v9525)
  t443 = (v9568 ^ v9566)
  t444 = (v9570 * v9566)
  t445 = (v9581 >> 0x3c)
  t446 = (v9590 >> 0x20)
  t447 = (v9592 >> (zext<64>(extract<7:0>(v9583)) & 0x3f))
  t448 = (v9599 ^ v9577)
  t449 = (v9606 * v9566)
  t450 = (v9613 ^ v9472)
  t451 = (v9624 ^ v9617)
  t452 = zext<?>(v9633)
  t453 = zext<?>(v9636)
  t454 = zext<?>(v9645)
  t455 = (v9322 + v9334)
  t456 = (v9648 + v8882)
  t457 = (v9658 - v9650)
  t458 = (v9660 * v9646)
  t459 = (v9626 | v9559)
  t460 = concat(0x0, ((v9688 == 1) ? 0x1 : 0x0))
  t461 = zext<?>(v9694)
  t462 = (v9715 ^ v9713)
  t463 = (v9717 * v9713)
  t464 = (v9728 >> 0x3c)
  t465 = (v9737 >> 0x20)
  t466 = (v9739 >> (zext<64>(extract<7:0>(v9730)) & 0x3f))
  t467 = (v9746 ^ v9724)
  t468 = (v9753 * v9713)
  t469 = (v9760 ^ v9472)
  t470 = (v9650 + v9771)
  t471 = (v9781 ^ v7253)
  t472 = (v9771 + v7238)
  t473 = (v9809 + v9801)
  t474 = (v9801 - v9783)
  t475 = (v9838 + v9830)
  t476 = (v9830 + v9764)
  t477 = (v9764 - v8882)
  t478 = (v9856 - v9322)
  t479 = (v9864 - v9334)
  t480 = (v9872 - v9668)
  t481 = (v9888 + v9880)
  t482 = (v9773 + v9668)
  t483 = (v9906 + v9898)
  t484 = (v9890 * v9916)
  t485 = (v9908 + v9918)
  t486 = (v9941 ^ v7253)
  t487 = (v9950 ^ v7253)
  t488 = (v9959 ^ v7253)
  t489 = concat(extract<63:8>(v7253), ~(extract<7:0>(v7253)))
  t490 = concat(extract<63:8>(v7253), (~(extract<7:0>(v7253)) | ((v7336 == 1) ? 0x1 : 0x0)))
  t491 = zext<?>(v9978)
  t492 = zext<?>(v9981)
  t493 = (v9989 | v9101)
  t494 = (v9991 | v9646)
  t495 = (v9998 | v9916)
  t496 = (v10005 | v10012)
  t497 = (v10014 | v8816)
  t498 = (v10028 - v10030)
  t499 = (v10032 * v10021)
  t500 = (v10040 + v10030)
  t501 = (v10063 - v10030)
  t502 = (v10065 * v10021)
  t503 = (v10073 + v10030)
  t504 = (v10030 - v9359)
  t505 = (v10098 * v10021)
  t506 = (v10106 + v9359)
  t507 = (v10118 - v10096)
  t508 = (v10120 * v10021)
  t509 = (v10128 + v10096)
  t510 = (v10096 - v10140)
  t511 = (v10142 * v10021)
  t512 = (v10150 + v10140)
  t513 = -(v10212)
  t514 = (v10214 * v10021)
  t515 = (v10222 + v10212)
  t516 = (v10245 - v9943)
  t517 = (v10255 + v10247)
  t518 = (v10257 * v10021)
  t519 = (v10269 + v9943)
  t520 = (v10271 + v10265)
  t521 = (v9952 + v7251)
  t522 = (v10306 | v9101)
  t523 = (v10315 - v10298)
  t524 = (v10317 + v10325)
  t525 = (v9982 | v10335)
  t526 = (v10337 * v10327)
  t527 = -(v10298)
  t528 = (v10350 - v10344)
  t529 = (v10358 + v10325)
  t530 = (v9840 * v10374)
  t531 = (v9848 - v10376)
  t532 = (v10388 + v10380)
  t533 = (v10390 * v10398)
  t534 = (v10398 | v10374)
  t535 = (v10327 - v10344)
  t536 = (v10344 + v10298)
  t537 = (v10366 * v10308)
  t538 = (v10411 - v10427)
  t539 = (v10419 + v10427)
  t540 = (v10447 + v10439)
  t541 = (v10431 * v10404)
  t542 = (v10449 + v10457)
  t543 = (v9961 - v10212)
  t544 = (v10512 + v10504)
  t545 = (v10514 * v10404)
  t546 = (v10522 + v10212)
  t547 = (v10376 + v9783)
  t548 = (v10553 + v10545)
  t549 = (v10555 + v10400)
  t550 = (v10582 + v8417)
  t551 = (v10603 | v8612)
  t552 = (v10612 * v10605)
  t553 = (v10605 * v10618)
  t554 = (v10624 + v10620)
  t555 = (v10626 * v10308)
  t556 = (v10620 - v10634)
  t557 = (v10646 + v10638)
  t558 = (v10648 * v10404)
  t559 = (v10614 + v7238)
  t560 = (v10660 + v10634)
  t561 = (v10668 + v10656)
  t562 = (v10684 + v10676)
  t563 = (v10686 + v9922)
  t564 = extract<63:56>(v2059)
  t565 = extract<55:48>(v2059)
  t566 = extract<47:40>(v2059)
  t567 = extract<39:32>(v2059)
  t568 = extract<31:24>(v2059)
  t569 = extract<23:16>(v2059)
  t570 = extract<15:8>(v2059)
  t571 = extract<63:56>(v2050)
  t572 = extract<55:48>(v2050)
  t573 = extract<47:40>(v2050)
  t574 = extract<39:32>(v2050)
  t575 = extract<31:24>(v2050)
  t576 = extract<23:16>(v2050)
  t577 = extract<15:8>(v2050)
  t578 = extract<63:56>(v2056)
  t579 = extract<55:48>(v2056)
  t580 = extract<47:40>(v2056)
  t581 = extract<39:32>(v2056)
  t582 = extract<31:24>(v2056)
  t583 = extract<23:16>(v2056)
  t584 = extract<15:8>(v2056)
  t585 = extract<63:56>(v2048)
  t586 = extract<55:48>(v2048)
  t587 = extract<47:40>(v2048)
  t588 = extract<39:32>(v2048)
  t589 = extract<31:24>(v2048)
  t590 = extract<23:16>(v2048)
  t591 = extract<15:8>(v2048)
  t592 = extract<63:56>(v2049)
  t593 = extract<55:48>(v2049)
  t594 = extract<47:40>(v2049)
  t595 = extract<39:32>(v2049)
  t596 = extract<31:24>(v2049)
  t597 = extract<23:16>(v2049)
  t598 = extract<15:8>(v2049)
  t599 = extract<63:56>(v2055)
  t600 = extract<55:48>(v2055)
  t601 = extract<47:40>(v2055)
  t602 = extract<39:32>(v2055)
  t603 = extract<31:24>(v2055)
  t604 = extract<23:16>(v2055)
  t605 = extract<15:8>(v2055)
  t606 = extract<63:56>(v2054)
  t607 = extract<55:48>(v2054)
  t608 = extract<47:40>(v2054)
  t609 = extract<39:32>(v2054)
  t610 = extract<31:24>(v2054)
  t611 = extract<23:16>(v2054)
  t612 = extract<15:8>(v2054)
  t613 = extract<63:56>(v2051)
  t614 = extract<55:48>(v2051)
  t615 = extract<47:40>(v2051)
  t616 = extract<39:32>(v2051)
  t617 = extract<31:24>(v2051)
  t618 = extract<23:16>(v2051)
  t619 = extract<15:8>(v2051)
  t620 = extract<63:56>(v2247)
  t621 = extract<55:48>(v2247)
  t622 = extract<47:40>(v2247)
  t623 = extract<39:32>(v2247)
  t624 = extract<31:24>(v2247)
  t625 = extract<23:16>(v2247)
  t626 = extract<15:8>(v2247)
  t627 = extract<63:56>(v2058)
  t628 = extract<55:48>(v2058)
  t629 = extract<47:40>(v2058)
  t630 = extract<39:32>(v2058)
  t631 = extract<31:24>(v2058)
  t632 = extract<23:16>(v2058)
  t633 = extract<15:8>(v2058)
  t634 = extract<63:56>(v2053)
  t635 = extract<55:48>(v2053)
  t636 = extract<47:40>(v2053)
  t637 = extract<39:32>(v2053)
  t638 = extract<31:24>(v2053)
  t639 = extract<23:16>(v2053)
  t640 = extract<15:8>(v2053)
  t641 = extract<63:56>(v2057)
  t642 = extract<55:48>(v2057)
  t643 = extract<47:40>(v2057)
  t644 = extract<39:32>(v2057)
  t645 = extract<31:24>(v2057)
  t646 = extract<23:16>(v2057)
  t647 = extract<15:8>(v2057)
  t648 = extract<63:56>(v2818)
  t649 = extract<55:48>(v2818)
  t650 = extract<47:40>(v2818)
  t651 = extract<39:32>(v2818)
  t652 = extract<31:24>(v2818)
  t653 = extract<23:16>(v2818)
  t654 = extract<15:8>(v2818)
  t655 = extract<63:56>(v2983)
  t656 = extract<55:48>(v2983)
  t657 = extract<47:40>(v2983)
  t658 = extract<39:32>(v2983)
  t659 = extract<31:24>(v2983)
  t660 = extract<23:16>(v2983)
  t661 = extract<15:8>(v2983)
  t662 = extract<63:56>(v2996)
  t663 = extract<55:48>(v2996)
  t664 = extract<47:40>(v2996)
  t665 = extract<39:32>(v2996)
  t666 = extract<31:24>(v2996)
  t667 = extract<23:16>(v2996)
  t668 = extract<15:8>(v2996)
  t669 = extract<63:56>(v3022)
  t670 = extract<55:48>(v3022)
  t671 = extract<47:40>(v3022)
  t672 = extract<39:32>(v3022)
  t673 = extract<31:24>(v3022)
  t674 = extract<23:16>(v3022)
  t675 = extract<15:8>(v3022)
  t676 = extract<63:56>(v3035)
  t677 = extract<55:48>(v3035)
  t678 = extract<47:40>(v3035)
  t679 = extract<39:32>(v3035)
  t680 = extract<31:24>(v3035)
  t681 = extract<23:16>(v3035)
  t682 = extract<15:8>(v3035)
  t683 = extract<63:56>(v3153)
  t684 = extract<55:48>(v3153)
  t685 = extract<47:40>(v3153)
  t686 = extract<39:32>(v3153)
  t687 = extract<31:24>(v3153)
  t688 = extract<23:16>(v3153)
  t689 = extract<15:8>(v3153)
  t690 = extract<63:56>(v3217)
  t691 = extract<55:48>(v3217)
  t692 = extract<47:40>(v3217)
  t693 = extract<39:32>(v3217)
  t694 = extract<31:24>(v3217)
  t695 = extract<23:16>(v3217)
  t696 = extract<15:8>(v3217)
  t697 = extract<63:56>(v3951)
  t698 = extract<55:48>(v3951)
  t699 = extract<47:40>(v3951)
  t700 = extract<39:32>(v3951)
  t701 = extract<31:24>(v3951)
  t702 = extract<23:16>(v3951)
  t703 = extract<15:8>(v3951)
  t704 = (v3975 - v3982)
  t705 = (extract<31:0>(v3994) & extract<31:0>(v3909))
  t706 = extract<63:56>(v4008)
  t707 = extract<55:48>(v4008)
  t708 = extract<47:40>(v4008)
  t709 = extract<39:32>(v4008)
  t710 = extract<31:24>(v4008)
  t711 = extract<23:16>(v4008)
  t712 = extract<15:8>(v4008)
  t713 = (v4321 - v4328)
  t714 = extract<63:56>(v4754)
  t715 = extract<55:48>(v4754)
  t716 = extract<47:40>(v4754)
  t717 = extract<39:32>(v4754)
  t718 = extract<31:24>(v4754)
  t719 = extract<23:16>(v4754)
  t720 = extract<15:8>(v4754)
  t721 = extract<63:56>(v4981)
  t722 = extract<55:48>(v4981)
  t723 = extract<47:40>(v4981)
  t724 = extract<39:32>(v4981)
  t725 = extract<31:24>(v4981)
  t726 = extract<23:16>(v4981)
  t727 = extract<15:8>(v4981)
  t728 = extract<63:56>(v5497)
  t729 = extract<55:48>(v5497)
  t730 = extract<47:40>(v5497)
  t731 = extract<39:32>(v5497)
  t732 = extract<31:24>(v5497)
  t733 = extract<23:16>(v5497)
  t734 = extract<15:8>(v5497)
  t735 = extract<63:56>(v5616)
  t736 = extract<55:48>(v5616)
  t737 = extract<47:40>(v5616)
  t738 = extract<39:32>(v5616)
  t739 = extract<31:24>(v5616)
  t740 = extract<23:16>(v5616)
  t741 = extract<15:8>(v5616)
  t742 = extract<63:56>(v5649)
  t743 = extract<55:48>(v5649)
  t744 = extract<47:40>(v5649)
  t745 = extract<39:32>(v5649)
  t746 = extract<31:24>(v5649)
  t747 = extract<23:16>(v5649)
  t748 = extract<15:8>(v5649)
  t749 = extract<63:56>(v5726)
  t750 = extract<55:48>(v5726)
  t751 = extract<47:40>(v5726)
  t752 = extract<39:32>(v5726)
  t753 = extract<31:24>(v5726)
  t754 = extract<23:16>(v5726)
  t755 = extract<15:8>(v5726)
  t756 = extract<63:56>(v5682)
  t757 = extract<55:48>(v5682)
  t758 = extract<47:40>(v5682)
  t759 = extract<39:32>(v5682)
  t760 = extract<31:24>(v5682)
  t761 = extract<23:16>(v5682)
  t762 = extract<15:8>(v5682)
  t763 = extract<63:56>(v5769)
  t764 = extract<55:48>(v5769)
  t765 = extract<47:40>(v5769)
  t766 = extract<39:32>(v5769)
  t767 = extract<31:24>(v5769)
  t768 = extract<23:16>(v5769)
  t769 = extract<15:8>(v5769)
  t770 = extract<63:56>(v5851)
  t771 = extract<55:48>(v5851)
  t772 = extract<47:40>(v5851)
  t773 = extract<39:32>(v5851)
  t774 = extract<31:24>(v5851)
  t775 = extract<23:16>(v5851)
  t776 = extract<15:8>(v5851)
  t777 = extract<63:56>(v6033)
  t778 = extract<55:48>(v6033)
  t779 = extract<47:40>(v6033)
  t780 = extract<39:32>(v6033)
  t781 = extract<31:24>(v6033)
  t782 = extract<23:16>(v6033)
  t783 = extract<15:8>(v6033)
  t784 = extract<63:56>(v6052)
  t785 = extract<55:48>(v6052)
  t786 = extract<47:40>(v6052)
  t787 = extract<39:32>(v6052)
  t788 = extract<31:24>(v6052)
  t789 = extract<23:16>(v6052)
  t790 = extract<15:8>(v6052)
  t791 = extract<63:56>(v5704)
  t792 = extract<55:48>(v5704)
  t793 = extract<47:40>(v5704)
  t794 = extract<39:32>(v5704)
  t795 = extract<31:24>(v5704)
  t796 = extract<23:16>(v5704)
  t797 = extract<15:8>(v5704)
  t798 = extract<63:56>(v6156)
  t799 = extract<55:48>(v6156)
  t800 = extract<47:40>(v6156)
  t801 = extract<39:32>(v6156)
  t802 = extract<31:24>(v6156)
  t803 = extract<23:16>(v6156)
  t804 = extract<15:8>(v6156)
  t805 = concat(v6107, v6108, v6109, v6110, v6111, v6112, v6113, v6114, v6066, v6067, v6068, v6069, v6070, v6071, v6072, v6073)
  t806 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v6055, v6056, v6057, v6058, v6059, v6060, v6061, v6062)
  t807 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t808 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v6042, v6043, v6044, v6045, v6046, v6047, v6048, v6049)
  t809 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t810 = concat(v5860, v5861, v5862, v5863, v5864, v5865, v5866, v5867, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t811 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t812 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t813 = concat(v5807, v5808, v5809, v5810, v5811, v5812, v5813, v5814, v5772, v5773, v5774, v5775, v5776, v5777, v5778, v5779)
  t814 = concat(v5759, v5760, v5761, v5762, v5763, v5764, v5765, v5766, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t815 = concat(v5748, v5749, v5750, v5751, v5752, v5753, v5754, v5755, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t816 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5737, v5738, v5739, v5740, v5741, v5742, v5743, v5744)
  t817 = extract<63:56>(v7130)
  t818 = extract<55:48>(v7130)
  t819 = extract<47:40>(v7130)
  t820 = extract<39:32>(v7130)
  t821 = extract<31:24>(v7130)
  t822 = extract<23:16>(v7130)
  t823 = extract<15:8>(v7130)
  t824 = extract<63:56>(v7151)
  t825 = extract<55:48>(v7151)
  t826 = extract<47:40>(v7151)
  t827 = extract<39:32>(v7151)
  t828 = extract<31:24>(v7151)
  t829 = extract<23:16>(v7151)
  t830 = extract<15:8>(v7151)
  t831 = extract<63:56>(v6284)
  t832 = extract<55:48>(v6284)
  t833 = extract<47:40>(v6284)
  t834 = extract<39:32>(v6284)
  t835 = extract<31:24>(v6284)
  t836 = extract<23:16>(v6284)
  t837 = extract<15:8>(v6284)
  t838 = extract<63:56>(v7212)
  t839 = extract<55:48>(v7212)
  t840 = extract<47:40>(v7212)
  t841 = extract<39:32>(v7212)
  t842 = extract<31:24>(v7212)
  t843 = extract<23:16>(v7212)
  t844 = extract<15:8>(v7212)
  t845 = extract<63:56>(v7225)
  t846 = extract<55:48>(v7225)
  t847 = extract<47:40>(v7225)
  t848 = extract<39:32>(v7225)
  t849 = extract<31:24>(v7225)
  t850 = extract<23:16>(v7225)
  t851 = extract<15:8>(v7225)
  t852 = (v7253 - v7294)
  t853 = (v7253 - v7313)
  t854 = (v7253 - v7332)
  t855 = ((v7336 == 1) ? 0x1 : 0x0)
  t856 = (((v7336 == 1) ? 0x1 : 0x0) | (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0))
  t857 = zext<?>(v7368)
  t858 = extract<63:56>(v7392)
  t859 = extract<55:48>(v7392)
  t860 = extract<47:40>(v7392)
  t861 = extract<39:32>(v7392)
  t862 = extract<31:24>(v7392)
  t863 = extract<23:16>(v7392)
  t864 = extract<15:8>(v7392)
  t865 = extract<63:56>(v7405)
  t866 = extract<55:48>(v7405)
  t867 = extract<47:40>(v7405)
  t868 = extract<39:32>(v7405)
  t869 = extract<31:24>(v7405)
  t870 = extract<23:16>(v7405)
  t871 = extract<15:8>(v7405)
  t872 = extract<63:56>(v7431)
  t873 = extract<55:48>(v7431)
  t874 = extract<47:40>(v7431)
  t875 = extract<39:32>(v7431)
  t876 = extract<31:24>(v7431)
  t877 = extract<23:16>(v7431)
  t878 = extract<15:8>(v7431)
  t879 = extract<63:56>(v7444)
  t880 = extract<55:48>(v7444)
  t881 = extract<47:40>(v7444)
  t882 = extract<39:32>(v7444)
  t883 = extract<31:24>(v7444)
  t884 = extract<23:16>(v7444)
  t885 = extract<15:8>(v7444)
  t886 = extract<63:56>(v7457)
  t887 = extract<55:48>(v7457)
  t888 = extract<47:40>(v7457)
  t889 = extract<39:32>(v7457)
  t890 = extract<31:24>(v7457)
  t891 = extract<23:16>(v7457)
  t892 = extract<15:8>(v7457)
  t893 = extract<63:56>(v7472)
  t894 = extract<55:48>(v7472)
  t895 = extract<47:40>(v7472)
  t896 = extract<39:32>(v7472)
  t897 = extract<31:24>(v7472)
  t898 = extract<23:16>(v7472)
  t899 = extract<15:8>(v7472)
  t900 = extract<63:56>(v7562)
  t901 = extract<55:48>(v7562)
  t902 = extract<47:40>(v7562)
  t903 = extract<39:32>(v7562)
  t904 = extract<31:24>(v7562)
  t905 = extract<23:16>(v7562)
  t906 = extract<15:8>(v7562)
  t907 = extract<63:56>(v7626)
  t908 = extract<55:48>(v7626)
  t909 = extract<47:40>(v7626)
  t910 = extract<39:32>(v7626)
  t911 = extract<31:24>(v7626)
  t912 = extract<23:16>(v7626)
  t913 = extract<15:8>(v7626)
  t914 = extract<63:56>(v7737)
  t915 = extract<55:48>(v7737)
  t916 = extract<47:40>(v7737)
  t917 = extract<39:32>(v7737)
  t918 = extract<31:24>(v7737)
  t919 = extract<23:16>(v7737)
  t920 = extract<15:8>(v7737)
  t921 = extract<63:56>(v7810)
  t922 = extract<55:48>(v7810)
  t923 = extract<47:40>(v7810)
  t924 = extract<39:32>(v7810)
  t925 = extract<31:24>(v7810)
  t926 = extract<23:16>(v7810)
  t927 = extract<15:8>(v7810)
  t928 = extract<63:56>(v8360)
  t929 = extract<55:48>(v8360)
  t930 = extract<47:40>(v8360)
  t931 = extract<39:32>(v8360)
  t932 = extract<31:24>(v8360)
  t933 = extract<23:16>(v8360)
  t934 = extract<15:8>(v8360)
  t935 = (v8384 - v8391)
  t936 = (extract<31:0>(v8403) & extract<31:0>(v8318))
  t937 = extract<31:0>(v7253)
  t938 = (v8608 & extract<31:0>(v7330))
  t939 = extract<63:56>(v8612)
  t940 = extract<55:48>(v8612)
  t941 = extract<47:40>(v8612)
  t942 = extract<39:32>(v8612)
  t943 = extract<31:24>(v8611)
  t944 = extract<23:16>(v8611)
  t945 = extract<15:8>(v8611)
  t946 = extract<63:56>(v8417)
  t947 = extract<55:48>(v8417)
  t948 = extract<47:40>(v8417)
  t949 = extract<39:32>(v8417)
  t950 = extract<31:24>(v8417)
  t951 = extract<23:16>(v8417)
  t952 = extract<15:8>(v8417)
  t953 = (v8732 - v8739)
  t954 = ((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & ((v8670 == 1) ? 0x1 : 0x0))
  t955 = zext<?>(v8811)
  t956 = (extract<31:0>(v8769) & v8812)
  t957 = extract<63:56>(v8816)
  t958 = extract<55:48>(v8816)
  t959 = extract<47:40>(v8816)
  t960 = extract<39:32>(v8816)
  t961 = extract<31:24>(v8815)
  t962 = extract<23:16>(v8815)
  t963 = extract<15:8>(v8815)
  t964 = (extract<7:0>(v7253) & (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0))
  t965 = zext<?>(v9099)
  t966 = extract<63:56>(v9101)
  t967 = extract<55:48>(v9101)
  t968 = extract<47:40>(v9101)
  t969 = extract<39:32>(v9101)
  t970 = extract<31:24>(v9100)
  t971 = extract<23:16>(v9100)
  t972 = extract<15:8>(v9100)
  t973 = extract<63:56>(v9171)
  t974 = extract<55:48>(v9171)
  t975 = extract<47:40>(v9171)
  t976 = extract<39:32>(v9171)
  t977 = extract<31:24>(v9171)
  t978 = extract<23:16>(v9171)
  t979 = extract<15:8>(v9171)
  t980 = (v9202 - v9209)
  t981 = (((v9125 == 1) ? 0x1 : 0x0) & (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0))
  t982 = zext<?>(v9223)
  t983 = (extract<31:0>(v9221) & v9224)
  t984 = extract<63:56>(v9228)
  t985 = extract<55:48>(v9228)
  t986 = extract<47:40>(v9228)
  t987 = extract<39:32>(v9228)
  t988 = extract<31:24>(v9227)
  t989 = extract<23:16>(v9227)
  t990 = extract<15:8>(v9227)
  t991 = (v7253 - v9338)
  t992 = extract<63:56>(v9401)
  t993 = extract<55:48>(v9401)
  t994 = extract<47:40>(v9401)
  t995 = extract<39:32>(v9401)
  t996 = extract<31:24>(v9401)
  t997 = extract<23:16>(v9401)
  t998 = extract<15:8>(v9401)
  t999 = (v9633 & extract<31:0>(v9355))
  t1000 = extract<7:0>(v9636)
  t1001 = zext<?>(v9644)
  t1002 = extract<63:56>(v9646)
  t1003 = extract<55:48>(v9646)
  t1004 = extract<47:40>(v9646)
  t1005 = extract<39:32>(v9646)
  t1006 = extract<31:24>(v9645)
  t1007 = extract<23:16>(v9645)
  t1008 = extract<15:8>(v9645)
  t1009 = (extract<31:0>(v9692) & extract<31:0>(v9355))
  t1010 = extract<63:56>(v9695)
  t1011 = extract<55:48>(v9695)
  t1012 = extract<47:40>(v9695)
  t1013 = extract<39:32>(v9695)
  t1014 = extract<31:24>(v9694)
  t1015 = extract<23:16>(v9694)
  t1016 = extract<15:8>(v9694)
  t1017 = extract<63:56>(v9783)
  t1018 = extract<55:48>(v9783)
  t1019 = extract<47:40>(v9783)
  t1020 = extract<39:32>(v9783)
  t1021 = extract<31:24>(v9783)
  t1022 = extract<23:16>(v9783)
  t1023 = extract<15:8>(v9783)
  t1024 = extract<63:56>(v9811)
  t1025 = extract<55:48>(v9811)
  t1026 = extract<47:40>(v9811)
  t1027 = extract<39:32>(v9811)
  t1028 = extract<31:24>(v9811)
  t1029 = extract<23:16>(v9811)
  t1030 = extract<15:8>(v9811)
  t1031 = extract<63:56>(v9922)
  t1032 = extract<55:48>(v9922)
  t1033 = extract<47:40>(v9922)
  t1034 = extract<39:32>(v9922)
  t1035 = extract<31:24>(v9922)
  t1036 = extract<23:16>(v9922)
  t1037 = extract<15:8>(v9922)
  t1038 = (~(extract<7:0>(v7253)) | ((v7336 == 1) ? 0x1 : 0x0))
  t1039 = zext<?>(v9977)
  t1040 = (v9978 & 0x1)
  t1041 = extract<63:56>(v10044)
  t1042 = extract<55:48>(v10044)
  t1043 = extract<47:40>(v10044)
  t1044 = extract<39:32>(v10044)
  t1045 = extract<31:24>(v10044)
  t1046 = extract<23:16>(v10044)
  t1047 = extract<15:8>(v10044)
  t1048 = extract<63:56>(v10077)
  t1049 = extract<55:48>(v10077)
  t1050 = extract<47:40>(v10077)
  t1051 = extract<39:32>(v10077)
  t1052 = extract<31:24>(v10077)
  t1053 = extract<23:16>(v10077)
  t1054 = extract<15:8>(v10077)
  t1055 = extract<63:56>(v10154)
  t1056 = extract<55:48>(v10154)
  t1057 = extract<47:40>(v10154)
  t1058 = extract<39:32>(v10154)
  t1059 = extract<31:24>(v10154)
  t1060 = extract<23:16>(v10154)
  t1061 = extract<15:8>(v10154)
  t1062 = extract<63:56>(v10110)
  t1063 = extract<55:48>(v10110)
  t1064 = extract<47:40>(v10110)
  t1065 = extract<39:32>(v10110)
  t1066 = extract<31:24>(v10110)
  t1067 = extract<23:16>(v10110)
  t1068 = extract<15:8>(v10110)
  t1069 = extract<63:56>(v10197)
  t1070 = extract<55:48>(v10197)
  t1071 = extract<47:40>(v10197)
  t1072 = extract<39:32>(v10197)
  t1073 = extract<31:24>(v10197)
  t1074 = extract<23:16>(v10197)
  t1075 = extract<15:8>(v10197)
  t1076 = extract<63:56>(v10226)
  t1077 = extract<55:48>(v10226)
  t1078 = extract<47:40>(v10226)
  t1079 = extract<39:32>(v10226)
  t1080 = extract<31:24>(v10226)
  t1081 = extract<23:16>(v10226)
  t1082 = extract<15:8>(v10226)
  t1083 = extract<63:56>(v10279)
  t1084 = extract<55:48>(v10279)
  t1085 = extract<47:40>(v10279)
  t1086 = extract<39:32>(v10279)
  t1087 = extract<31:24>(v10279)
  t1088 = extract<23:16>(v10279)
  t1089 = extract<15:8>(v10279)
  t1090 = extract<63:56>(v10461)
  t1091 = extract<55:48>(v10461)
  t1092 = extract<47:40>(v10461)
  t1093 = extract<39:32>(v10461)
  t1094 = extract<31:24>(v10461)
  t1095 = extract<23:16>(v10461)
  t1096 = extract<15:8>(v10461)
  t1097 = extract<63:56>(v10480)
  t1098 = extract<55:48>(v10480)
  t1099 = extract<47:40>(v10480)
  t1100 = extract<39:32>(v10480)
  t1101 = extract<31:24>(v10480)
  t1102 = extract<23:16>(v10480)
  t1103 = extract<15:8>(v10480)
  t1104 = extract<63:56>(v10132)
  t1105 = extract<55:48>(v10132)
  t1106 = extract<47:40>(v10132)
  t1107 = extract<39:32>(v10132)
  t1108 = extract<31:24>(v10132)
  t1109 = extract<23:16>(v10132)
  t1110 = extract<15:8>(v10132)
  t1111 = extract<63:56>(v10526)
  t1112 = extract<55:48>(v10526)
  t1113 = extract<47:40>(v10526)
  t1114 = extract<39:32>(v10526)
  t1115 = extract<31:24>(v10526)
  t1116 = extract<23:16>(v10526)
  t1117 = extract<15:8>(v10526)
  t1118 = extract<63:56>(v10563)
  t1119 = extract<55:48>(v10563)
  t1120 = extract<47:40>(v10563)
  t1121 = extract<39:32>(v10563)
  t1122 = extract<31:24>(v10563)
  t1123 = extract<23:16>(v10563)
  t1124 = extract<15:8>(v10563)
  t1125 = extract<63:56>(v10584)
  t1126 = extract<55:48>(v10584)
  t1127 = extract<47:40>(v10584)
  t1128 = extract<39:32>(v10584)
  t1129 = extract<31:24>(v10584)
  t1130 = extract<23:16>(v10584)
  t1131 = extract<15:8>(v10584)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18125dbb3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a1c9ed: mov rbp, rsp
    rbp = v2783;

    // 0x180a1c9f7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a1c9ff: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a1ca0b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180a1ca14: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180a1ca1c: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x180a1ca3b: mov rdx, rcx
    rdx = v2859;

    // 0x180a1ca8b: mov r15, rdi
    r15 = v2904;

    // 0x180a1ca96: imul rsi, r8
    rsi = v2879;

    // 0x180a1caa0: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180a1caac: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180a1cac7: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180a1cad3: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180a1cae2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180a1caee: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x180a1cb05: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x180a1cb2f: mov rsi, rcx
    rsi = v2859;

    // 0x180a1cb42: imul rdi, r8
    rdi = v3123;

    // 0x180a1cb56: mov rax, qword ptr [rsi + rax]
    rax = v3035;

    // 0x180a1cb6b: mov rsi, rcx
    rsi = v2859;

    // 0x180a1cb7e: imul rdi, r8
    rdi = v3187;

    // 0x180a1cb92: mov rax, qword ptr [rsi + rax]
    rax = v3035;

    // 0x180a1cbc8: mov rsi, rcx
    rsi = v2859;

    // 0x180a1cbce: sub rsi, rdi
    rsi = v3272;

    // 0x180a1cbe1: add rax, rdi
    rax = v3298;

    // 0x180a1cbe8: add rax, r9
    rax = v3306;

    // 0x180a1cc0d: mov rsi, rcx
    rsi = v2859;

    // 0x180a1cc20: imul rdi, r8
    rdi = v3362;

    // 0x180a1cc5f: mov rsi, rcx
    rsi = v2859;

    // 0x180a1cc72: imul rdi, r8
    rdi = v3443;

    // 0x180a1cc97: mov rax, rcx
    rax = v2859;

    // 0x180a1ccaa: imul rsi, r8
    rsi = v3505;

    // 0x180a1ccc1: mov rax, rcx
    rax = v2859;

    // 0x180a1ccd4: imul rsi, r8
    rsi = v3554;

    // 0x180a1ccd8: mov rax, r11
    rax = v2844;

    // 0x180a1cd05: imul r11, r8
    r11 = v3614;

    // 0x180a1cd16: mov r15, r10
    r15 = v3061;

    // 0x180a1cd19: xor r15, r8
    r15 = t1;

    // 0x180a1cd1c: imul r15, r8
    r15 = t2;

    // 0x180a1cd20: mov rcx, r15
    rcx = v3645;

    // 0x180a1cd23: shr rcx, 0x3c
    rcx = t3;

    // 0x180a1cd27: mov rax, r15
    rax = v3645;

    // 0x180a1cd2a: shr rax, 0x20
    rax = t4;

    // 0x180a1cd2e: shr rax, cl
    rax = t5;

    // 0x180a1cd34: xor rax, r15
    rax = t6;

    // 0x180a1cd37: imul rax, r8
    rax = t7;

    // 0x180a1cd45: mov r11, r10
    r11 = v3061;

    // 0x180a1cd48: xor r11, r8
    r11 = t8;

    // 0x180a1cd4b: imul r11, r8
    r11 = t9;

    // 0x180a1cd4f: mov rcx, r11
    rcx = v3704;

    // 0x180a1cd52: shr rcx, 0x3c
    rcx = t10;

    // 0x180a1cd56: mov r15, r11
    r15 = v3704;

    // 0x180a1cd59: shr r15, 0x20
    r15 = t11;

    // 0x180a1cd5d: shr r15, cl
    r15 = t12;

    // 0x180a1cd60: xor r15, r11
    r15 = t13;

    // 0x180a1cd63: imul r15, r8
    r15 = t14;

    // 0x180a1cd67: xor r15, rax
    r15 = t15;

    // 0x180a1cd74: add r8, r15
    r8 = t16;

    // 0x180a1cd81: mov r13, r10
    r13 = v3061;

    // 0x180a1cd84: xor r13, r15
    r13 = t17;

    // 0x180a1cd87: imul r13, r15
    r13 = t18;

    // 0x180a1cd8b: mov rcx, r13
    rcx = v3772;

    // 0x180a1cd8e: shr rcx, 0x3c
    rcx = t19;

    // 0x180a1cd92: mov r11, r13
    r11 = v3772;

    // 0x180a1cd95: shr r11, 0x20
    r11 = t20;

    // 0x180a1cd99: shr r11, cl
    r11 = t21;

    // 0x180a1cd9c: xor r11, r13
    r11 = t22;

    // 0x180a1cd9f: imul r11, r15
    r11 = t23;

    // 0x180a1cda3: xor r11, rax
    r11 = t24;

    // 0x180a1cdb0: mov rdx, r10
    rdx = v3061;

    // 0x180a1cdb3: xor rdx, r15
    rdx = t25;

    // 0x180a1cdb6: imul rdx, r15
    rdx = t26;

    // 0x180a1cdba: mov rcx, rdx
    rcx = v3830;

    // 0x180a1cdbd: shr rcx, 0x3c
    rcx = t27;

    // 0x180a1cdc1: mov r13, rdx
    r13 = v3830;

    // 0x180a1cdc4: shr r13, 0x20
    r13 = t28;

    // 0x180a1cdc8: shr r13, cl
    r13 = t29;

    // 0x180a1cdd5: xor rcx, r11
    rcx = t30;

    // 0x180a1cdd8: xor r13, rdx
    r13 = t31;

    // 0x180a1cddb: imul r13, r15
    r13 = t32;

    // 0x180a1cddf: xor r13, rax
    r13 = t33;

    // 0x180a1cdec: xor rdx, r13
    rdx = t34;

    // 0x180a1cdf2: or rdx, rcx
    rdx = t35;

    // 0x180a1cdf5: sete r11b
    r11 = t36;

    // 0x180a1ce03: xor r10, rdx
    r10 = t37;

    // 0x180a1ce06: imul r10, rdx
    r10 = t38;

    // 0x180a1ce0a: mov rcx, r10
    rcx = v3920;

    // 0x180a1ce0d: shr rcx, 0x3c
    rcx = t39;

    // 0x180a1ce11: mov r15, r10
    r15 = v3920;

    // 0x180a1ce14: shr r15, 0x20
    r15 = t40;

    // 0x180a1ce18: shr r15, cl
    r15 = t41;

    // 0x180a1ce25: mov r13, qword ptr [rbp - 0x20]
    r13 = v2996;

    // 0x180a1ce2d: xor r15, r10
    r15 = t42;

    // 0x180a1ce30: imul r15, rdx
    r15 = t43;

    // 0x180a1ce34: xor r15, rax
    r15 = t44;

    // 0x180a1ce49: sete al
    rax = t45;

    // 0x180a1ce4c: and eax, r11d
    rax = t46;

    // 0x180a1ce4f: imul rax, r8
    rax = t47;

    // 0x180a1ce53: mov r15, rax
    r15 = v4004;

    // 0x180a1ce60: mov r11, qword ptr [rbp - 0x48]
    r11 = v3153;

    // 0x180a1ce64: mov r8, r11
    r8 = v4012;

    // 0x180a1ce67: xor r8, rdx
    r8 = t48;

    // 0x180a1ce6a: imul r8, rdx
    r8 = t49;

    // 0x180a1ce6e: mov rcx, r8
    rcx = v4023;

    // 0x180a1ce71: shr rcx, 0x3c
    rcx = t50;

    // 0x180a1ce75: mov rax, r8
    rax = v4023;

    // 0x180a1ce78: shr rax, 0x20
    rax = t51;

    // 0x180a1ce7c: shr rax, cl
    rax = t52;

    // 0x180a1ce7f: xor rax, r8
    rax = t53;

    // 0x180a1ce8c: mov r10, r11
    r10 = v4012;

    // 0x180a1ce8f: xor r10, r9
    r10 = t54;

    // 0x180a1ce92: imul r10, r9
    r10 = t55;

    // 0x180a1ce96: mov rcx, r10
    rcx = v4070;

    // 0x180a1ce99: shr rcx, 0x3c
    rcx = t56;

    // 0x180a1ce9d: mov r8, r10
    r8 = v4070;

    // 0x180a1cea0: shr r8, 0x20
    r8 = t57;

    // 0x180a1cea4: shr r8, cl
    r8 = t58;

    // 0x180a1cea7: imul rax, rdx
    rax = t59;

    // 0x180a1ceab: xor r8, r10
    r8 = t60;

    // 0x180a1ceae: imul r8, r9
    r8 = t61;

    // 0x180a1ceb2: xor r8, rax
    r8 = t62;

    // 0x180a1cebf: mov r9, r11
    r9 = v4012;

    // 0x180a1cec2: mov r13, r11
    r13 = v4012;

    // 0x180a1cec5: xor r9, rdx
    r9 = t63;

    // 0x180a1cec8: imul r9, rdx
    r9 = t64;

    // 0x180a1cecc: mov rcx, r9
    rcx = v4134;

    // 0x180a1cecf: shr rcx, 0x3c
    rcx = t65;

    // 0x180a1ced3: mov r10, r9
    r10 = v4134;

    // 0x180a1ced6: shr r10, 0x20
    r10 = t66;

    // 0x180a1ceda: shr r10, cl
    r10 = t67;

    // 0x180a1cee7: xor rcx, r8
    rcx = t68;

    // 0x180a1ceea: xor r10, r9
    r10 = t69;

    // 0x180a1ceed: imul r10, rdx
    r10 = t70;

    // 0x180a1cef1: xor r10, rax
    r10 = t71;

    // 0x180a1cefe: xor r8, r10
    r8 = t72;

    // 0x180a1cf18: mov r11, r15
    r11 = v4008;

    // 0x180a1cf1f: sub rdx, r15
    rdx = t73;

    // 0x180a1cf22: add rdx, 0x6b0ab
    rdx = t74;

    // 0x180a1cf2d: or r8, rcx
    r8 = t75;

    // 0x180a1cf30: sete r8b
    r8 = t76;

    // 0x180a1cf3e: mov r10, r13
    r10 = v4125;

    // 0x180a1cf41: xor r10, r9
    r10 = t77;

    // 0x180a1cf44: imul r10, r9
    r10 = t78;

    // 0x180a1cf48: mov rcx, r10
    rcx = v4274;

    // 0x180a1cf4b: shr rcx, 0x3c
    rcx = t79;

    // 0x180a1cf4f: mov r15, r10
    r15 = v4274;

    // 0x180a1cf52: shr r15, 0x20
    r15 = t80;

    // 0x180a1cf56: shr r15, cl
    r15 = t81;

    // 0x180a1cf59: xor r15, r10
    r15 = t82;

    // 0x180a1cf5c: imul r15, r9
    r15 = t83;

    // 0x180a1cf63: xor r15, rax
    r15 = t84;

    // 0x180a1cf7a: sete r8b
    r8 = t85;

    // 0x180a1cf7e: mov r15, r8
    r15 = v4356;

    // 0x180a1cf8b: mov r9, r13
    r9 = v4125;

    // 0x180a1cf8e: xor r9, r8
    r9 = t86;

    // 0x180a1cf91: imul r9, r8
    r9 = t87;

    // 0x180a1cf95: mov rcx, r9
    rcx = v4371;

    // 0x180a1cf98: shr rcx, 0x3c
    rcx = t88;

    // 0x180a1cf9c: mov r10, r9
    r10 = v4371;

    // 0x180a1cf9f: shr r10, 0x20
    r10 = t89;

    // 0x180a1cfa3: shr r10, cl
    r10 = t90;

    // 0x180a1cfb1: xor r10, r9
    r10 = t91;

    // 0x180a1cfb4: imul r10, r8
    r10 = t92;

    // 0x180a1cfb8: xor r10, rax
    r10 = t93;

    // 0x180a1cfbb: add rdx, r11
    rdx = v4221;

    // 0x180a1cfbe: sub r10, rdx
    r10 = t94;

    // 0x180a1cfcb: add r14, r10
    r14 = t95;

    // 0x180a1cfd2: add r14, rdx
    r14 = v4438;

    // 0x180a1cfdf: mov r12, qword ptr [rbp - 0x18]
    r12 = v3048;

    // 0x180a1cfe3: mov rax, r12
    rax = v4478;

    // 0x180a1cfe6: xor rax, r8
    rax = v4476;

    // 0x180a1cfed: mov rcx, rax
    rcx = v4489;

    // 0x180a1cff4: mov rdx, rax
    rdx = v4489;

    // 0x180a1d00b: mov r10, r12
    r10 = v4478;

    // 0x180a1d00e: xor r10, r9
    r10 = v4525;

    // 0x180a1d015: mov rcx, r10
    rcx = v4536;

    // 0x180a1d01c: mov rax, r10
    rax = v4536;

    // 0x180a1d03e: mov r9, r12
    r9 = v4478;

    // 0x180a1d041: xor r9, r8
    r9 = v4587;

    // 0x180a1d048: mov rcx, r9
    rcx = v4598;

    // 0x180a1d04f: mov r10, r9
    r10 = v4598;

    // 0x180a1d080: mov r15, qword ptr [rbp - 0x28]
    r15 = v2904;

    // 0x180a1d091: sub r9, r14
    r9 = t96;

    // 0x180a1d0a0: mov r13, r9
    r13 = v4697;

    // 0x180a1d0b3: mov r9, r12
    r9 = v4478;

    // 0x180a1d0b6: xor r9, r8
    r9 = v4712;

    // 0x180a1d0bd: mov rcx, r9
    rcx = v4723;

    // 0x180a1d0c4: mov r10, r9
    r10 = v4723;

    // 0x180a1d0d8: mov r11, qword ptr [rbp - 0x50]
    r11 = v3022;

    // 0x180a1d108: mov r9, rdi
    r9 = v4808;

    // 0x180a1d119: mov rdi, r12
    rdi = v4478;

    // 0x180a1d11c: xor rdi, rdx
    rdi = v4828;

    // 0x180a1d123: mov rcx, rdi
    rcx = v4839;

    // 0x180a1d12a: mov r8, rdi
    r8 = v4839;

    // 0x180a1d13e: sub r8, r14
    r8 = t97;

    // 0x180a1d141: sub r8, r13
    r8 = v4886;

    // 0x180a1d144: mov r11, r13
    r11 = v4701;

    // 0x180a1d151: add r13, r8
    r13 = t98;

    // 0x180a1d174: mov r12, qword ptr [rbp - 0x88]
    r12 = v2818;

    // 0x180a1d17b: mov r8, r12
    r8 = v4939;

    // 0x180a1d17e: xor r8, rdi
    r8 = t99;

    // 0x180a1d181: imul r8, rdi
    r8 = t100;

    // 0x180a1d185: mov rcx, r8
    rcx = v4950;

    // 0x180a1d188: shr rcx, 0x3c
    rcx = t101;

    // 0x180a1d18c: mov rdx, r8
    rdx = v4950;

    // 0x180a1d18f: shr rdx, 0x20
    rdx = t102;

    // 0x180a1d193: shr rdx, cl
    rdx = t103;

    // 0x180a1d1a0: mov r10, qword ptr [rbp - 0x10]
    r10 = v3217;

    // 0x180a1d1a8: xor rdx, r8
    rdx = t104;

    // 0x180a1d1ab: imul rdx, rdi
    rdx = t105;

    // 0x180a1d1b9: mov r8, r12
    r8 = v4939;

    // 0x180a1d1bc: xor r8, rsi
    r8 = t106;

    // 0x180a1d1bf: imul r8, rsi
    r8 = t107;

    // 0x180a1d1c3: mov rcx, r8
    rcx = v5016;

    // 0x180a1d1c6: shr rcx, 0x3c
    rcx = t108;

    // 0x180a1d1ca: mov rdi, r8
    rdi = v5016;

    // 0x180a1d1cd: shr rdi, 0x20
    rdi = t109;

    // 0x180a1d1d1: shr rdi, cl
    rdi = t110;

    // 0x180a1d1d4: xor rdi, r8
    rdi = t111;

    // 0x180a1d1d7: imul rdi, rsi
    rdi = t112;

    // 0x180a1d1db: xor rdx, rdi
    rdx = t113;

    // 0x180a1d1e8: mov r8, r12
    r8 = v4939;

    // 0x180a1d1eb: xor r8, rsi
    r8 = t114;

    // 0x180a1d1ee: imul r8, rsi
    r8 = t115;

    // 0x180a1d1f2: mov rcx, r8
    rcx = v5074;

    // 0x180a1d1f5: shr rcx, 0x3c
    rcx = t116;

    // 0x180a1d1f9: mov r9, r8
    r9 = v5074;

    // 0x180a1d1fc: shr r9, 0x20
    r9 = t117;

    // 0x180a1d200: shr r9, cl
    r9 = t118;

    // 0x180a1d20d: xor rcx, rdx
    rcx = t119;

    // 0x180a1d210: xor r9, r8
    r9 = t120;

    // 0x180a1d213: imul r9, rsi
    r9 = t121;

    // 0x180a1d217: xor r9, rdi
    r9 = t122;

    // 0x180a1d224: xor rdx, r9
    rdx = t123;

    // 0x180a1d227: or rdx, rcx
    rdx = t124;

    // 0x180a1d234: mov r8, r12
    r8 = v4939;

    // 0x180a1d237: xor r8, rsi
    r8 = t125;

    // 0x180a1d23a: imul r8, rsi
    r8 = t126;

    // 0x180a1d23e: mov rcx, r8
    rcx = v5157;

    // 0x180a1d241: shr rcx, 0x3c
    rcx = t127;

    // 0x180a1d245: mov r9, r8
    r9 = v5157;

    // 0x180a1d248: shr r9, 0x20
    r9 = t128;

    // 0x180a1d24c: shr r9, cl
    r9 = t129;

    // 0x180a1d24f: xor r9, r8
    r9 = t130;

    // 0x180a1d252: imul r9, rsi
    r9 = t131;

    // 0x180a1d256: xor r9, rdi
    r9 = t132;

    // 0x180a1d263: xor rcx, r9
    rcx = t133;

    // 0x180a1d272: add r8, r14
    r8 = v4468;

    // 0x180a1d27f: sub r10, r8
    r10 = t134;

    // 0x180a1d28a: or rcx, rdx
    rcx = t135;

    // 0x180a1d292: sete cl
    rcx = t136;

    // 0x180a1d2a5: mov rsi, r12
    rsi = v4939;

    // 0x180a1d2a8: xor rsi, rax
    rsi = t137;

    // 0x180a1d2ab: imul rsi, rax
    rsi = t138;

    // 0x180a1d2af: mov rcx, rsi
    rcx = v5299;

    // 0x180a1d2b2: shr rcx, 0x3c
    rcx = t139;

    // 0x180a1d2b6: mov rdx, rsi
    rdx = v5299;

    // 0x180a1d2b9: shr rdx, 0x20
    rdx = t140;

    // 0x180a1d2bd: shr rdx, cl
    rdx = t141;

    // 0x180a1d2c0: xor rdx, rsi
    rdx = t142;

    // 0x180a1d2c3: imul rdx, rax
    rdx = t143;

    // 0x180a1d2c7: xor rdx, rdi
    rdx = t144;

    // 0x180a1d2ca: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x180a1d2ce: add r8, r9
    r8 = t145;

    // 0x180a1d307: add r9, rdx
    r9 = t146;

    // 0x180a1d30a: sub rdx, r14
    rdx = t147;

    // 0x180a1d30d: sub rdx, r11
    rdx = v5431;

    // 0x180a1d310: sub rdx, r13
    rdx = v5439;

    // 0x180a1d313: sub rdx, r10
    rdx = v5447;

    // 0x180a1d320: add r14, rdx
    r14 = t148;

    // 0x180a1d323: add r8, r10
    r8 = v5348;

    // 0x180a1d330: add r10, r8
    r10 = t149;

    // 0x180a1d333: mov rax, qword ptr [rbp - 0x10]
    rax = v5270;

    // 0x180a1d33b: add r10, r14
    r10 = v5483;

    // 0x180a1d374: mov r13, rbx
    r13 = v5554;

    // 0x180a1d377: or r13, qword ptr [rbp - 0x38]
    r13 = v5561;

    // 0x180a1d37b: or r13, r15
    r13 = v5563;

    // 0x180a1d37e: or r13, rax
    r13 = v5570;

    // 0x180a1d381: mov r15, qword ptr [rbp - 0x28]
    r15 = v4808;

    // 0x180a1d385: or r13, r15
    r13 = v5577;

    // 0x180a1d388: or r13, qword ptr [rbp - 0x40]
    r13 = v5586;

    // 0x180a1d38c: mov rax, qword ptr [rbp - 0x20]
    rax = v2996;

    // 0x180a1d390: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2983;

    // 0x180a1d397: sub rax, rcx
    rax = t150;

    // 0x180a1d39a: imul rax, r13
    rax = v5604;

    // 0x180a1d39e: add rax, rcx
    rax = t151;

    // 0x180a1d3a5: mov rax, qword ptr [rbp - 0x18]
    rax = v3048;

    // 0x180a1d3a9: sub rax, rcx
    rax = t152;

    // 0x180a1d3ac: imul rax, r13
    rax = v5637;

    // 0x180a1d3b0: add rax, rcx
    rax = t153;

    // 0x180a1d3b7: mov rax, r12
    rax = v4939;

    // 0x180a1d3ba: sub rcx, r12
    rcx = t154;

    // 0x180a1d3bd: imul rcx, r13
    rcx = v5670;

    // 0x180a1d3c1: add rcx, r12
    rcx = t155;

    // 0x180a1d3c4: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3063;

    // 0x180a1d3cb: sub r12, rax
    r12 = t156;

    // 0x180a1d3ce: imul r12, r13
    r12 = v5692;

    // 0x180a1d3d2: add r12, rax
    r12 = t157;

    // 0x180a1d3d5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3153;

    // 0x180a1d3d9: sub rax, rdx
    rax = t158;

    // 0x180a1d3dc: imul rax, r13
    rax = v5714;

    // 0x180a1d3e0: add rax, rdx
    rax = t159;

    // 0x180a1d3e3: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x180a1d3f2: mov rax, qword ptr [rbp - 0x20]
    rax = v5616;

    // 0x180a1d3fd: mov rax, qword ptr [rbp - 0xb8]
    rax = v3009;

    // 0x180a1d404: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3328;

    // 0x180a1d40b: sub rax, rdx
    rax = v5782;

    // 0x180a1d412: add rax, rdx
    rax = v5784;

    // 0x180a1d41c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3022;

    // 0x180a1d420: sub rcx, r14
    rcx = t160;

    // 0x180a1d42d: add rax, rcx
    rax = t161;

    // 0x180a1d430: imul rax, r13
    rax = v5829;

    // 0x180a1d441: add rcx, rax
    rcx = t162;

    // 0x180a1d452: mov r10, r15
    r10 = v5584;

    // 0x180a1d455: or r10, qword ptr [rbp - 0x38]
    r10 = v4684;

    // 0x180a1d459: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3035;

    // 0x180a1d460: sub r14, rsi
    r14 = t163;

    // 0x180a1d46d: add r14, rax
    r14 = t164;

    // 0x180a1d470: mov r13, qword ptr [rbp - 0x40]
    r13 = v4402;

    // 0x180a1d474: or rbx, r13
    rbx = v5554;

    // 0x180a1d477: imul rbx, r14
    rbx = v5899;

    // 0x180a1d47b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3076;

    // 0x180a1d485: sub rcx, rbx
    rcx = t165;

    // 0x180a1d488: add rcx, rax
    rcx = t166;

    // 0x180a1d48b: mov r15, qword ptr [rbp - 0x60]
    r15 = v5222;

    // 0x180a1d493: sub r9, rdi
    r9 = v5423;

    // 0x180a1d4a0: add rax, r9
    rax = t167;

    // 0x180a1d4a3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5270;

    // 0x180a1d4ab: or r9, r15
    r9 = v5946;

    // 0x180a1d4ae: sub r14, rbx
    r14 = t168;

    // 0x180a1d4b1: add rbx, rsi
    rbx = t169;

    // 0x180a1d4b8: sub r14, rcx
    r14 = v5983;

    // 0x180a1d4bb: add rbx, rcx
    rbx = v5991;

    // 0x180a1d4c8: add rcx, rbx
    rcx = t170;

    // 0x180a1d4cf: add rcx, r14
    rcx = v6021;

    // 0x180a1d4d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5649;

    // 0x180a1d4eb: sub r11, rdx
    r11 = v5536;

    // 0x180a1d4ff: add rcx, rdx
    rcx = v5784;

    // 0x180a1d509: add rdi, qword ptr [rbp - 0x70]
    rdi = v5358;

    // 0x180a1d51a: add rcx, rax
    rcx = v6127;

    // 0x180a1d524: mov rax, qword ptr [rbp - 0x30]
    rax = v5386;

    // 0x180a1d528: add rax, qword ptr [rbp - 0x80]
    rax = t171;

    // 0x180a1d533: mov rdx, r13
    rdx = v5907;

    // 0x180a1d536: or rdx, qword ptr [rbp - 0x90]
    rdx = v4201;

    // 0x180a1d563: add rcx, rdx
    rcx = v6196;

    // 0x180a1d56a: sub rdx, rcx
    rdx = v6192;

    // 0x180a1d577: add rsi, rdx
    rsi = v6218;

    // 0x180a1d57e: add rax, qword ptr [rbp - 0x58]
    rax = v2831;

    // 0x180a1d582: add rax, rcx
    rax = v6232;

    // 0x180a1d585: add rax, rsi
    rax = v6240;

    // 0x180a1d595: add rcx, qword ptr [rbp - 0x68]
    rcx = t172;

    // 0x180a1d599: mov r12, r8
    r12 = v5734;

    // 0x180a1d5a3: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6135;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6156;

    // 0x180390c4e: mov rsp, r12
    rsp = v6274;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;

    // 0x180390c85: mov r12, rsp
    r12 = v7098;

    // 0x1810789b4: mov rax, qword ptr [r12]
    rax = v5497;

    // 0x1810789c2: add rcx, rax
    rcx = t185;

    // 0x1810789d3: add rdx, rax
    rdx = t186;

    // 0x1810789de: add rcx, qword ptr [r12 + 0x50]
    rcx = t187;

    // 0x1810789ed: add rax, rcx
    rax = t188;

    // 0x180a1c9ed: mov rbp, rsp
    rbp = v7190;

    // 0x180a1c9f7: mov rax, qword ptr [r12]
    rax = v7130;

    // 0x180a1c9ff: mov rax, qword ptr [r12 + 0x38]
    rax = v5726;

    // 0x180a1ca1c: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v7151;

    // 0x180a1ca2e: xor rax, rbx
    rax = t189;

    // 0x180a1ca3b: mov rdx, rcx
    rdx = v7266;

    // 0x180a1ca3e: sub rdx, rax
    rdx = t190;

    // 0x180a1ca4b: add rsi, rdx
    rsi = t191;

    // 0x180a1ca5d: seta dil
    rdi = t192;

    // 0x180a1ca71: seta r14b
    r14 = t193;

    // 0x180a1ca82: setb dl
    rdx = t194;

    // 0x180a1ca88: or dl, dil
    rdx = t195;

    // 0x180a1ca8b: mov r15, rdi
    r15 = v7311;

    // 0x180a1ca92: movzx r8d, dl
    r8 = t196;

    // 0x180a1ca96: imul rsi, r8
    rsi = t197;

    // 0x180a1ca9a: add rax, r11
    rax = t198;

    // 0x180a1ca9d: add rax, rsi
    rax = t199;

    // 0x180a1caa0: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5682;

    // 0x180a1caac: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5769;

    // 0x180a1cac7: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v5851;

    // 0x180a1cad3: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6033;

    // 0x180a1cae2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6052;

    // 0x180a1caee: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x180a1caf6: mov rdx, qword ptr [r12 + 0x190]
    rdx = v5704;

    // 0x180a1cb2c: xor rax, rbx
    rax = t200;

    // 0x180a1cb2f: mov rsi, rcx
    rsi = v7266;

    // 0x180a1cb32: sub rsi, rax
    rsi = t201;

    // 0x180a1cb3f: add rdi, rsi
    rdi = t202;

    // 0x180a1cb42: imul rdi, r8
    rdi = t203;

    // 0x180a1cb46: add rax, r11
    rax = t204;

    // 0x180a1cb49: add rax, rdi
    rax = t205;

    // 0x180a1cb56: mov rax, qword ptr [rsi + rax]
    rax = v7444;

    // 0x180a1cb68: xor rax, rbx
    rax = t206;

    // 0x180a1cb6b: mov rsi, rcx
    rsi = v7266;

    // 0x180a1cb6e: sub rsi, rax
    rsi = t207;

    // 0x180a1cb7b: add rdi, rsi
    rdi = t208;

    // 0x180a1cb7e: imul rdi, r8
    rdi = t209;

    // 0x180a1cb82: add rax, r11
    rax = t210;

    // 0x180a1cb85: add rax, rdi
    rax = t211;

    // 0x180a1cb92: mov rax, qword ptr [rsi + rax]
    rax = v7444;

    // 0x180a1cba4: xor rax, rbx
    rax = t212;

    // 0x180a1cbb1: xor rsi, rbx
    rsi = t213;

    // 0x180a1cbb4: sub rsi, rax
    rsi = t214;

    // 0x180a1cbc1: add rdi, rsi
    rdi = t215;

    // 0x180a1cbc4: imul rdi, r14
    rdi = t216;

    // 0x180a1cbc8: mov rsi, rcx
    rsi = v7266;

    // 0x180a1cbcb: sub rsi, rax
    rsi = t217;

    // 0x180a1cbce: sub rsi, rdi
    rsi = t218;

    // 0x180a1cbdb: add r9, rsi
    r9 = t219;

    // 0x180a1cbde: add rax, r11
    rax = t220;

    // 0x180a1cbe1: add rax, rdi
    rax = t221;

    // 0x180a1cbe4: imul r9, r15
    r9 = t222;

    // 0x180a1cbe8: add rax, r9
    rax = t223;

    // 0x180a1cbf5: mov rdx, qword ptr [rsi + rax]
    rdx = v7444;

    // 0x180a1cc0a: xor rax, rbx
    rax = t224;

    // 0x180a1cc0d: mov rsi, rcx
    rsi = v7266;

    // 0x180a1cc10: sub rsi, rax
    rsi = t225;

    // 0x180a1cc1d: add rdi, rsi
    rdi = t226;

    // 0x180a1cc20: imul rdi, r8
    rdi = t227;

    // 0x180a1cc24: add rax, r11
    rax = t228;

    // 0x180a1cc27: add rax, rdi
    rax = t229;

    // 0x180a1cc34: xor rsi, rbx
    rsi = t230;

    // 0x180a1cc41: add rdi, rsi
    rdi = t231;

    // 0x180a1cc5c: xor rax, rbx
    rax = t232;

    // 0x180a1cc5f: mov rsi, rcx
    rsi = v7266;

    // 0x180a1cc62: sub rsi, rax
    rsi = t233;

    // 0x180a1cc6f: add rdi, rsi
    rdi = t234;

    // 0x180a1cc72: imul rdi, r8
    rdi = t235;

    // 0x180a1cc76: add rax, r11
    rax = t236;

    // 0x180a1cc79: add rax, rdi
    rax = t237;

    // 0x180a1cc94: xor r9, rbx
    r9 = t238;

    // 0x180a1cc97: mov rax, rcx
    rax = v7266;

    // 0x180a1cc9a: sub rax, r9
    rax = t239;

    // 0x180a1cca7: add rsi, rax
    rsi = t240;

    // 0x180a1ccaa: imul rsi, r8
    rsi = t241;

    // 0x180a1ccae: add r9, r11
    r9 = t242;

    // 0x180a1ccb1: add r9, rsi
    r9 = t243;

    // 0x180a1ccbe: xor rdi, rbx
    rdi = t244;

    // 0x180a1ccc1: mov rax, rcx
    rax = v7266;

    // 0x180a1ccc4: sub rax, rdi
    rax = t245;

    // 0x180a1ccd1: add rsi, rax
    rsi = t246;

    // 0x180a1ccd4: imul rsi, r8
    rsi = t247;

    // 0x180a1ccd8: mov rax, r11
    rax = v7251;

    // 0x180a1cce2: add rdi, r11
    rdi = t248;

    // 0x180a1cce5: add rdi, rsi
    rdi = t249;

    // 0x180a1ccf2: xor rsi, rbx
    rsi = t250;

    // 0x180a1ccf5: sub rcx, rsi
    rcx = t251;

    // 0x180a1cd02: add r11, rcx
    r11 = t252;

    // 0x180a1cd05: imul r11, r8
    r11 = t253;

    // 0x180a1cd09: add rsi, rax
    rsi = t254;

    // 0x180a1cd16: mov r15, r10
    r15 = v7470;

    // 0x180a1cd19: xor r15, r8
    r15 = t255;

    // 0x180a1cd1c: imul r15, r8
    r15 = t256;

    // 0x180a1cd20: mov rcx, r15
    rcx = v8054;

    // 0x180a1cd23: shr rcx, 0x3c
    rcx = t257;

    // 0x180a1cd27: mov rax, r15
    rax = v8054;

    // 0x180a1cd2a: shr rax, 0x20
    rax = t258;

    // 0x180a1cd2e: shr rax, cl
    rax = t259;

    // 0x180a1cd31: add rsi, r11
    rsi = t260;

    // 0x180a1cd34: xor rax, r15
    rax = t261;

    // 0x180a1cd37: imul rax, r8
    rax = t262;

    // 0x180a1cd45: mov r11, r10
    r11 = v7470;

    // 0x180a1cd48: xor r11, r8
    r11 = t263;

    // 0x180a1cd4b: imul r11, r8
    r11 = t264;

    // 0x180a1cd4f: mov rcx, r11
    rcx = v8113;

    // 0x180a1cd52: shr rcx, 0x3c
    rcx = t265;

    // 0x180a1cd56: mov r15, r11
    r15 = v8113;

    // 0x180a1cd59: shr r15, 0x20
    r15 = t266;

    // 0x180a1cd5d: shr r15, cl
    r15 = t267;

    // 0x180a1cd60: xor r15, r11
    r15 = t268;

    // 0x180a1cd63: imul r15, r8
    r15 = t269;

    // 0x180a1cd67: xor r15, rax
    r15 = t270;

    // 0x180a1cd74: add r8, r15
    r8 = t271;

    // 0x180a1cd81: mov r13, r10
    r13 = v7470;

    // 0x180a1cd84: xor r13, r15
    r13 = t272;

    // 0x180a1cd87: imul r13, r15
    r13 = t273;

    // 0x180a1cd8b: mov rcx, r13
    rcx = v8181;

    // 0x180a1cd8e: shr rcx, 0x3c
    rcx = t274;

    // 0x180a1cd92: mov r11, r13
    r11 = v8181;

    // 0x180a1cd95: shr r11, 0x20
    r11 = t275;

    // 0x180a1cd99: shr r11, cl
    r11 = t276;

    // 0x180a1cd9c: xor r11, r13
    r11 = t277;

    // 0x180a1cd9f: imul r11, r15
    r11 = t278;

    // 0x180a1cda3: xor r11, rax
    r11 = t279;

    // 0x180a1cdb0: mov rdx, r10
    rdx = v7470;

    // 0x180a1cdb3: xor rdx, r15
    rdx = t280;

    // 0x180a1cdb6: imul rdx, r15
    rdx = t281;

    // 0x180a1cdba: mov rcx, rdx
    rcx = v8239;

    // 0x180a1cdbd: shr rcx, 0x3c
    rcx = t282;

    // 0x180a1cdc1: mov r13, rdx
    r13 = v8239;

    // 0x180a1cdc4: shr r13, 0x20
    r13 = t283;

    // 0x180a1cdc8: shr r13, cl
    r13 = t284;

    // 0x180a1cdd5: xor rcx, r11
    rcx = t285;

    // 0x180a1cdd8: xor r13, rdx
    r13 = t286;

    // 0x180a1cddb: imul r13, r15
    r13 = t287;

    // 0x180a1cddf: xor r13, rax
    r13 = t288;

    // 0x180a1cdec: xor rdx, r13
    rdx = t289;

    // 0x180a1cdf2: or rdx, rcx
    rdx = t290;

    // 0x180a1cdf5: sete r11b
    r11 = t291;

    // 0x180a1ce03: xor r10, rdx
    r10 = t292;

    // 0x180a1ce06: imul r10, rdx
    r10 = t293;

    // 0x180a1ce0a: mov rcx, r10
    rcx = v8329;

    // 0x180a1ce0d: shr rcx, 0x3c
    rcx = t294;

    // 0x180a1ce11: mov r15, r10
    r15 = v8329;

    // 0x180a1ce14: shr r15, 0x20
    r15 = t295;

    // 0x180a1ce18: shr r15, cl
    r15 = t296;

    // 0x180a1ce25: mov r13, qword ptr [rbp - 0x20]
    r13 = v7405;

    // 0x180a1ce2d: xor r15, r10
    r15 = t297;

    // 0x180a1ce30: imul r15, rdx
    r15 = t298;

    // 0x180a1ce34: xor r15, rax
    r15 = t299;

    // 0x180a1ce49: sete al
    rax = t300;

    // 0x180a1ce4c: and eax, r11d
    rax = t301;

    // 0x180a1ce4f: imul rax, r8
    rax = t302;

    // 0x180a1ce53: mov r15, rax
    r15 = v8413;

    // 0x180a1ce60: mov r11, qword ptr [rbp - 0x48]
    r11 = v7562;

    // 0x180a1ce64: mov r8, r11
    r8 = v8421;

    // 0x180a1ce67: xor r8, rdx
    r8 = t303;

    // 0x180a1ce6a: imul r8, rdx
    r8 = t304;

    // 0x180a1ce6e: mov rcx, r8
    rcx = v8432;

    // 0x180a1ce71: shr rcx, 0x3c
    rcx = t305;

    // 0x180a1ce75: mov rax, r8
    rax = v8432;

    // 0x180a1ce78: shr rax, 0x20
    rax = t306;

    // 0x180a1ce7c: shr rax, cl
    rax = t307;

    // 0x180a1ce7f: xor rax, r8
    rax = t308;

    // 0x180a1ce8c: mov r10, r11
    r10 = v8421;

    // 0x180a1ce8f: xor r10, r9
    r10 = t309;

    // 0x180a1ce92: imul r10, r9
    r10 = t310;

    // 0x180a1ce96: mov rcx, r10
    rcx = v8479;

    // 0x180a1ce99: shr rcx, 0x3c
    rcx = t311;

    // 0x180a1ce9d: mov r8, r10
    r8 = v8479;

    // 0x180a1cea0: shr r8, 0x20
    r8 = t312;

    // 0x180a1cea4: shr r8, cl
    r8 = t313;

    // 0x180a1cea7: imul rax, rdx
    rax = t314;

    // 0x180a1ceab: xor r8, r10
    r8 = t315;

    // 0x180a1ceae: imul r8, r9
    r8 = t316;

    // 0x180a1ceb2: xor r8, rax
    r8 = t317;

    // 0x180a1cebf: mov r9, r11
    r9 = v8421;

    // 0x180a1cec2: mov r13, r11
    r13 = v8421;

    // 0x180a1cec5: xor r9, rdx
    r9 = t318;

    // 0x180a1cec8: imul r9, rdx
    r9 = t319;

    // 0x180a1cecc: mov rcx, r9
    rcx = v8543;

    // 0x180a1cecf: shr rcx, 0x3c
    rcx = t320;

    // 0x180a1ced3: mov r10, r9
    r10 = v8543;

    // 0x180a1ced6: shr r10, 0x20
    r10 = t321;

    // 0x180a1ceda: shr r10, cl
    r10 = t322;

    // 0x180a1cee7: xor rcx, r8
    rcx = t323;

    // 0x180a1ceea: xor r10, r9
    r10 = t324;

    // 0x180a1ceed: imul r10, rdx
    r10 = t325;

    // 0x180a1cef1: xor r10, rax
    r10 = t326;

    // 0x180a1cefe: xor r8, r10
    r8 = t327;

    // 0x180a1cf01: mov r9d, ebx
    r9 = t328;

    // 0x180a1cf04: and r9d, r14d
    r9 = t329;

    // 0x180a1cf18: mov r11, r15
    r11 = v8417;

    // 0x180a1cf1f: sub rdx, r15
    rdx = t330;

    // 0x180a1cf22: add rdx, 0x6b0ab
    rdx = t331;

    // 0x180a1cf29: imul rdx, r9
    rdx = t332;

    // 0x180a1cf2d: or r8, rcx
    r8 = t333;

    // 0x180a1cf30: sete r8b
    r8 = t334;

    // 0x180a1cf3e: mov r10, r13
    r10 = v8534;

    // 0x180a1cf41: xor r10, r9
    r10 = t335;

    // 0x180a1cf44: imul r10, r9
    r10 = t336;

    // 0x180a1cf48: mov rcx, r10
    rcx = v8685;

    // 0x180a1cf4b: shr rcx, 0x3c
    rcx = t337;

    // 0x180a1cf4f: mov r15, r10
    r15 = v8685;

    // 0x180a1cf52: shr r15, 0x20
    r15 = t338;

    // 0x180a1cf56: shr r15, cl
    r15 = t339;

    // 0x180a1cf59: xor r15, r10
    r15 = t340;

    // 0x180a1cf5c: imul r15, r9
    r15 = t341;

    // 0x180a1cf60: and r14b, r8b
    r14 = t342;

    // 0x180a1cf63: xor r15, rax
    r15 = t343;

    // 0x180a1cf7a: sete r8b
    r8 = t344;

    // 0x180a1cf7e: mov r15, r8
    r15 = v8767;

    // 0x180a1cf8b: mov r9, r13
    r9 = v8534;

    // 0x180a1cf8e: xor r9, r8
    r9 = t345;

    // 0x180a1cf91: imul r9, r8
    r9 = t346;

    // 0x180a1cf95: mov rcx, r9
    rcx = v8782;

    // 0x180a1cf98: shr rcx, 0x3c
    rcx = t347;

    // 0x180a1cf9c: mov r10, r9
    r10 = v8782;

    // 0x180a1cf9f: shr r10, 0x20
    r10 = t348;

    // 0x180a1cfa3: shr r10, cl
    r10 = t349;

    // 0x180a1cfa6: movzx ecx, r14b
    rcx = t350;

    // 0x180a1cfaa: and r15d, ecx
    r15 = t351;

    // 0x180a1cfb1: xor r10, r9
    r10 = t352;

    // 0x180a1cfb4: imul r10, r8
    r10 = t353;

    // 0x180a1cfb8: xor r10, rax
    r10 = t354;

    // 0x180a1cfbb: add rdx, r11
    rdx = t355;

    // 0x180a1cfbe: sub r10, rdx
    r10 = t356;

    // 0x180a1cfcb: add r14, r10
    r14 = t357;

    // 0x180a1cfce: imul r14, r15
    r14 = t358;

    // 0x180a1cfd2: add r14, rdx
    r14 = t359;

    // 0x180a1cfdf: mov r12, qword ptr [rbp - 0x18]
    r12 = v7457;

    // 0x180a1cfe3: mov rax, r12
    rax = v8892;

    // 0x180a1cfe6: xor rax, r8
    rax = t360;

    // 0x180a1cfe9: imul rax, r8
    rax = t361;

    // 0x180a1cfed: mov rcx, rax
    rcx = v8903;

    // 0x180a1cff0: shr rcx, 0x3c
    rcx = t362;

    // 0x180a1cff4: mov rdx, rax
    rdx = v8903;

    // 0x180a1cff7: shr rdx, 0x20
    rdx = t363;

    // 0x180a1cffb: shr rdx, cl
    rdx = t364;

    // 0x180a1cffe: xor rdx, rax
    rdx = t365;

    // 0x180a1d00b: mov r10, r12
    r10 = v8892;

    // 0x180a1d00e: xor r10, r9
    r10 = t366;

    // 0x180a1d011: imul r10, r9
    r10 = t367;

    // 0x180a1d015: mov rcx, r10
    rcx = v8950;

    // 0x180a1d018: shr rcx, 0x3c
    rcx = t368;

    // 0x180a1d01c: mov rax, r10
    rax = v8950;

    // 0x180a1d01f: shr rax, 0x20
    rax = t369;

    // 0x180a1d023: shr rax, cl
    rax = t370;

    // 0x180a1d026: imul rdx, r8
    rdx = t371;

    // 0x180a1d02a: xor rax, r10
    rax = t372;

    // 0x180a1d02d: imul rax, r9
    rax = t373;

    // 0x180a1d031: xor rdx, rax
    rdx = t374;

    // 0x180a1d03e: mov r9, r12
    r9 = v8892;

    // 0x180a1d041: xor r9, r8
    r9 = t375;

    // 0x180a1d044: imul r9, r8
    r9 = t376;

    // 0x180a1d048: mov rcx, r9
    rcx = v9012;

    // 0x180a1d04b: shr rcx, 0x3c
    rcx = t377;

    // 0x180a1d04f: mov r10, r9
    r10 = v9012;

    // 0x180a1d052: shr r10, 0x20
    r10 = t378;

    // 0x180a1d056: shr r10, cl
    r10 = t379;

    // 0x180a1d063: xor rcx, rdx
    rcx = t380;

    // 0x180a1d066: xor r10, r9
    r10 = t381;

    // 0x180a1d069: imul r10, r8
    r10 = t382;

    // 0x180a1d06d: xor r10, rax
    r10 = t383;

    // 0x180a1d07a: xor rdx, r10
    rdx = t384;

    // 0x180a1d07d: mov r8d, ebx
    r8 = t385;

    // 0x180a1d080: mov r15, qword ptr [rbp - 0x28]
    r15 = v7311;

    // 0x180a1d084: and r8b, r15b
    r8 = t386;

    // 0x180a1d091: sub r9, r14
    r9 = t387;

    // 0x180a1d094: movzx r8d, r8b
    r8 = t388;

    // 0x180a1d09c: imul r9, r8
    r9 = t389;

    // 0x180a1d0a0: mov r13, r9
    r13 = v9114;

    // 0x180a1d0a3: or rdx, rcx
    rdx = t390;

    // 0x180a1d0a6: sete dl
    rdx = t391;

    // 0x180a1d0b3: mov r9, r12
    r9 = v8892;

    // 0x180a1d0b6: xor r9, r8
    r9 = t392;

    // 0x180a1d0b9: imul r9, r8
    r9 = t393;

    // 0x180a1d0bd: mov rcx, r9
    rcx = v9140;

    // 0x180a1d0c0: shr rcx, 0x3c
    rcx = t394;

    // 0x180a1d0c4: mov r10, r9
    r10 = v9140;

    // 0x180a1d0c7: shr r10, 0x20
    r10 = t395;

    // 0x180a1d0cb: shr r10, cl
    r10 = t396;

    // 0x180a1d0d8: mov r11, qword ptr [rbp - 0x50]
    r11 = v7431;

    // 0x180a1d0e0: and dl, r15b
    rdx = t397;

    // 0x180a1d0e3: xor r10, r9
    r10 = t398;

    // 0x180a1d0e6: imul r10, r8
    r10 = t399;

    // 0x180a1d0ea: xor r10, rax
    r10 = t400;

    // 0x180a1d0ff: sete dil
    rdi = t401;

    // 0x180a1d103: movzx ecx, dl
    rcx = t402;

    // 0x180a1d106: and edi, ecx
    rdi = t403;

    // 0x180a1d108: mov r9, rdi
    r9 = v9228;

    // 0x180a1d119: mov rdi, r12
    rdi = v8892;

    // 0x180a1d11c: xor rdi, rdx
    rdi = t404;

    // 0x180a1d11f: imul rdi, rdx
    rdi = t405;

    // 0x180a1d123: mov rcx, rdi
    rcx = v9259;

    // 0x180a1d126: shr rcx, 0x3c
    rcx = t406;

    // 0x180a1d12a: mov r8, rdi
    r8 = v9259;

    // 0x180a1d12d: shr r8, 0x20
    r8 = t407;

    // 0x180a1d131: shr r8, cl
    r8 = t408;

    // 0x180a1d134: xor r8, rdi
    r8 = t409;

    // 0x180a1d137: imul r8, rdx
    r8 = t410;

    // 0x180a1d13b: xor r8, rax
    r8 = t411;

    // 0x180a1d13e: sub r8, r14
    r8 = t412;

    // 0x180a1d141: sub r8, r13
    r8 = t413;

    // 0x180a1d144: mov r11, r13
    r11 = v9118;

    // 0x180a1d151: add r13, r8
    r13 = t414;

    // 0x180a1d154: imul r13, r9
    r13 = t415;

    // 0x180a1d167: seta al
    rax = t416;

    // 0x180a1d174: mov r12, qword ptr [rbp - 0x88]
    r12 = v7225;

    // 0x180a1d17b: mov r8, r12
    r8 = v9359;

    // 0x180a1d17e: xor r8, rdi
    r8 = t417;

    // 0x180a1d181: imul r8, rdi
    r8 = t418;

    // 0x180a1d185: mov rcx, r8
    rcx = v9370;

    // 0x180a1d188: shr rcx, 0x3c
    rcx = t419;

    // 0x180a1d18c: mov rdx, r8
    rdx = v9370;

    // 0x180a1d18f: shr rdx, 0x20
    rdx = t420;

    // 0x180a1d193: shr rdx, cl
    rdx = t421;

    // 0x180a1d1a0: mov r10, qword ptr [rbp - 0x10]
    r10 = v7626;

    // 0x180a1d1a8: xor rdx, r8
    rdx = t422;

    // 0x180a1d1ab: imul rdx, rdi
    rdx = t423;

    // 0x180a1d1b9: mov r8, r12
    r8 = v9359;

    // 0x180a1d1bc: xor r8, rsi
    r8 = t424;

    // 0x180a1d1bf: imul r8, rsi
    r8 = t425;

    // 0x180a1d1c3: mov rcx, r8
    rcx = v9436;

    // 0x180a1d1c6: shr rcx, 0x3c
    rcx = t426;

    // 0x180a1d1ca: mov rdi, r8
    rdi = v9436;

    // 0x180a1d1cd: shr rdi, 0x20
    rdi = t427;

    // 0x180a1d1d1: shr rdi, cl
    rdi = t428;

    // 0x180a1d1d4: xor rdi, r8
    rdi = t429;

    // 0x180a1d1d7: imul rdi, rsi
    rdi = t430;

    // 0x180a1d1db: xor rdx, rdi
    rdx = t431;

    // 0x180a1d1e8: mov r8, r12
    r8 = v9359;

    // 0x180a1d1eb: xor r8, rsi
    r8 = t432;

    // 0x180a1d1ee: imul r8, rsi
    r8 = t433;

    // 0x180a1d1f2: mov rcx, r8
    rcx = v9494;

    // 0x180a1d1f5: shr rcx, 0x3c
    rcx = t434;

    // 0x180a1d1f9: mov r9, r8
    r9 = v9494;

    // 0x180a1d1fc: shr r9, 0x20
    r9 = t435;

    // 0x180a1d200: shr r9, cl
    r9 = t436;

    // 0x180a1d20d: xor rcx, rdx
    rcx = t437;

    // 0x180a1d210: xor r9, r8
    r9 = t438;

    // 0x180a1d213: imul r9, rsi
    r9 = t439;

    // 0x180a1d217: xor r9, rdi
    r9 = t440;

    // 0x180a1d224: xor rdx, r9
    rdx = t441;

    // 0x180a1d227: or rdx, rcx
    rdx = t442;

    // 0x180a1d234: mov r8, r12
    r8 = v9359;

    // 0x180a1d237: xor r8, rsi
    r8 = t443;

    // 0x180a1d23a: imul r8, rsi
    r8 = t444;

    // 0x180a1d23e: mov rcx, r8
    rcx = v9577;

    // 0x180a1d241: shr rcx, 0x3c
    rcx = t445;

    // 0x180a1d245: mov r9, r8
    r9 = v9577;

    // 0x180a1d248: shr r9, 0x20
    r9 = t446;

    // 0x180a1d24c: shr r9, cl
    r9 = t447;

    // 0x180a1d24f: xor r9, r8
    r9 = t448;

    // 0x180a1d252: imul r9, rsi
    r9 = t449;

    // 0x180a1d256: xor r9, rdi
    r9 = t450;

    // 0x180a1d263: xor rcx, r9
    rcx = t451;

    // 0x180a1d266: mov esi, ebx
    rsi = t452;

    // 0x180a1d268: and esi, eax
    rsi = t453;

    // 0x180a1d26a: movzx r15d, sil
    r15 = t454;

    // 0x180a1d26e: lea r8, [r11 + r13]
    r8 = t455;

    // 0x180a1d272: add r8, r14
    r8 = t456;

    // 0x180a1d27f: sub r10, r8
    r10 = t457;

    // 0x180a1d282: imul r10, r15
    r10 = t458;

    // 0x180a1d28a: or rcx, rdx
    rcx = t459;

    // 0x180a1d292: sete cl
    rcx = t460;

    // 0x180a1d295: and ecx, eax
    rcx = t461;

    // 0x180a1d2a5: mov rsi, r12
    rsi = v9359;

    // 0x180a1d2a8: xor rsi, rax
    rsi = t462;

    // 0x180a1d2ab: imul rsi, rax
    rsi = t463;

    // 0x180a1d2af: mov rcx, rsi
    rcx = v9724;

    // 0x180a1d2b2: shr rcx, 0x3c
    rcx = t464;

    // 0x180a1d2b6: mov rdx, rsi
    rdx = v9724;

    // 0x180a1d2b9: shr rdx, 0x20
    rdx = t465;

    // 0x180a1d2bd: shr rdx, cl
    rdx = t466;

    // 0x180a1d2c0: xor rdx, rsi
    rdx = t467;

    // 0x180a1d2c3: imul rdx, rax
    rdx = t468;

    // 0x180a1d2c7: xor rdx, rdi
    rdx = t469;

    // 0x180a1d2ca: mov r9, qword ptr [rbp - 0x30]
    r9 = v7212;

    // 0x180a1d2ce: add r8, r9
    r8 = t470;

    // 0x180a1d2db: xor rax, rbx
    rax = t471;

    // 0x180a1d2e2: add r9, qword ptr [rbp - 0x58]
    r9 = t472;

    // 0x180a1d2f0: add rcx, r9
    rcx = t473;

    // 0x180a1d2f7: sub r9, rax
    r9 = t474;

    // 0x180a1d304: add rdi, r9
    rdi = t475;

    // 0x180a1d307: add r9, rdx
    r9 = t476;

    // 0x180a1d30a: sub rdx, r14
    rdx = t477;

    // 0x180a1d30d: sub rdx, r11
    rdx = t478;

    // 0x180a1d310: sub rdx, r13
    rdx = t479;

    // 0x180a1d313: sub rdx, r10
    rdx = t480;

    // 0x180a1d320: add r14, rdx
    r14 = t481;

    // 0x180a1d323: add r8, r10
    r8 = t482;

    // 0x180a1d330: add r10, r8
    r10 = t483;

    // 0x180a1d333: mov rax, qword ptr [rbp - 0x10]
    rax = v9695;

    // 0x180a1d337: imul r14, rax
    r14 = t484;

    // 0x180a1d33b: add r10, r14
    r10 = t485;

    // 0x180a1d34c: xor r14, rbx
    r14 = t486;

    // 0x180a1d359: xor rsi, rbx
    rsi = t487;

    // 0x180a1d366: xor r11, rbx
    r11 = t488;

    // 0x180a1d369: not bl
    rbx = t489;

    // 0x180a1d36b: or bl, byte ptr [rbp - 1]
    rbx = t490;

    // 0x180a1d36e: movzx ebx, bl
    rbx = t491;

    // 0x180a1d371: and ebx, 1
    rbx = t492;

    // 0x180a1d374: mov r13, rbx
    r13 = v9982;

    // 0x180a1d377: or r13, qword ptr [rbp - 0x38]
    r13 = t493;

    // 0x180a1d37b: or r13, r15
    r13 = t494;

    // 0x180a1d37e: or r13, rax
    r13 = t495;

    // 0x180a1d381: mov r15, qword ptr [rbp - 0x28]
    r15 = v9228;

    // 0x180a1d385: or r13, r15
    r13 = t496;

    // 0x180a1d388: or r13, qword ptr [rbp - 0x40]
    r13 = t497;

    // 0x180a1d38c: mov rax, qword ptr [rbp - 0x20]
    rax = v7405;

    // 0x180a1d390: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7392;

    // 0x180a1d397: sub rax, rcx
    rax = t498;

    // 0x180a1d39a: imul rax, r13
    rax = t499;

    // 0x180a1d39e: add rax, rcx
    rax = t500;

    // 0x180a1d3a5: mov rax, qword ptr [rbp - 0x18]
    rax = v7457;

    // 0x180a1d3a9: sub rax, rcx
    rax = t501;

    // 0x180a1d3ac: imul rax, r13
    rax = t502;

    // 0x180a1d3b0: add rax, rcx
    rax = t503;

    // 0x180a1d3b7: mov rax, r12
    rax = v9359;

    // 0x180a1d3ba: sub rcx, r12
    rcx = t504;

    // 0x180a1d3bd: imul rcx, r13
    rcx = t505;

    // 0x180a1d3c1: add rcx, r12
    rcx = t506;

    // 0x180a1d3c4: mov r12, qword ptr [rbp - 0xb0]
    r12 = v7472;

    // 0x180a1d3cb: sub r12, rax
    r12 = t507;

    // 0x180a1d3ce: imul r12, r13
    r12 = t508;

    // 0x180a1d3d2: add r12, rax
    r12 = t509;

    // 0x180a1d3d5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7562;

    // 0x180a1d3d9: sub rax, rdx
    rax = t510;

    // 0x180a1d3dc: imul rax, r13
    rax = t511;

    // 0x180a1d3e0: add rax, rdx
    rax = t512;

    // 0x180a1d3e3: mov r8, qword ptr [rbp - 0x78]
    r8 = v7107;

    // 0x180a1d3f2: mov rax, qword ptr [rbp - 0x20]
    rax = v10044;

    // 0x180a1d3fd: mov rax, qword ptr [rbp - 0xb8]
    rax = v7418;

    // 0x180a1d404: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7737;

    // 0x180a1d40b: sub rax, rdx
    rax = t513;

    // 0x180a1d40e: imul rax, r13
    rax = t514;

    // 0x180a1d412: add rax, rdx
    rax = t515;

    // 0x180a1d41c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7431;

    // 0x180a1d420: sub rcx, r14
    rcx = t516;

    // 0x180a1d42d: add rax, rcx
    rax = t517;

    // 0x180a1d430: imul rax, r13
    rax = t518;

    // 0x180a1d43e: add rcx, r14
    rcx = t519;

    // 0x180a1d441: add rcx, rax
    rcx = t520;

    // 0x180a1d44b: add rsi, qword ptr [rbp - 0x98]
    rsi = t521;

    // 0x180a1d452: mov r10, r15
    r10 = v10012;

    // 0x180a1d455: or r10, qword ptr [rbp - 0x38]
    r10 = t522;

    // 0x180a1d459: mov r14, qword ptr [rbp - 0xc0]
    r14 = v7444;

    // 0x180a1d460: sub r14, rsi
    r14 = t523;

    // 0x180a1d46d: add r14, rax
    r14 = t524;

    // 0x180a1d470: mov r13, qword ptr [rbp - 0x40]
    r13 = v8816;

    // 0x180a1d474: or rbx, r13
    rbx = t525;

    // 0x180a1d477: imul rbx, r14
    rbx = t526;

    // 0x180a1d47b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7485;

    // 0x180a1d482: sub rcx, rsi
    rcx = t527;

    // 0x180a1d485: sub rcx, rbx
    rcx = t528;

    // 0x180a1d488: add rcx, rax
    rcx = t529;

    // 0x180a1d48b: mov r15, qword ptr [rbp - 0x60]
    r15 = v9646;

    // 0x180a1d48f: imul rdi, r15
    rdi = t530;

    // 0x180a1d493: sub r9, rdi
    r9 = t531;

    // 0x180a1d4a0: add rax, r9
    rax = t532;

    // 0x180a1d4a3: mov r9, qword ptr [rbp - 0x10]
    r9 = v9695;

    // 0x180a1d4a7: imul rax, r9
    rax = t533;

    // 0x180a1d4ab: or r9, r15
    r9 = t534;

    // 0x180a1d4ae: sub r14, rbx
    r14 = t535;

    // 0x180a1d4b1: add rbx, rsi
    rbx = t536;

    // 0x180a1d4b4: imul rcx, r10
    rcx = t537;

    // 0x180a1d4b8: sub r14, rcx
    r14 = t538;

    // 0x180a1d4bb: add rbx, rcx
    rbx = t539;

    // 0x180a1d4c8: add rcx, rbx
    rcx = t540;

    // 0x180a1d4cb: imul r14, r9
    r14 = t541;

    // 0x180a1d4cf: add rcx, r14
    rcx = t542;

    // 0x180a1d4d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10077;

    // 0x180a1d4eb: sub r11, rdx
    r11 = t543;

    // 0x180a1d4f8: add rcx, r11
    rcx = t544;

    // 0x180a1d4fb: imul rcx, r9
    rcx = t545;

    // 0x180a1d4ff: add rcx, rdx
    rcx = t546;

    // 0x180a1d509: add rdi, qword ptr [rbp - 0x70]
    rdi = t547;

    // 0x180a1d517: add rcx, rdi
    rcx = t548;

    // 0x180a1d51a: add rcx, rax
    rcx = t549;

    // 0x180a1d524: mov rax, qword ptr [rbp - 0x30]
    rax = v9811;

    // 0x180a1d528: add rax, qword ptr [rbp - 0x80]
    rax = t550;

    // 0x180a1d533: mov rdx, r13
    rdx = v10335;

    // 0x180a1d536: or rdx, qword ptr [rbp - 0x90]
    rdx = t551;

    // 0x180a1d547: imul rax, rdx
    rax = t552;

    // 0x180a1d555: imul rdx, rcx
    rdx = t553;

    // 0x180a1d563: add rcx, rdx
    rcx = t554;

    // 0x180a1d566: imul rcx, r10
    rcx = t555;

    // 0x180a1d56a: sub rdx, rcx
    rdx = t556;

    // 0x180a1d577: add rsi, rdx
    rsi = t557;

    // 0x180a1d57a: imul rsi, r9
    rsi = t558;

    // 0x180a1d57e: add rax, qword ptr [rbp - 0x58]
    rax = t559;

    // 0x180a1d582: add rax, rcx
    rax = t560;

    // 0x180a1d585: add rax, rsi
    rax = t561;

    // 0x180a1d592: add rcx, rax
    rcx = t562;

    // 0x180a1d595: add rcx, qword ptr [rbp - 0x68]
    rcx = t563;

    // 0x180a1d599: mov r12, r8
    r12 = v10162;

    // 0x180a1d5a3: pop rbp
    rbp = v6284;

    // 0x1803e4a14: mov rsp, r12
    rsp = v10702;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10154;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10110;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10197;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10226;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10279;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10461;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10480;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10132;

    // 0x1803e4a24: ret
    rsp = 0x7fff001ff060;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t564;
    *(uint8_t*)0x7fff001fee4e = t565;
    *(uint8_t*)0x7fff001fee4d = t566;
    *(uint8_t*)0x7fff001fee4c = t567;
    *(uint8_t*)0x7fff001fee4b = t568;
    *(uint8_t*)0x7fff001fee4a = t569;
    *(uint8_t*)0x7fff001fee49 = t570;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t571;
    *(uint8_t*)0x7fff001fee7e = t572;
    *(uint8_t*)0x7fff001fee7d = t573;
    *(uint8_t*)0x7fff001fee7c = t574;
    *(uint8_t*)0x7fff001fee7b = t575;
    *(uint8_t*)0x7fff001fee7a = t576;
    *(uint8_t*)0x7fff001fee79 = t577;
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
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t585;
    *(uint8_t*)0x7fff001feebe = t586;
    *(uint8_t*)0x7fff001feebd = t587;
    *(uint8_t*)0x7fff001feebc = t588;
    *(uint8_t*)0x7fff001feebb = t589;
    *(uint8_t*)0x7fff001feeba = t590;
    *(uint8_t*)0x7fff001feeb9 = t591;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t592;
    *(uint8_t*)0x7fff001feec6 = t593;
    *(uint8_t*)0x7fff001feec5 = t594;
    *(uint8_t*)0x7fff001feec4 = t595;
    *(uint8_t*)0x7fff001feec3 = t596;
    *(uint8_t*)0x7fff001feec2 = t597;
    *(uint8_t*)0x7fff001feec1 = t598;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t599;
    *(uint8_t*)0x7fff001feee6 = t600;
    *(uint8_t*)0x7fff001feee5 = t601;
    *(uint8_t*)0x7fff001feee4 = t602;
    *(uint8_t*)0x7fff001feee3 = t603;
    *(uint8_t*)0x7fff001feee2 = t604;
    *(uint8_t*)0x7fff001feee1 = t605;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t606;
    *(uint8_t*)0x7fff001feefe = t607;
    *(uint8_t*)0x7fff001feefd = t608;
    *(uint8_t*)0x7fff001feefc = t609;
    *(uint8_t*)0x7fff001feefb = t610;
    *(uint8_t*)0x7fff001feefa = t611;
    *(uint8_t*)0x7fff001feef9 = t612;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t613;
    *(uint8_t*)0x7fff001fef0e = t614;
    *(uint8_t*)0x7fff001fef0d = t615;
    *(uint8_t*)0x7fff001fef0c = t616;
    *(uint8_t*)0x7fff001fef0b = t617;
    *(uint8_t*)0x7fff001fef0a = t618;
    *(uint8_t*)0x7fff001fef09 = t619;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t620;
    *(uint8_t*)0x7fff001fef36 = t621;
    *(uint8_t*)0x7fff001fef35 = t622;
    *(uint8_t*)0x7fff001fef34 = t623;
    *(uint8_t*)0x7fff001fef33 = t624;
    *(uint8_t*)0x7fff001fef32 = t625;
    *(uint8_t*)0x7fff001fef31 = t626;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t627;
    *(uint8_t*)0x7fff001fef66 = t628;
    *(uint8_t*)0x7fff001fef65 = t629;
    *(uint8_t*)0x7fff001fef64 = t630;
    *(uint8_t*)0x7fff001fef63 = t631;
    *(uint8_t*)0x7fff001fef62 = t632;
    *(uint8_t*)0x7fff001fef61 = t633;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t634;
    *(uint8_t*)0x7fff001fef7e = t635;
    *(uint8_t*)0x7fff001fef7d = t636;
    *(uint8_t*)0x7fff001fef7c = t637;
    *(uint8_t*)0x7fff001fef7b = t638;
    *(uint8_t*)0x7fff001fef7a = t639;
    *(uint8_t*)0x7fff001fef79 = t640;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t641;
    *(uint8_t*)0x7fff001fefbe = t642;
    *(uint8_t*)0x7fff001fefbd = t643;
    *(uint8_t*)0x7fff001fefbc = t644;
    *(uint8_t*)0x7fff001fefbb = t645;
    *(uint8_t*)0x7fff001fefba = t646;
    *(uint8_t*)0x7fff001fefb9 = t647;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fbd0e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18125dbc4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18125dbd2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18125dbe7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180a1c9ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t641;
    *(uint8_t*)0x7fff001fee36 = t642;
    *(uint8_t*)0x7fff001fee35 = t643;
    *(uint8_t*)0x7fff001fee34 = t644;
    *(uint8_t*)0x7fff001fee33 = t645;
    *(uint8_t*)0x7fff001fee32 = t646;
    *(uint8_t*)0x7fff001fee31 = t647;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a1c9fb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x180a1ca04: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t648;
    *(uint8_t*)0x7fff001fedae = t649;
    *(uint8_t*)0x7fff001fedad = t650;
    *(uint8_t*)0x7fff001fedac = t651;
    *(uint8_t*)0x7fff001fedab = t652;
    *(uint8_t*)0x7fff001fedaa = t653;
    *(uint8_t*)0x7fff001feda9 = t654;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x180a1ca10: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x180a1ca5a: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xc4bb740c4419efe6;

    // 0x180a1ca6e: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xfc49000f64514534;

    // 0x180a1ca7f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xfc49000f64514533;

    // 0x180a1ca8e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x180a1caa5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t655;
    *(uint8_t*)0x7fff001fed8e = t656;
    *(uint8_t*)0x7fff001fed8d = t657;
    *(uint8_t*)0x7fff001fed8c = t658;
    *(uint8_t*)0x7fff001fed8b = t659;
    *(uint8_t*)0x7fff001fed8a = t660;
    *(uint8_t*)0x7fff001fed89 = t661;
    *(uint64_t*)0x7fff001fed88 = v2983;

    // 0x180a1cab4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t662;
    *(uint8_t*)0x7fff001fee16 = t663;
    *(uint8_t*)0x7fff001fee15 = t664;
    *(uint8_t*)0x7fff001fee14 = t665;
    *(uint8_t*)0x7fff001fee13 = t666;
    *(uint8_t*)0x7fff001fee12 = t667;
    *(uint8_t*)0x7fff001fee11 = t668;
    *(uint64_t*)0x7fff001fee10 = v2996;

    // 0x180a1cac0: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3009;

    // 0x180a1cacf: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t669;
    *(uint8_t*)0x7fff001fede6 = t670;
    *(uint8_t*)0x7fff001fede5 = t671;
    *(uint8_t*)0x7fff001fede4 = t672;
    *(uint8_t*)0x7fff001fede3 = t673;
    *(uint8_t*)0x7fff001fede2 = t674;
    *(uint8_t*)0x7fff001fede1 = t675;
    *(uint64_t*)0x7fff001fede0 = v3022;

    // 0x180a1cadb: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t676;
    *(uint8_t*)0x7fff001fed76 = t677;
    *(uint8_t*)0x7fff001fed75 = t678;
    *(uint8_t*)0x7fff001fed74 = t679;
    *(uint8_t*)0x7fff001fed73 = t680;
    *(uint8_t*)0x7fff001fed72 = t681;
    *(uint8_t*)0x7fff001fed71 = t682;
    *(uint64_t*)0x7fff001fed70 = v3035;

    // 0x180a1caea: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3048;

    // 0x180a1cafe: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3063;

    // 0x180a1cb0d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xfe;
    *(uint8_t*)0x7fff001fed6e = 0xb5;
    *(uint8_t*)0x7fff001fed6d = 0xd0;
    *(uint8_t*)0x7fff001fed6c = 0xe0;
    *(uint8_t*)0x7fff001fed6b = 0x2;
    *(uint8_t*)0x7fff001fed6a = 0xe1;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint64_t*)0x7fff001fed68 = v3076;

    // 0x180a1cb1e: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed67 = t676;
    *(uint8_t*)0x7fff001fed66 = t677;
    *(uint8_t*)0x7fff001fed65 = t678;
    *(uint8_t*)0x7fff001fed64 = t679;
    *(uint8_t*)0x7fff001fed63 = t680;
    *(uint8_t*)0x7fff001fed62 = t681;
    *(uint8_t*)0x7fff001fed61 = t682;
    *(uint64_t*)0x7fff001fed60 = v3035;

    // 0x180a1cb5a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t683;
    *(uint8_t*)0x7fff001fedee = t684;
    *(uint8_t*)0x7fff001feded = t685;
    *(uint8_t*)0x7fff001fedec = t686;
    *(uint8_t*)0x7fff001fedeb = t687;
    *(uint8_t*)0x7fff001fedea = t688;
    *(uint8_t*)0x7fff001fede9 = t689;
    *(uint64_t*)0x7fff001fede8 = v3153;

    // 0x180a1cb96: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t690;
    *(uint8_t*)0x7fff001fee26 = t691;
    *(uint8_t*)0x7fff001fee25 = t692;
    *(uint8_t*)0x7fff001fee24 = t693;
    *(uint8_t*)0x7fff001fee23 = t694;
    *(uint8_t*)0x7fff001fee22 = t695;
    *(uint8_t*)0x7fff001fee21 = t696;
    *(uint64_t*)0x7fff001fee20 = v3217;

    // 0x180a1cbf9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3328;

    // 0x180a1cc4e: mov qword ptr [rsi + rax], rdi
    *(uint64_t*)0x7fff001fed60 = v3401;

    // 0x180a1cc86: mov qword ptr [rsi + rax], rdx
    *(uint64_t*)0x7fff001fed60 = v3328;

    // 0x180a1ccdb: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x180a1ce29: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001fed67 = t697;
    *(uint8_t*)0x7fff001fed66 = t698;
    *(uint8_t*)0x7fff001fed65 = t699;
    *(uint8_t*)0x7fff001fed64 = t700;
    *(uint8_t*)0x7fff001fed63 = t701;
    *(uint8_t*)0x7fff001fed62 = t702;
    *(uint8_t*)0x7fff001fed61 = t703;
    *(uint64_t*)0x7fff001fed60 = v3951;

    // 0x180a1ce41: cmp r15, rax
    *(bytes<0>*)<sym> = t704;

    // 0x180a1ce4c: and eax, r11d
    *(bytes<0>*)<sym> = t705;

    // 0x180a1cf07: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4201;

    // 0x180a1cf1b: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t706;
    *(uint8_t*)0x7fff001fedb6 = t707;
    *(uint8_t*)0x7fff001fedb5 = t708;
    *(uint8_t*)0x7fff001fedb4 = t709;
    *(uint8_t*)0x7fff001fedb3 = t710;
    *(uint8_t*)0x7fff001fedb2 = t711;
    *(uint8_t*)0x7fff001fedb1 = t712;
    *(uint64_t*)0x7fff001fedb0 = v4008;

    // 0x180a1cf70: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180a1cf77: cmp r15, rcx
    *(bytes<0>*)<sym> = t713;

    // 0x180a1cfad: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4402;

    // 0x180a1d098: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4684;

    // 0x180a1d0dc: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001fed67 = t714;
    *(uint8_t*)0x7fff001fed66 = t715;
    *(uint8_t*)0x7fff001fed65 = t716;
    *(uint8_t*)0x7fff001fed64 = t717;
    *(uint8_t*)0x7fff001fed63 = t718;
    *(uint8_t*)0x7fff001fed62 = t719;
    *(uint8_t*)0x7fff001fed61 = t720;
    *(uint64_t*)0x7fff001fed60 = v4754;

    // 0x180a1d0f7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8fbd284066eefb35;

    // 0x180a1d10b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4808;

    // 0x180a1d164: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb5254f7ea653e9e4;

    // 0x180a1d1a4: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001fed67 = t721;
    *(uint8_t*)0x7fff001fed66 = t722;
    *(uint8_t*)0x7fff001fed65 = t723;
    *(uint8_t*)0x7fff001fed64 = t724;
    *(uint8_t*)0x7fff001fed63 = t725;
    *(uint8_t*)0x7fff001fed62 = t726;
    *(uint8_t*)0x7fff001fed61 = t727;
    *(uint64_t*)0x7fff001fed60 = v4981;

    // 0x180a1d286: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5222;

    // 0x180a1d297: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5270;

    // 0x180a1d2de: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5358;

    // 0x180a1d2f3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5386;

    // 0x180a1d33e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t728;
    *(uint8_t*)0x7fff001fedce = t729;
    *(uint8_t*)0x7fff001fedcd = t730;
    *(uint8_t*)0x7fff001fedcc = t731;
    *(uint8_t*)0x7fff001fedcb = t732;
    *(uint8_t*)0x7fff001fedca = t733;
    *(uint8_t*)0x7fff001fedc9 = t734;
    *(uint64_t*)0x7fff001fedc8 = v5497;

    // 0x180a1d3a1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t735;
    *(uint8_t*)0x7fff001fee16 = t736;
    *(uint8_t*)0x7fff001fee15 = t737;
    *(uint8_t*)0x7fff001fee14 = t738;
    *(uint8_t*)0x7fff001fee13 = t739;
    *(uint8_t*)0x7fff001fee12 = t740;
    *(uint8_t*)0x7fff001fee11 = t741;
    *(uint64_t*)0x7fff001fee10 = v5616;

    // 0x180a1d3b3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t742;
    *(uint8_t*)0x7fff001fee1e = t743;
    *(uint8_t*)0x7fff001fee1d = t744;
    *(uint8_t*)0x7fff001fee1c = t745;
    *(uint8_t*)0x7fff001fee1b = t746;
    *(uint8_t*)0x7fff001fee1a = t747;
    *(uint8_t*)0x7fff001fee19 = t748;
    *(uint64_t*)0x7fff001fee18 = v5649;

    // 0x180a1d3e7: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t728;
    *(uint8_t*)0x7fff001fee46 = t729;
    *(uint8_t*)0x7fff001fee45 = t730;
    *(uint8_t*)0x7fff001fee44 = t731;
    *(uint8_t*)0x7fff001fee43 = t732;
    *(uint8_t*)0x7fff001fee42 = t733;
    *(uint8_t*)0x7fff001fee41 = t734;
    *(uint64_t*)0x7fff001fee40 = v5497;

    // 0x180a1d3ea: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t749;
    *(uint8_t*)0x7fff001fee7e = t750;
    *(uint8_t*)0x7fff001fee7d = t751;
    *(uint8_t*)0x7fff001fee7c = t752;
    *(uint8_t*)0x7fff001fee7b = t753;
    *(uint8_t*)0x7fff001fee7a = t754;
    *(uint8_t*)0x7fff001fee79 = t755;
    *(uint64_t*)0x7fff001fee78 = v5726;

    // 0x180a1d3ee: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t756;
    *(uint8_t*)0x7fff001feebe = t757;
    *(uint8_t*)0x7fff001feebd = t758;
    *(uint8_t*)0x7fff001feebc = t759;
    *(uint8_t*)0x7fff001feebb = t760;
    *(uint8_t*)0x7fff001feeba = t761;
    *(uint8_t*)0x7fff001feeb9 = t762;
    *(uint64_t*)0x7fff001feeb8 = v5682;

    // 0x180a1d3f6: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t763;
    *(uint8_t*)0x7fff001feec6 = t764;
    *(uint8_t*)0x7fff001feec5 = t765;
    *(uint8_t*)0x7fff001feec4 = t766;
    *(uint8_t*)0x7fff001feec3 = t767;
    *(uint8_t*)0x7fff001feec2 = t768;
    *(uint8_t*)0x7fff001feec1 = t769;
    *(uint64_t*)0x7fff001feec0 = v5769;

    // 0x180a1d415: mov qword ptr [r8 + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v5798;

    // 0x180a1d444: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t770;
    *(uint8_t*)0x7fff001fef0e = t771;
    *(uint8_t*)0x7fff001fef0d = t772;
    *(uint8_t*)0x7fff001fef0c = t773;
    *(uint8_t*)0x7fff001fef0b = t774;
    *(uint8_t*)0x7fff001fef0a = t775;
    *(uint8_t*)0x7fff001fef09 = t776;
    *(uint64_t*)0x7fff001fef08 = v5851;

    // 0x180a1d4d2: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t777;
    *(uint8_t*)0x7fff001fef66 = t778;
    *(uint8_t*)0x7fff001fef65 = t779;
    *(uint8_t*)0x7fff001fef64 = t780;
    *(uint8_t*)0x7fff001fef63 = t781;
    *(uint8_t*)0x7fff001fef62 = t782;
    *(uint8_t*)0x7fff001fef61 = t783;
    *(uint64_t*)0x7fff001fef60 = v6033;

    // 0x180a1d4dd: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t784;
    *(uint8_t*)0x7fff001fefb6 = t785;
    *(uint8_t*)0x7fff001fefb5 = t786;
    *(uint8_t*)0x7fff001fefb4 = t787;
    *(uint8_t*)0x7fff001fefb3 = t788;
    *(uint8_t*)0x7fff001fefb2 = t789;
    *(uint8_t*)0x7fff001fefb1 = t790;
    *(uint64_t*)0x7fff001fefb0 = v6052;

    // 0x180a1d4e4: mov qword ptr [r8 + 0x190], r12
    *(uint8_t*)0x7fff001fefd7 = t791;
    *(uint8_t*)0x7fff001fefd6 = t792;
    *(uint8_t*)0x7fff001fefd5 = t793;
    *(uint8_t*)0x7fff001fefd4 = t794;
    *(uint8_t*)0x7fff001fefd3 = t795;
    *(uint8_t*)0x7fff001fefd2 = t796;
    *(uint8_t*)0x7fff001fefd1 = t797;
    *(uint64_t*)0x7fff001fefd0 = v5704;

    // 0x180a1d502: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6098;

    // 0x180a1d51d: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6135;

    // 0x180a1d52c: mov qword ptr [r8 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t798;
    *(uint8_t*)0x7fff001fefee = t799;
    *(uint8_t*)0x7fff001fefed = t800;
    *(uint8_t*)0x7fff001fefec = t801;
    *(uint8_t*)0x7fff001fefeb = t802;
    *(uint8_t*)0x7fff001fefea = t803;
    *(uint8_t*)0x7fff001fefe9 = t804;
    *(uint64_t*)0x7fff001fefe8 = v6156;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v6288;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t805;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v6107;
    *(uint8_t*)0x7fff001ff036 = v6108;
    *(uint8_t*)0x7fff001ff035 = v6109;
    *(uint8_t*)0x7fff001ff034 = v6110;
    *(uint8_t*)0x7fff001ff033 = v6111;
    *(uint8_t*)0x7fff001ff032 = v6112;
    *(uint8_t*)0x7fff001ff031 = v6113;
    *(uint8_t*)0x7fff001ff02f = v6066;
    *(uint8_t*)0x7fff001ff02e = v6067;
    *(uint8_t*)0x7fff001ff02d = v6068;
    *(uint8_t*)0x7fff001ff02c = v6069;
    *(uint8_t*)0x7fff001ff02b = v6070;
    *(uint8_t*)0x7fff001ff02a = v6071;
    *(uint8_t*)0x7fff001ff029 = v6072;
    *(uint128_t*)0x7fff001ff028 = v6314;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t806;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2633;
    *(uint8_t*)0x7fff001ff016 = v2634;
    *(uint8_t*)0x7fff001ff015 = v2635;
    *(uint8_t*)0x7fff001ff014 = v2636;
    *(uint8_t*)0x7fff001ff013 = v2637;
    *(uint8_t*)0x7fff001ff012 = v2638;
    *(uint8_t*)0x7fff001ff011 = v2639;
    *(uint8_t*)0x7fff001ff010 = v2640;
    *(uint8_t*)0x7fff001ff00f = v6055;
    *(uint8_t*)0x7fff001ff00e = v6056;
    *(uint8_t*)0x7fff001ff00d = v6057;
    *(uint8_t*)0x7fff001ff00c = v6058;
    *(uint8_t*)0x7fff001ff00b = v6059;
    *(uint8_t*)0x7fff001ff00a = v6060;
    *(uint8_t*)0x7fff001ff009 = v6061;
    *(uint128_t*)0x7fff001ff008 = v6375;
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
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t807;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2554;
    *(uint8_t*)0x7fff001fefd6 = v2555;
    *(uint8_t*)0x7fff001fefd5 = v2556;
    *(uint8_t*)0x7fff001fefd4 = v2557;
    *(uint8_t*)0x7fff001fefd3 = v2558;
    *(uint8_t*)0x7fff001fefd2 = v2559;
    *(uint8_t*)0x7fff001fefd1 = v2560;
    *(uint8_t*)0x7fff001fefcf = v2535;
    *(uint8_t*)0x7fff001fefce = v2536;
    *(uint8_t*)0x7fff001fefcd = v2537;
    *(uint8_t*)0x7fff001fefcc = v2538;
    *(uint8_t*)0x7fff001fefcb = v2539;
    *(uint8_t*)0x7fff001fefca = v2540;
    *(uint8_t*)0x7fff001fefc9 = v2541;
    *(uint128_t*)0x7fff001fefc8 = v6496;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t808;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2543;
    *(uint8_t*)0x7fff001fefc6 = v2544;
    *(uint8_t*)0x7fff001fefc5 = v2545;
    *(uint8_t*)0x7fff001fefc4 = v2546;
    *(uint8_t*)0x7fff001fefc3 = v2547;
    *(uint8_t*)0x7fff001fefc2 = v2548;
    *(uint8_t*)0x7fff001fefc1 = v2549;
    *(uint8_t*)0x7fff001fefbf = v6042;
    *(uint8_t*)0x7fff001fefbe = v6043;
    *(uint8_t*)0x7fff001fefbd = v6044;
    *(uint8_t*)0x7fff001fefbc = v6045;
    *(uint8_t*)0x7fff001fefbb = v6046;
    *(uint8_t*)0x7fff001fefba = v6047;
    *(uint8_t*)0x7fff001fefb9 = v6048;
    *(uint128_t*)0x7fff001fefb8 = v6527;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t809;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2475;
    *(uint8_t*)0x7fff001fef96 = v2476;
    *(uint8_t*)0x7fff001fef95 = v2477;
    *(uint8_t*)0x7fff001fef94 = v2478;
    *(uint8_t*)0x7fff001fef93 = v2479;
    *(uint8_t*)0x7fff001fef92 = v2480;
    *(uint8_t*)0x7fff001fef91 = v2481;
    *(uint8_t*)0x7fff001fef8f = v2464;
    *(uint8_t*)0x7fff001fef8e = v2465;
    *(uint8_t*)0x7fff001fef8d = v2466;
    *(uint8_t*)0x7fff001fef8c = v2467;
    *(uint8_t*)0x7fff001fef8b = v2468;
    *(uint8_t*)0x7fff001fef8a = v2469;
    *(uint8_t*)0x7fff001fef89 = v2470;
    *(uint128_t*)0x7fff001fef88 = v6618;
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
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t810;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5860;
    *(uint8_t*)0x7fff001fef66 = v5861;
    *(uint8_t*)0x7fff001fef65 = v5862;
    *(uint8_t*)0x7fff001fef64 = v5863;
    *(uint8_t*)0x7fff001fef63 = v5864;
    *(uint8_t*)0x7fff001fef62 = v5865;
    *(uint8_t*)0x7fff001fef61 = v5866;
    *(uint8_t*)0x7fff001fef5f = v2401;
    *(uint8_t*)0x7fff001fef5e = v2402;
    *(uint8_t*)0x7fff001fef5d = v2403;
    *(uint8_t*)0x7fff001fef5c = v2404;
    *(uint8_t*)0x7fff001fef5b = v2405;
    *(uint8_t*)0x7fff001fef5a = v2406;
    *(uint8_t*)0x7fff001fef59 = v2407;
    *(uint128_t*)0x7fff001fef58 = v6709;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t811;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2376;
    *(uint8_t*)0x7fff001fef56 = v2377;
    *(uint8_t*)0x7fff001fef55 = v2378;
    *(uint8_t*)0x7fff001fef54 = v2379;
    *(uint8_t*)0x7fff001fef53 = v2380;
    *(uint8_t*)0x7fff001fef52 = v2381;
    *(uint8_t*)0x7fff001fef51 = v2382;
    *(uint8_t*)0x7fff001fef4f = v2357;
    *(uint8_t*)0x7fff001fef4e = v2358;
    *(uint8_t*)0x7fff001fef4d = v2359;
    *(uint8_t*)0x7fff001fef4c = v2360;
    *(uint8_t*)0x7fff001fef4b = v2361;
    *(uint8_t*)0x7fff001fef4a = v2362;
    *(uint8_t*)0x7fff001fef49 = v2363;
    *(uint128_t*)0x7fff001fef48 = v6740;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t812;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2365;
    *(uint8_t*)0x7fff001fef46 = v2366;
    *(uint8_t*)0x7fff001fef45 = v2367;
    *(uint8_t*)0x7fff001fef44 = v2368;
    *(uint8_t*)0x7fff001fef43 = v2369;
    *(uint8_t*)0x7fff001fef42 = v2370;
    *(uint8_t*)0x7fff001fef41 = v2371;
    *(uint8_t*)0x7fff001fef3f = v2346;
    *(uint8_t*)0x7fff001fef3e = v2347;
    *(uint8_t*)0x7fff001fef3d = v2348;
    *(uint8_t*)0x7fff001fef3c = v2349;
    *(uint8_t*)0x7fff001fef3b = v2350;
    *(uint8_t*)0x7fff001fef3a = v2351;
    *(uint8_t*)0x7fff001fef39 = v2352;
    *(uint128_t*)0x7fff001fef38 = v6771;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t813;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5807;
    *(uint8_t*)0x7fff001fef26 = v5808;
    *(uint8_t*)0x7fff001fef25 = v5809;
    *(uint8_t*)0x7fff001fef24 = v5810;
    *(uint8_t*)0x7fff001fef23 = v5811;
    *(uint8_t*)0x7fff001fef22 = v5812;
    *(uint8_t*)0x7fff001fef21 = v5813;
    *(uint8_t*)0x7fff001fef1f = v5772;
    *(uint8_t*)0x7fff001fef1e = v5773;
    *(uint8_t*)0x7fff001fef1d = v5774;
    *(uint8_t*)0x7fff001fef1c = v5775;
    *(uint8_t*)0x7fff001fef1b = v5776;
    *(uint8_t*)0x7fff001fef1a = v5777;
    *(uint8_t*)0x7fff001fef19 = v5778;
    *(uint128_t*)0x7fff001fef18 = v6832;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t814;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v5759;
    *(uint8_t*)0x7fff001fef16 = v5760;
    *(uint8_t*)0x7fff001fef15 = v5761;
    *(uint8_t*)0x7fff001fef14 = v5762;
    *(uint8_t*)0x7fff001fef13 = v5763;
    *(uint8_t*)0x7fff001fef12 = v5764;
    *(uint8_t*)0x7fff001fef11 = v5765;
    *(uint8_t*)0x7fff001fef0f = v2275;
    *(uint8_t*)0x7fff001fef0e = v2276;
    *(uint8_t*)0x7fff001fef0d = v2277;
    *(uint8_t*)0x7fff001fef0c = v2278;
    *(uint8_t*)0x7fff001fef0b = v2279;
    *(uint8_t*)0x7fff001fef0a = v2280;
    *(uint8_t*)0x7fff001fef09 = v2281;
    *(uint128_t*)0x7fff001fef08 = v6863;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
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
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x7f;
    *(uint8_t*)0x7fff001feeea = 0xff;
    *(uint8_t*)0x7fff001feee9 = 0xb6;
    *(uint128_t*)0x7fff001feee8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t815;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v5748;
    *(uint8_t*)0x7fff001feed6 = v5749;
    *(uint8_t*)0x7fff001feed5 = v5750;
    *(uint8_t*)0x7fff001feed4 = v5751;
    *(uint8_t*)0x7fff001feed3 = v5752;
    *(uint8_t*)0x7fff001feed2 = v5753;
    *(uint8_t*)0x7fff001feed1 = v5754;
    *(uint8_t*)0x7fff001feecf = v2146;
    *(uint8_t*)0x7fff001feece = v2147;
    *(uint8_t*)0x7fff001feecd = v2148;
    *(uint8_t*)0x7fff001feecc = v2149;
    *(uint8_t*)0x7fff001feecb = v2150;
    *(uint8_t*)0x7fff001feeca = v2151;
    *(uint8_t*)0x7fff001feec9 = v2152;
    *(uint128_t*)0x7fff001feec8 = v6984;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;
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
    *(uint128_t*)0x7fff001feea8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t816;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2075;
    *(uint8_t*)0x7fff001feea6 = v2076;
    *(uint8_t*)0x7fff001feea5 = v2077;
    *(uint8_t*)0x7fff001feea4 = v2078;
    *(uint8_t*)0x7fff001feea3 = v2079;
    *(uint8_t*)0x7fff001feea2 = v2080;
    *(uint8_t*)0x7fff001feea1 = v2081;
    *(uint8_t*)0x7fff001feea0 = v2082;
    *(uint8_t*)0x7fff001fee9f = v5737;
    *(uint8_t*)0x7fff001fee9e = v5738;
    *(uint8_t*)0x7fff001fee9d = v5739;
    *(uint8_t*)0x7fff001fee9c = v5740;
    *(uint8_t*)0x7fff001fee9b = v5741;
    *(uint8_t*)0x7fff001fee9a = v5742;
    *(uint8_t*)0x7fff001fee99 = v5743;
    *(uint128_t*)0x7fff001fee98 = v7075;

    // 0x1810789c5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t817;
    *(uint8_t*)0x7fff001fee9e = t818;
    *(uint8_t*)0x7fff001fee9d = t819;
    *(uint8_t*)0x7fff001fee9c = t820;
    *(uint8_t*)0x7fff001fee9b = t821;
    *(uint8_t*)0x7fff001fee9a = t822;
    *(uint8_t*)0x7fff001fee99 = t823;
    *(uint64_t*)0x7fff001fee98 = v7130;

    // 0x1810789d6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t824;
    *(uint8_t*)0x7fff001ff03e = t825;
    *(uint8_t*)0x7fff001ff03d = t826;
    *(uint8_t*)0x7fff001ff03c = t827;
    *(uint8_t*)0x7fff001ff03b = t828;
    *(uint8_t*)0x7fff001ff03a = t829;
    *(uint8_t*)0x7fff001ff039 = t830;
    *(uint64_t*)0x7fff001ff038 = v7151;

    // 0x180a1c9ec: push rbp
    *(uint8_t*)0x7fff001fee87 = t831;
    *(uint8_t*)0x7fff001fee86 = t832;
    *(uint8_t*)0x7fff001fee85 = t833;
    *(uint8_t*)0x7fff001fee84 = t834;
    *(uint8_t*)0x7fff001fee83 = t835;
    *(uint8_t*)0x7fff001fee82 = t836;
    *(uint8_t*)0x7fff001fee81 = t837;
    *(uint64_t*)0x7fff001fee80 = v6284;

    // 0x180a1c9fb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee57 = t838;
    *(uint8_t*)0x7fff001fee56 = t839;
    *(uint8_t*)0x7fff001fee55 = t840;
    *(uint8_t*)0x7fff001fee54 = t841;
    *(uint8_t*)0x7fff001fee53 = t842;
    *(uint8_t*)0x7fff001fee52 = t843;
    *(uint8_t*)0x7fff001fee51 = t844;
    *(uint64_t*)0x7fff001fee50 = v7212;

    // 0x180a1ca04: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedff = t845;
    *(uint8_t*)0x7fff001fedfe = t846;
    *(uint8_t*)0x7fff001fedfd = t847;
    *(uint8_t*)0x7fff001fedfc = t848;
    *(uint8_t*)0x7fff001fedfb = t849;
    *(uint8_t*)0x7fff001fedfa = t850;
    *(uint8_t*)0x7fff001fedf9 = t851;
    *(uint64_t*)0x7fff001fedf8 = v7225;

    // 0x180a1ca10: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x7f;
    *(uint8_t*)0x7fff001fee2a = 0xff;
    *(uint8_t*)0x7fff001fee29 = 0xb6;
    *(uint64_t*)0x7fff001fee28 = v7238;

    // 0x180a1ca5a: cmp rbx, rdx
    *(bytes<0>*)<sym> = t852;

    // 0x180a1ca6e: cmp rbx, rdx
    *(bytes<0>*)<sym> = t853;

    // 0x180a1ca7f: cmp rbx, rdx
    *(bytes<0>*)<sym> = t854;

    // 0x180a1ca85: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee7f = t855;
    *(uint8_t*)0x7fff001fee7f = t855;

    // 0x180a1ca8e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee58 = v7311;

    // 0x180a1ca92: movzx r8d, dl
    *(bytes<0>*)<sym> = t856;
    *(bytes<0>*)<sym> = t857;

    // 0x180a1caa5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001feddf = t858;
    *(uint8_t*)0x7fff001fedde = t859;
    *(uint8_t*)0x7fff001feddd = t860;
    *(uint8_t*)0x7fff001feddc = t861;
    *(uint8_t*)0x7fff001feddb = t862;
    *(uint8_t*)0x7fff001fedda = t863;
    *(uint8_t*)0x7fff001fedd9 = t864;
    *(uint64_t*)0x7fff001fedd8 = v7392;

    // 0x180a1cab4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = t865;
    *(uint8_t*)0x7fff001fee66 = t866;
    *(uint8_t*)0x7fff001fee65 = t867;
    *(uint8_t*)0x7fff001fee64 = t868;
    *(uint8_t*)0x7fff001fee63 = t869;
    *(uint8_t*)0x7fff001fee62 = t870;
    *(uint8_t*)0x7fff001fee61 = t871;
    *(uint64_t*)0x7fff001fee60 = v7405;

    // 0x180a1cac0: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7418;

    // 0x180a1cacf: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee37 = t872;
    *(uint8_t*)0x7fff001fee36 = t873;
    *(uint8_t*)0x7fff001fee35 = t874;
    *(uint8_t*)0x7fff001fee34 = t875;
    *(uint8_t*)0x7fff001fee33 = t876;
    *(uint8_t*)0x7fff001fee32 = t877;
    *(uint8_t*)0x7fff001fee31 = t878;
    *(uint64_t*)0x7fff001fee30 = v7431;

    // 0x180a1cadb: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fedc7 = t879;
    *(uint8_t*)0x7fff001fedc6 = t880;
    *(uint8_t*)0x7fff001fedc5 = t881;
    *(uint8_t*)0x7fff001fedc4 = t882;
    *(uint8_t*)0x7fff001fedc3 = t883;
    *(uint8_t*)0x7fff001fedc2 = t884;
    *(uint8_t*)0x7fff001fedc1 = t885;
    *(uint64_t*)0x7fff001fedc0 = v7444;

    // 0x180a1caea: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee6f = t886;
    *(uint8_t*)0x7fff001fee6e = t887;
    *(uint8_t*)0x7fff001fee6d = t888;
    *(uint8_t*)0x7fff001fee6c = t889;
    *(uint8_t*)0x7fff001fee6b = t890;
    *(uint8_t*)0x7fff001fee6a = t891;
    *(uint8_t*)0x7fff001fee69 = t892;
    *(uint64_t*)0x7fff001fee68 = v7457;

    // 0x180a1cafe: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fedd7 = t893;
    *(uint8_t*)0x7fff001fedd6 = t894;
    *(uint8_t*)0x7fff001fedd5 = t895;
    *(uint8_t*)0x7fff001fedd4 = t896;
    *(uint8_t*)0x7fff001fedd3 = t897;
    *(uint8_t*)0x7fff001fedd2 = t898;
    *(uint8_t*)0x7fff001fedd1 = t899;
    *(uint64_t*)0x7fff001fedd0 = v7472;

    // 0x180a1cb0d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7485;

    // 0x180a1cb1e: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fedb7 = t879;
    *(uint8_t*)0x7fff001fedb6 = t880;
    *(uint8_t*)0x7fff001fedb5 = t881;
    *(uint8_t*)0x7fff001fedb4 = t882;
    *(uint8_t*)0x7fff001fedb3 = t883;
    *(uint8_t*)0x7fff001fedb2 = t884;
    *(uint8_t*)0x7fff001fedb1 = t885;
    *(uint64_t*)0x7fff001fedb0 = v7444;

    // 0x180a1cb5a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = t900;
    *(uint8_t*)0x7fff001fee3e = t901;
    *(uint8_t*)0x7fff001fee3d = t902;
    *(uint8_t*)0x7fff001fee3c = t903;
    *(uint8_t*)0x7fff001fee3b = t904;
    *(uint8_t*)0x7fff001fee3a = t905;
    *(uint8_t*)0x7fff001fee39 = t906;
    *(uint64_t*)0x7fff001fee38 = v7562;

    // 0x180a1cb96: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = t907;
    *(uint8_t*)0x7fff001fee76 = t908;
    *(uint8_t*)0x7fff001fee75 = t909;
    *(uint8_t*)0x7fff001fee74 = t910;
    *(uint8_t*)0x7fff001fee73 = t911;
    *(uint8_t*)0x7fff001fee72 = t912;
    *(uint8_t*)0x7fff001fee71 = t913;
    *(uint64_t*)0x7fff001fee70 = v7626;

    // 0x180a1cbf9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fede7 = t914;
    *(uint8_t*)0x7fff001fede6 = t915;
    *(uint8_t*)0x7fff001fede5 = t916;
    *(uint8_t*)0x7fff001fede4 = t917;
    *(uint8_t*)0x7fff001fede3 = t918;
    *(uint8_t*)0x7fff001fede2 = t919;
    *(uint8_t*)0x7fff001fede1 = t920;
    *(uint64_t*)0x7fff001fede0 = v7737;

    // 0x180a1cc4e: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fedb7 = t921;
    *(uint8_t*)0x7fff001fedb6 = t922;
    *(uint8_t*)0x7fff001fedb5 = t923;
    *(uint8_t*)0x7fff001fedb4 = t924;
    *(uint8_t*)0x7fff001fedb3 = t925;
    *(uint8_t*)0x7fff001fedb2 = t926;
    *(uint8_t*)0x7fff001fedb1 = t927;
    *(uint64_t*)0x7fff001fedb0 = v7810;

    // 0x180a1cc86: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fedb7 = t914;
    *(uint8_t*)0x7fff001fedb6 = t915;
    *(uint8_t*)0x7fff001fedb5 = t916;
    *(uint8_t*)0x7fff001fedb4 = t917;
    *(uint8_t*)0x7fff001fedb3 = t918;
    *(uint8_t*)0x7fff001fedb2 = t919;
    *(uint8_t*)0x7fff001fedb1 = t920;
    *(uint64_t*)0x7fff001fedb0 = v7737;

    // 0x180a1ccdb: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v7251;

    // 0x180a1ce29: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001fedb7 = t928;
    *(uint8_t*)0x7fff001fedb6 = t929;
    *(uint8_t*)0x7fff001fedb5 = t930;
    *(uint8_t*)0x7fff001fedb4 = t931;
    *(uint8_t*)0x7fff001fedb3 = t932;
    *(uint8_t*)0x7fff001fedb2 = t933;
    *(uint8_t*)0x7fff001fedb1 = t934;
    *(uint64_t*)0x7fff001fedb0 = v8360;

    // 0x180a1ce41: cmp r15, rax
    *(bytes<0>*)<sym> = t935;

    // 0x180a1ce4c: and eax, r11d
    *(bytes<0>*)<sym> = t936;

    // 0x180a1cf01: mov r9d, ebx
    *(bytes<0>*)<sym> = t937;

    // 0x180a1cf04: and r9d, r14d
    *(bytes<0>*)<sym> = t938;

    // 0x180a1cf07: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fedf7 = t939;
    *(uint8_t*)0x7fff001fedf6 = t940;
    *(uint8_t*)0x7fff001fedf5 = t941;
    *(uint8_t*)0x7fff001fedf4 = t942;
    *(uint8_t*)0x7fff001fedf3 = t943;
    *(uint8_t*)0x7fff001fedf2 = t944;
    *(uint8_t*)0x7fff001fedf1 = t945;
    *(uint64_t*)0x7fff001fedf0 = v8612;

    // 0x180a1cf1b: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fee07 = t946;
    *(uint8_t*)0x7fff001fee06 = t947;
    *(uint8_t*)0x7fff001fee05 = t948;
    *(uint8_t*)0x7fff001fee04 = t949;
    *(uint8_t*)0x7fff001fee03 = t950;
    *(uint8_t*)0x7fff001fee02 = t951;
    *(uint8_t*)0x7fff001fee01 = t952;
    *(uint64_t*)0x7fff001fee00 = v8417;

    // 0x180a1cf70: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v7107;

    // 0x180a1cf77: cmp r15, rcx
    *(bytes<0>*)<sym> = t953;

    // 0x180a1cfa6: movzx ecx, r14b
    *(bytes<0>*)<sym> = t954;
    *(bytes<0>*)<sym> = t955;

    // 0x180a1cfaa: and r15d, ecx
    *(bytes<0>*)<sym> = t956;

    // 0x180a1cfad: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fee47 = t957;
    *(uint8_t*)0x7fff001fee46 = t958;
    *(uint8_t*)0x7fff001fee45 = t959;
    *(uint8_t*)0x7fff001fee44 = t960;
    *(uint8_t*)0x7fff001fee43 = t961;
    *(uint8_t*)0x7fff001fee42 = t962;
    *(uint8_t*)0x7fff001fee41 = t963;
    *(uint64_t*)0x7fff001fee40 = v8816;

    // 0x180a1d07d: mov r8d, ebx
    *(bytes<0>*)<sym> = t937;

    // 0x180a1d094: movzx r8d, r8b
    *(bytes<0>*)<sym> = t964;
    *(bytes<0>*)<sym> = t965;

    // 0x180a1d098: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fee4f = t966;
    *(uint8_t*)0x7fff001fee4e = t967;
    *(uint8_t*)0x7fff001fee4d = t968;
    *(uint8_t*)0x7fff001fee4c = t969;
    *(uint8_t*)0x7fff001fee4b = t970;
    *(uint8_t*)0x7fff001fee4a = t971;
    *(uint8_t*)0x7fff001fee49 = t972;
    *(uint64_t*)0x7fff001fee48 = v9101;

    // 0x180a1d0dc: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001fedb7 = t973;
    *(uint8_t*)0x7fff001fedb6 = t974;
    *(uint8_t*)0x7fff001fedb5 = t975;
    *(uint8_t*)0x7fff001fedb4 = t976;
    *(uint8_t*)0x7fff001fedb3 = t977;
    *(uint8_t*)0x7fff001fedb2 = t978;
    *(uint8_t*)0x7fff001fedb1 = t979;
    *(uint64_t*)0x7fff001fedb0 = v9171;

    // 0x180a1d0f7: cmp r10, rcx
    *(bytes<0>*)<sym> = t980;

    // 0x180a1d103: movzx ecx, dl
    *(bytes<0>*)<sym> = t981;
    *(bytes<0>*)<sym> = t982;

    // 0x180a1d106: and edi, ecx
    *(bytes<0>*)<sym> = t983;

    // 0x180a1d10b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee5f = t984;
    *(uint8_t*)0x7fff001fee5e = t985;
    *(uint8_t*)0x7fff001fee5d = t986;
    *(uint8_t*)0x7fff001fee5c = t987;
    *(uint8_t*)0x7fff001fee5b = t988;
    *(uint8_t*)0x7fff001fee5a = t989;
    *(uint8_t*)0x7fff001fee59 = t990;
    *(uint64_t*)0x7fff001fee58 = v9228;

    // 0x180a1d164: cmp rbx, rcx
    *(bytes<0>*)<sym> = t991;

    // 0x180a1d1a4: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001fedb7 = t992;
    *(uint8_t*)0x7fff001fedb6 = t993;
    *(uint8_t*)0x7fff001fedb5 = t994;
    *(uint8_t*)0x7fff001fedb4 = t995;
    *(uint8_t*)0x7fff001fedb3 = t996;
    *(uint8_t*)0x7fff001fedb2 = t997;
    *(uint8_t*)0x7fff001fedb1 = t998;
    *(uint64_t*)0x7fff001fedb0 = v9401;

    // 0x180a1d266: mov esi, ebx
    *(bytes<0>*)<sym> = t937;

    // 0x180a1d268: and esi, eax
    *(bytes<0>*)<sym> = t999;

    // 0x180a1d26a: movzx r15d, sil
    *(bytes<0>*)<sym> = t1000;
    *(bytes<0>*)<sym> = t1001;

    // 0x180a1d286: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fee27 = t1002;
    *(uint8_t*)0x7fff001fee26 = t1003;
    *(uint8_t*)0x7fff001fee25 = t1004;
    *(uint8_t*)0x7fff001fee24 = t1005;
    *(uint8_t*)0x7fff001fee23 = t1006;
    *(uint8_t*)0x7fff001fee22 = t1007;
    *(uint8_t*)0x7fff001fee21 = t1008;
    *(uint64_t*)0x7fff001fee20 = v9646;

    // 0x180a1d295: and ecx, eax
    *(bytes<0>*)<sym> = t1009;

    // 0x180a1d297: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee77 = t1010;
    *(uint8_t*)0x7fff001fee76 = t1011;
    *(uint8_t*)0x7fff001fee75 = t1012;
    *(uint8_t*)0x7fff001fee74 = t1013;
    *(uint8_t*)0x7fff001fee73 = t1014;
    *(uint8_t*)0x7fff001fee72 = t1015;
    *(uint8_t*)0x7fff001fee71 = t1016;
    *(uint64_t*)0x7fff001fee70 = v9695;

    // 0x180a1d2de: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee17 = t1017;
    *(uint8_t*)0x7fff001fee16 = t1018;
    *(uint8_t*)0x7fff001fee15 = t1019;
    *(uint8_t*)0x7fff001fee14 = t1020;
    *(uint8_t*)0x7fff001fee13 = t1021;
    *(uint8_t*)0x7fff001fee12 = t1022;
    *(uint8_t*)0x7fff001fee11 = t1023;
    *(uint64_t*)0x7fff001fee10 = v9783;

    // 0x180a1d2f3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee57 = t1024;
    *(uint8_t*)0x7fff001fee56 = t1025;
    *(uint8_t*)0x7fff001fee55 = t1026;
    *(uint8_t*)0x7fff001fee54 = t1027;
    *(uint8_t*)0x7fff001fee53 = t1028;
    *(uint8_t*)0x7fff001fee52 = t1029;
    *(uint8_t*)0x7fff001fee51 = t1030;
    *(uint64_t*)0x7fff001fee50 = v9811;

    // 0x180a1d33e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fee1f = t1031;
    *(uint8_t*)0x7fff001fee1e = t1032;
    *(uint8_t*)0x7fff001fee1d = t1033;
    *(uint8_t*)0x7fff001fee1c = t1034;
    *(uint8_t*)0x7fff001fee1b = t1035;
    *(uint8_t*)0x7fff001fee1a = t1036;
    *(uint8_t*)0x7fff001fee19 = t1037;
    *(uint64_t*)0x7fff001fee18 = v9922;

    // 0x180a1d36e: movzx ebx, bl
    *(bytes<0>*)<sym> = t1038;
    *(bytes<0>*)<sym> = t1039;

    // 0x180a1d371: and ebx, 1
    *(bytes<0>*)<sym> = t1040;

    // 0x180a1d3a1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t1041;
    *(uint8_t*)0x7fff001fee66 = t1042;
    *(uint8_t*)0x7fff001fee65 = t1043;
    *(uint8_t*)0x7fff001fee64 = t1044;
    *(uint8_t*)0x7fff001fee63 = t1045;
    *(uint8_t*)0x7fff001fee62 = t1046;
    *(uint8_t*)0x7fff001fee61 = t1047;
    *(uint64_t*)0x7fff001fee60 = v10044;

    // 0x180a1d3b3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t1048;
    *(uint8_t*)0x7fff001fee6e = t1049;
    *(uint8_t*)0x7fff001fee6d = t1050;
    *(uint8_t*)0x7fff001fee6c = t1051;
    *(uint8_t*)0x7fff001fee6b = t1052;
    *(uint8_t*)0x7fff001fee6a = t1053;
    *(uint8_t*)0x7fff001fee69 = t1054;
    *(uint64_t*)0x7fff001fee68 = v10077;

    // 0x180a1d3e7: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee9f = t1031;
    *(uint8_t*)0x7fff001fee9e = t1032;
    *(uint8_t*)0x7fff001fee9d = t1033;
    *(uint8_t*)0x7fff001fee9c = t1034;
    *(uint8_t*)0x7fff001fee9b = t1035;
    *(uint8_t*)0x7fff001fee9a = t1036;
    *(uint8_t*)0x7fff001fee99 = t1037;
    *(uint64_t*)0x7fff001fee98 = v9922;

    // 0x180a1d3ea: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001feed7 = t1055;
    *(uint8_t*)0x7fff001feed6 = t1056;
    *(uint8_t*)0x7fff001feed5 = t1057;
    *(uint8_t*)0x7fff001feed4 = t1058;
    *(uint8_t*)0x7fff001feed3 = t1059;
    *(uint8_t*)0x7fff001feed2 = t1060;
    *(uint8_t*)0x7fff001feed1 = t1061;
    *(uint64_t*)0x7fff001feed0 = v10154;

    // 0x180a1d3ee: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001fef17 = t1062;
    *(uint8_t*)0x7fff001fef16 = t1063;
    *(uint8_t*)0x7fff001fef15 = t1064;
    *(uint8_t*)0x7fff001fef14 = t1065;
    *(uint8_t*)0x7fff001fef13 = t1066;
    *(uint8_t*)0x7fff001fef12 = t1067;
    *(uint8_t*)0x7fff001fef11 = t1068;
    *(uint64_t*)0x7fff001fef10 = v10110;

    // 0x180a1d3f6: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001fef1f = t1069;
    *(uint8_t*)0x7fff001fef1e = t1070;
    *(uint8_t*)0x7fff001fef1d = t1071;
    *(uint8_t*)0x7fff001fef1c = t1072;
    *(uint8_t*)0x7fff001fef1b = t1073;
    *(uint8_t*)0x7fff001fef1a = t1074;
    *(uint8_t*)0x7fff001fef19 = t1075;
    *(uint64_t*)0x7fff001fef18 = v10197;

    // 0x180a1d415: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001fef27 = t1076;
    *(uint8_t*)0x7fff001fef26 = t1077;
    *(uint8_t*)0x7fff001fef25 = t1078;
    *(uint8_t*)0x7fff001fef24 = t1079;
    *(uint8_t*)0x7fff001fef23 = t1080;
    *(uint8_t*)0x7fff001fef22 = t1081;
    *(uint8_t*)0x7fff001fef21 = t1082;
    *(uint64_t*)0x7fff001fef20 = v10226;

    // 0x180a1d444: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef67 = t1083;
    *(uint8_t*)0x7fff001fef66 = t1084;
    *(uint8_t*)0x7fff001fef65 = t1085;
    *(uint8_t*)0x7fff001fef64 = t1086;
    *(uint8_t*)0x7fff001fef63 = t1087;
    *(uint8_t*)0x7fff001fef62 = t1088;
    *(uint8_t*)0x7fff001fef61 = t1089;
    *(uint64_t*)0x7fff001fef60 = v10279;

    // 0x180a1d4d2: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fefbf = t1090;
    *(uint8_t*)0x7fff001fefbe = t1091;
    *(uint8_t*)0x7fff001fefbd = t1092;
    *(uint8_t*)0x7fff001fefbc = t1093;
    *(uint8_t*)0x7fff001fefbb = t1094;
    *(uint8_t*)0x7fff001fefba = t1095;
    *(uint8_t*)0x7fff001fefb9 = t1096;
    *(uint64_t*)0x7fff001fefb8 = v10461;

    // 0x180a1d4dd: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001ff00f = t1097;
    *(uint8_t*)0x7fff001ff00e = t1098;
    *(uint8_t*)0x7fff001ff00d = t1099;
    *(uint8_t*)0x7fff001ff00c = t1100;
    *(uint8_t*)0x7fff001ff00b = t1101;
    *(uint8_t*)0x7fff001ff00a = t1102;
    *(uint8_t*)0x7fff001ff009 = t1103;
    *(uint64_t*)0x7fff001ff008 = v10480;

    // 0x180a1d4e4: mov qword ptr [r8 + 0x190], r12
    *(uint8_t*)0x7fff001ff02f = t1104;
    *(uint8_t*)0x7fff001ff02e = t1105;
    *(uint8_t*)0x7fff001ff02d = t1106;
    *(uint8_t*)0x7fff001ff02c = t1107;
    *(uint8_t*)0x7fff001ff02b = t1108;
    *(uint8_t*)0x7fff001ff02a = t1109;
    *(uint8_t*)0x7fff001ff029 = t1110;
    *(uint64_t*)0x7fff001ff028 = v10132;

    // 0x180a1d502: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001ff037 = t1111;
    *(uint8_t*)0x7fff001ff036 = t1112;
    *(uint8_t*)0x7fff001ff035 = t1113;
    *(uint8_t*)0x7fff001ff034 = t1114;
    *(uint8_t*)0x7fff001ff033 = t1115;
    *(uint8_t*)0x7fff001ff032 = t1116;
    *(uint8_t*)0x7fff001ff031 = t1117;
    *(uint64_t*)0x7fff001ff030 = v10526;

    // 0x180a1d51d: mov qword ptr [r8 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff03f = t1118;
    *(uint8_t*)0x7fff001ff03e = t1119;
    *(uint8_t*)0x7fff001ff03d = t1120;
    *(uint8_t*)0x7fff001ff03c = t1121;
    *(uint8_t*)0x7fff001ff03b = t1122;
    *(uint8_t*)0x7fff001ff03a = t1123;
    *(uint8_t*)0x7fff001ff039 = t1124;
    *(uint64_t*)0x7fff001ff038 = v10563;

    // 0x180a1d52c: mov qword ptr [r8 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff047 = t1125;
    *(uint8_t*)0x7fff001ff046 = t1126;
    *(uint8_t*)0x7fff001ff045 = t1127;
    *(uint8_t*)0x7fff001ff044 = t1128;
    *(uint8_t*)0x7fff001ff043 = t1129;
    *(uint8_t*)0x7fff001ff042 = t1130;
    *(uint8_t*)0x7fff001ff041 = t1131;
    *(uint64_t*)0x7fff001ff040 = v10584;

    // 0x1803e4a17: call 0x180390039
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x80;
    *(uint8_t*)0x7fff001fee92 = 0x3e;
    *(uint8_t*)0x7fff001fee91 = 0x4a;
    *(uint64_t*)0x7fff001fee90 = 0x1803e4a1c;
```
