# Devirtualized pseudocode — chain bdll_1804076bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804076bd` |
| seed | `0x32691cb3a23e97bd` |
| insns_emulated | `4000` |
| expected_insns | `6414` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1815ed972` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3568 |
| raw mem_writes | 2864 |
| stmts after lifting | 6432 |
| constant-only writes before fold | 4220 |
| constant-only writes after fold  | 4220 |
| byte-stores coalesced | 334 |
| stmts killed by DCE | 3047 |
| CSE duplicate RHS avoided | 88 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x5629b76eb6d75111
   rcx = 0xd
   rdx = 0x6dd6b129c5669d00
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fea60
   rip = 0x1815ed976
```

## CSE common sub-expressions

```
    t1 = (v3161 + v3332)
    t2 = (v3163 + v3368)
    t3 = (v3700 - v3702)
    t4 = (v3714 + v3704)
    t5 = (v3729 + v3721)
    t6 = (v3748 - v3702)
    t7 = (v3750 + v3741)
    t8 = (v3766 + v3758)
    t9 = (v3786 + v3704)
   t10 = (v3793 - v3803)
   t11 = (v3815 + v3807)
   t12 = (v3803 + v3825)
   t13 = -(v3970)
   t14 = (v3982 ^ v3980)
   t15 = (v3984 * v3980)
   t16 = (v3995 >> 0x3c)
   t17 = (v4004 >> 0x20)
   t18 = (v4006 >> (zext<64>(extract<7:0>(v3997)) & 0x3f))
   t19 = (v4020 + v3970)
   t20 = (v4013 ^ v3991)
   t21 = (v4043 * v3980)
   t22 = (v4056 ^ v4054)
   t23 = (v4058 * v4054)
   t24 = (v4069 >> 0x3c)
   t25 = (v4078 >> 0x20)
   t26 = (v4080 >> (zext<64>(extract<7:0>(v4071)) & 0x3f))
   t27 = (v4096 ^ v4094)
   t28 = (v4098 * v4094)
   t29 = (v4109 >> 0x3c)
   t30 = (v4118 >> 0x20)
   t31 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t32 = (v4087 ^ v4065)
   t33 = (v4134 * v4054)
   t34 = (v4127 ^ v4105)
   t35 = (v4145 * v4094)
   t36 = (v4152 ^ v4141)
   t37 = (v4163 ^ v4156)
   t38 = (v4174 ^ v4172)
   t39 = (v4176 * v4172)
   t40 = (v4187 >> 0x3c)
   t41 = (v4196 >> 0x20)
   t42 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t43 = (v4205 ^ v4183)
   t44 = (v4212 * v4172)
   t45 = (v4219 ^ v4141)
   t46 = (v4230 ^ v4223)
   t47 = (v4050 ^ v4141)
   t48 = (v4272 + v4254)
   t49 = (v4232 | v4165)
   t50 = concat(0x0, ((v4294 == 1) ? 0x1 : 0x0))
   t51 = (v4300 ^ v4298)
   t52 = (v4302 * v4298)
   t53 = (v4313 >> 0x3c)
   t54 = (v4322 >> 0x20)
   t55 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t56 = (v4331 ^ v4309)
   t57 = (v4338 * v4298)
   t58 = (v4345 ^ v4141)
   t59 = concat(0x0, ((v4364 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4370)
   t61 = (v4274 * v4371)
   t62 = (v4430 ^ v4426)
   t63 = (v4432 * v4426)
   t64 = (v4443 >> 0x3c)
   t65 = (v4452 >> 0x20)
   t66 = (v4454 >> (zext<64>(extract<7:0>(v4445)) & 0x3f))
   t67 = (v4461 ^ v4439)
   t68 = (v4468 * v4426)
   t69 = (v4481 ^ v4479)
   t70 = (v4485 * v4479)
   t71 = (v4496 >> 0x3c)
   t72 = (v4505 >> 0x20)
   t73 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t74 = (v4514 ^ v4492)
   t75 = (v4521 * v4479)
   t76 = (v4475 ^ v4528)
   t77 = (v4428 ^ v4539)
   t78 = (v4541 * v4539)
   t79 = (v4552 >> 0x3c)
   t80 = (v4561 >> 0x20)
   t81 = (v4563 >> (zext<64>(extract<7:0>(v4554)) & 0x3f))
   t82 = (v4577 ^ v4532)
   t83 = (v4570 ^ v4548)
   t84 = (v4599 * v4539)
   t85 = (v4606 ^ v4528)
   t86 = (v4619 ^ v4617)
   t87 = (v4621 * v4617)
   t88 = (v4632 >> 0x3c)
   t89 = (v4641 >> 0x20)
   t90 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t91 = (v4657 ^ v4610)
   t92 = (v4650 ^ v4628)
   t93 = (v4679 * v4617)
   t94 = (v4686 ^ v4528)
   t95 = (v4697 ^ v4690)
   t96 = (v4741 - v4389)
   t97 = (v4755 | v4586)
   t98 = (v4757 | v4706)
   t99 = concat(0x0, ((v4769 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v4775)
  t101 = (v4798 ^ v4796)
  t102 = (v4800 * v4796)
  t103 = (v4811 >> 0x3c)
  t104 = (v4820 >> 0x20)
  t105 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
  t106 = (v4829 ^ v4807)
  t107 = (v4836 * v4796)
  t108 = (v4843 ^ v4528)
  t109 = (v4751 + v4389)
  t110 = (v4873 - v4865)
  t111 = (v4883 + v4875)
  t112 = (v4885 * v4783)
  t113 = (v4893 + v4865)
  t114 = -(v5044)
  t115 = (v5065 - v4937)
  t116 = concat(extract<63:8>(v4666), 0x0)
  t117 = (v5386 - v5088)
  t118 = (v5358 + v5399)
  t119 = (v5046 - v5088)
  t120 = (v5435 + v5427)
  t121 = (v5837 + v5399)
  t122 = (v5844 - v5571)
  t123 = (v5868 + v5860)
  t124 = (v4937 + v2948)
  t125 = (v5878 + v5088)
  t126 = (v5894 + v5571)
  t127 = (v5910 + v5902)
  t128 = (v6092 | v4579)
  t129 = (v6094 | v4659)
  t130 = concat(extract<63:8>(v6114), ((v6119 == 0) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v6114), (((v6119 == 0) ? 0x1 : 0x0) & 0xb2))
  t132 = zext<?>(v6138)
  t133 = (v6139 | v6049)
  t134 = (v5997 * v6155)
  t135 = (v6155 * v5985)
  t136 = extract<127:64>((zext<?>(v6155) * 0xffffffffa8400618))
  t137 = (v6167 + v6162)
  t138 = (v6166 + v5978)
  t139 = (v6171 + zext<?>(v6181))
  t140 = (v6230 - v6232)
  t141 = (v6309 + v6232)
  t142 = (v6336 + v4254)
  t143 = (v6344 * v6352)
  t144 = (v6358 - v6354)
  t145 = (v6368 + v6360)
  t146 = (v6400 + v6398)
  t147 = (v6410 | v4776)
  t148 = (v6370 * v6412)
  t149 = (v6423 * v6412)
  t150 = (v6390 * v6412)
  t151 = (v6455 * v6352)
  t152 = (v6461 + v6457)
  t153 = (v6463 * v6412)
  t154 = (v6412 | v6352)
  t155 = (v6495 * v6402)
  t156 = (v6501 - v6497)
  t157 = (v6511 + v6503)
  t158 = (v6402 - v6497)
  t159 = (v6497 + v6531)
  t160 = (v6535 - v6553)
  t161 = (v6543 + v6553)
  t162 = (v6573 + v6565)
  t163 = (v6457 - v6475)
  t164 = (v6591 + v6583)
  t165 = (v6583 - v6601)
  t166 = (v6613 + v6605)
  t167 = (v6575 + v6643)
  t168 = (v6668 + v3083)
  t169 = (v6670 - v6529)
  t170 = (v6688 + v3311)
  t171 = (v6772 + v6770)
  t172 = (v6488 * v6774)
  t173 = (v6796 - v6792)
  t174 = (v6784 + v6798)
  t175 = (v6774 - v6814)
  t176 = (v6818 - v6792)
  t177 = (v6792 + v6766)
  t178 = (v6840 + v6814)
  t179 = (v6856 + v6848)
  t180 = (v6858 + v6838)
  t181 = (v7023 - v6354)
  t182 = (v7025 - v6419)
  t183 = (v7041 + v7033)
  t184 = (v6419 + v6354)
  t185 = (v7059 + v7051)
  t186 = (v7061 + v7069)
  t187 = (v7094 + v6425)
  t188 = (v7119 + v6440)
  t189 = (v7146 + v4847)
  t190 = (v7148 * v4776)
  t191 = (v7174 + v7156)
  t192 = (v7214 * v4371)
  t193 = (v7228 + v7220)
  t194 = (v7220 - v7238)
  t195 = (v7250 + v7242)
  t196 = (v7216 + v7160)
  t197 = (v7264 + v6471)
  t198 = (v7272 + v6601)
  t199 = (v7288 + v7238)
  t200 = (v7312 + v7304)
  t201 = (v7314 + v5944)
  t202 = (v7371 * v7365)
  t203 = (v7396 ^ v7394)
  t204 = concat(0x0, (((~(v7430) & ~(v7434)) == 1) ? 0x1 : 0x0))
  t205 = (v7444 * v7365)
  t206 = (v7446 + v7355)
  t207 = (v7450 + 0xfffffffffffffc30)
  t208 = (v7466 - v7398)
  t209 = (v7482 + v7474)
  t210 = (v7492 + v7398)
  t211 = (v7484 * v7436)
  t212 = (v7500 + v7576)
  t213 = (v8169 ^ v7394)
  t214 = (v8216 - v8171)
  t215 = (v8232 + v8224)
  t216 = (v8244 + v8171)
  t217 = (v8242 * v7580)
  t218 = (v8254 + v8044)
  t219 = zext<?>(v8493)
  t220 = concat(extract<63:8>(v8494), (extract<7:0>(v7394) ^ 0x3a))
  t221 = concat(extract<63:8>(v8494), ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t222 = zext<?>(v8528)
  t223 = concat(extract<63:8>(v8529), ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t224 = zext<?>(v9131)
  t225 = concat(extract<63:8>(v9132), (extract<7:0>(v8496) ^ 0xa))
  t226 = concat(extract<63:8>(v9132), ((extract<7:0>(v8496) ^ 0xa) + 0x95))
  t227 = concat(extract<63:16>(v9132), 0x0)
  t228 = zext<?>(v9186)
  t229 = zext<?>(v10114)
  t230 = concat(extract<63:8>(v10115), extract<7:0>(v10112))
  t231 = concat(extract<63:8>(v10115), 0x0)
  t232 = concat(extract<63:8>(v10112), (extract<7:0>(v10112) ^ 0x1))
  t233 = zext<?>(v10151)
  t234 = concat(extract<63:8>(v10152), (extract<7:0>(v10112) ^ 0x1))
  t235 = concat(extract<63:8>(v10152), 0x0)
  t236 = concat(0x0, ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t237 = zext<?>(v10281)
  t238 = concat(extract<63:8>(v10282), extract<7:0>(v10281))
  t239 = zext<?>(v10315)
  t240 = concat(extract<63:16>(v10316), 0x0)
  t241 = concat(extract<63:8>(v10318), 0x0)
  t242 = concat(0x0, (extract<7:0>(v10112) ^ 0x1))
  t243 = concat(0x0, ((extract<7:0>(v8496) ^ 0xa) + 0x95))
  t244 = concat(0x4ca4af38490d4c, ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t245 = zext<?>(v12668)
  t246 = concat(extract<63:8>(v12669), ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t247 = concat(extract<63:8>(v12691), extract<7:0>(v10281))
  t248 = concat(extract<63:16>(v12691), 0x0)
  t249 = concat(extract<63:8>(v12709), 0x0)
  t250 = concat(extract<63:8>(v12733), 0x0)
  t251 = zext<?>(v12754)
  t252 = concat(extract<63:8>(v12755), (extract<7:0>(v10112) ^ 0x1))
  t253 = concat(extract<63:8>(v12755), 0x0)
  t254 = zext<?>(v12846)
  t255 = concat(extract<63:8>(v12847), ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t256 = concat(extract<63:8>(v12863), extract<7:0>(v10281))
  t257 = zext<?>(v12883)
  t258 = concat(extract<63:16>(v12884), 0x0)
  t259 = concat(extract<63:8>(v12886), 0x0)
  t260 = zext<?>(v13575)
  t261 = zext<?>(v13589)
  t262 = zext<?>(v13613)
  t263 = concat(extract<63:8>(v13597), 0x0)
  t264 = zext<?>(v13631)
  t265 = zext<?>(v13634)
  t266 = concat(extract<63:8>(v13632), 0x3)
  t267 = zext<?>(v13764)
  t268 = concat(0x95cc88fd8dc562, ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t269 = zext<?>(v14682)
  t270 = concat(extract<63:8>(v14683), ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t271 = zext<?>(v15464)
  t272 = concat(extract<63:8>(v15465), extract<7:0>(v15462))
  t273 = concat(extract<63:8>(v15465), 0x0)
  t274 = zext<?>(v15490)
  t275 = concat(extract<63:8>(v15491), v13574)
  t276 = concat(extract<63:8>(v15491), 0x0)
  t277 = concat(0x1, ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t278 = concat(extract<63:8>(v15645), extract<7:0>(v10281))
  t279 = concat(extract<63:16>(v15645), 0x0)
  t280 = concat(extract<63:8>(v15663), 0x0)
  t281 = zext<?>(v15846)
  t282 = concat(extract<63:8>(v15847), extract<7:0>(v15462))
  t283 = concat(0x0, v13574)
  t284 = concat(extract<63:8>(v16173), 0x0)
  t285 = concat(0xe8bb2b5c8aa8b3, ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t286 = zext<?>(v17783)
  t287 = concat(extract<63:8>(v17784), ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t288 = concat(extract<63:8>(v17817), extract<7:0>(v10281))
  t289 = concat(extract<63:16>(v17817), 0x0)
  t290 = concat(extract<63:8>(v17835), 0x0)
  t291 = zext<?>(v17857)
  t292 = concat(extract<63:8>(v17858), extract<7:0>(v17855))
  t293 = concat(extract<63:8>(v17858), 0x0)
  t294 = zext<?>(v17883)
  t295 = concat(extract<63:8>(v17884), v13574)
  t296 = concat(extract<63:8>(v17884), 0x0)
  t297 = zext<?>(v18011)
  t298 = concat(extract<63:8>(v18012), extract<7:0>(v17855))
  t299 = concat(extract<63:8>(v18012), 0x0)
  t300 = zext<?>(v18039)
  t301 = concat(extract<63:8>(v18040), v13574)
  t302 = concat(extract<63:8>(v18040), 0x0)
  t303 = zext<?>(v18095)
  t304 = concat(extract<63:8>(v18096), 0x1)
  t305 = concat(extract<63:8>(v18096), 0x0)
  t306 = zext<?>(v18112)
  t307 = zext<?>(v18139)
  t308 = concat(extract<63:8>(v18140), ((extract<7:0>(v7394) ^ 0x3a) + 0xa4))
  t309 = concat(extract<63:8>(v18160), extract<7:0>(v10281))
  t310 = concat(extract<63:16>(v18160), 0x0)
  t311 = concat(extract<63:8>(v18178), 0x0)
  t312 = concat(extract<63:8>(v18096), 0xfe)
  t313 = concat(extract<63:8>(v18113), 0x0)
  t314 = zext<?>(v18536)
  t315 = concat(extract<63:16>(v18537), 0x0)
  t316 = concat(extract<63:8>(v18500), 0x0)
  t317 = concat(extract<63:8>(v18563), 0x0)
  t318 = zext<?>(v18576)
  t319 = zext<?>(v18820)
  t320 = concat(extract<63:16>(v18821), 0x0)
  t321 = concat(0x0, (((~(v18950) & ~(v18954)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v19056)
  t323 = concat(extract<63:16>(v19057), 0x0)
  t324 = zext<?>(v19063)
  t325 = zext<?>(v19145)
  t326 = concat(extract<63:16>(v19146), 0x0)
  t327 = zext<?>(v19182)
  t328 = zext<?>(v19191)
  t329 = zext<?>(v19202)
  t330 = zext<?>(v19210)
  t331 = zext<?>(v19239)
  t332 = concat(extract<63:8>(v18113), 0x1)
  t333 = concat(extract<63:8>(v19240), (((~(v19291) & ~(v19295)) == 1) ? 0x1 : 0x0))
  t334 = concat(0x0, ((v19304 == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, ((((~(v18950) & ~(v18954)) == 1) ? 0x1 : 0x0) & ((v19304 == 1) ? 0x1 : 0x0)))
  t336 = concat(0x0, (((((~(v18950) & ~(v18954)) == 1) ? 0x1 : 0x0) & ((v19304 == 1) ? 0x1 : 0x0)) | (((~(v19291) & ~(v19295)) == 1) ? 0x1 : 0x0)))
  t337 = concat(0xae9700, -((((((~(v18950) & ~(v18954)) == 1) ? 0x1 : 0x0) & ((v19304 == 1) ? 0x1 : 0x0)) | (((~(v19291) & ~(v19295)) == 1) ? 0x1 : 0x0))))
  t338 = zext<?>(v19379)
  t339 = zext<?>(v19382)
  t340 = zext<?>(v19392)
  t341 = zext<?>(v19400)
  t342 = (v19419 ^ v19421)
  t343 = concat(0x0, (((~(v19441) & ~(v19445)) == 1) ? 0x1 : 0x0))
  t344 = (v19449 - v19423)
  t345 = (v19459 + v19451)
  t346 = concat(extract<63:8>(v19451), ((v7409 == 1) ? 0x1 : 0x0))
  t347 = concat(extract<63:8>(v19451), (((v7409 == 1) ? 0x1 : 0x0) | (((~(v19441) & ~(v19445)) == 1) ? 0x1 : 0x0)))
  t348 = zext<?>(v19490)
  t349 = (v19461 * v19491)
  t350 = (v19423 + v19497)
  t351 = (v19499 + v19493)
  t352 = (v19531 ^ v19421)
  t353 = (v19523 - v19533)
  t354 = (v19588 + v19540)
  t355 = (v19766 + v19758)
  t356 = (v19533 + v19758)
  t357 = (v19904 + v19896)
  t358 = (v19906 + v19914)
  t359 = (v19918 * v19950)
  t360 = (v19948 + v19952)
  t361 = (v19940 - v19952)
  t362 = (v19964 * v19447)
  t363 = (v20111 ^ v20113)
  t364 = (v20115 + v19758)
  t365 = (v20141 + v20133)
  t366 = (v20151 ^ v20113)
  t367 = (v20153 + v19758)
  t368 = (v20168 + v20160)
  t369 = (v20197 * v19950)
  t370 = (v20243 * v19950)
  t371 = concat(extract<63:8>(v21405), (v13574 ^ 0x1))
  t372 = concat(extract<63:8>(v21405), 0x0)
  t373 = concat(extract<63:8>(v21405), 0x1)
  t374 = zext<?>(v21463)
  t375 = (v21512 ^ v21514)
  t376 = (v21516 + v21523)
  t377 = (v21563 + v21555)
  t378 = (v21565 * v19447)
  t379 = zext<?>(v21581)
  t380 = concat(extract<63:8>(v21582), (extract<7:0>(v21579) ^ 0x16))
  t381 = concat(extract<63:8>(v21582), ((extract<7:0>(v21579) ^ 0x16) + 0xbb))
  t382 = (v21619 ^ v21514)
  t383 = (v21623 + v21523)
  t384 = (v21638 + v21630)
  t385 = (v21648 ^ v21514)
  t386 = (v21650 + v21523)
  t387 = (v21665 + v21657)
  t388 = (v21675 ^ v21514)
  t389 = (v21684 + v21677)
  t390 = (v21696 ^ v21621)
  t391 = (v21698 + v21523)
  t392 = (v21713 + v21705)
  t393 = (v21723 ^ v21621)
  t394 = (v21725 + v21523)
  t395 = (v21740 + v21732)
  t396 = (v21768 * v21541)
  t397 = (v21797 * v21541)
  t398 = (v21694 ^ v8124)
  t399 = (v21830 * v21541)
  t400 = (v21880 * v21541)
  t401 = (v22229 ^ v22225)
  t402 = (v22231 * v22225)
  t403 = (v22242 >> 0x3c)
  t404 = (v22251 >> 0x20)
  t405 = (v22253 >> (zext<64>(extract<7:0>(v22244)) & 0x3f))
  t406 = (v22269 ^ v22267)
  t407 = (v22271 * v22267)
  t408 = (v22282 >> 0x3c)
  t409 = (v22291 >> 0x20)
  t410 = (v22293 >> (zext<64>(extract<7:0>(v22284)) & 0x3f))
  t411 = (v22260 ^ v22238)
  t412 = (v22412 * v22419)
  t413 = (v22300 ^ v22278)
  t414 = (v22425 * v22267)
  t415 = (v22421 ^ v22432)
  t416 = concat(0x0, ((v22455 == 1) ? 0x1 : 0x0))
  t417 = (v22459 ^ v22457)
  t418 = (v22467 * v22457)
  t419 = (v22478 >> 0x3c)
  t420 = (v22487 >> 0x20)
  t421 = (v22489 >> (zext<64>(extract<7:0>(v22480)) & 0x3f))
  t422 = (v22496 ^ v22474)
  t423 = (v22503 * v22457)
  t424 = (v22510 ^ v22432)
  t425 = concat(0x0, ((v22536 == 1) ? 0x1 : 0x0))
  t426 = (v22555 ^ v22553)
  t427 = (v22557 * v22553)
  t428 = (v22568 >> 0x3c)
  t429 = (v22577 >> 0x20)
  t430 = (v22579 >> (zext<64>(extract<7:0>(v22570)) & 0x3f))
  t431 = zext<?>(v22593)
  t432 = concat(extract<63:8>(v22594), (((v22536 == 1) ? 0x1 : 0x0) & ((v22455 == 1) ? 0x1 : 0x0)))
  t433 = zext<?>(v22604)
  t434 = (v22586 ^ v22564)
  t435 = (v22633 * v22553)
  t436 = (v22640 ^ v22432)
  t437 = concat(0x0, ((v22666 == 1) ? 0x1 : 0x0))
  t438 = zext<?>(v22670)
  t439 = (v22682 ^ v22680)
  t440 = (v22684 * v22680)
  t441 = (v22695 >> 0x3c)
  t442 = (v22704 >> 0x20)
  t443 = (v22708 >> (zext<64>(extract<7:0>(v22697)) & 0x3f))
  t444 = (v22715 ^ v22706)
  t445 = (v22806 * v22680)
  t446 = (v22813 ^ v22432)
  t447 = (v22832 + v22824)
  t448 = zext<?>(v22844)
  t449 = (v22834 * v22845)
  t450 = (v22908 - v22867)
  t451 = zext<?>(v22931)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2050)
  t460 = extract<55:48>(v2050)
  t461 = extract<47:40>(v2050)
  t462 = extract<39:32>(v2050)
  t463 = extract<31:24>(v2050)
  t464 = extract<23:16>(v2050)
  t465 = extract<15:8>(v2050)
  t466 = extract<63:56>(v2056)
  t467 = extract<55:48>(v2056)
  t468 = extract<47:40>(v2056)
  t469 = extract<39:32>(v2056)
  t470 = extract<31:24>(v2056)
  t471 = extract<23:16>(v2056)
  t472 = extract<15:8>(v2056)
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v2055)
  t488 = extract<55:48>(v2055)
  t489 = extract<47:40>(v2055)
  t490 = extract<39:32>(v2055)
  t491 = extract<31:24>(v2055)
  t492 = extract<23:16>(v2055)
  t493 = extract<15:8>(v2055)
  t494 = extract<63:56>(v2054)
  t495 = extract<55:48>(v2054)
  t496 = extract<47:40>(v2054)
  t497 = extract<39:32>(v2054)
  t498 = extract<31:24>(v2054)
  t499 = extract<23:16>(v2054)
  t500 = extract<15:8>(v2054)
  t501 = extract<63:56>(v2051)
  t502 = extract<55:48>(v2051)
  t503 = extract<47:40>(v2051)
  t504 = extract<39:32>(v2051)
  t505 = extract<31:24>(v2051)
  t506 = extract<23:16>(v2051)
  t507 = extract<15:8>(v2051)
  t508 = extract<63:56>(v2247)
  t509 = extract<55:48>(v2247)
  t510 = extract<47:40>(v2247)
  t511 = extract<39:32>(v2247)
  t512 = extract<31:24>(v2247)
  t513 = extract<23:16>(v2247)
  t514 = extract<15:8>(v2247)
  t515 = extract<63:56>(v2058)
  t516 = extract<55:48>(v2058)
  t517 = extract<47:40>(v2058)
  t518 = extract<39:32>(v2058)
  t519 = extract<31:24>(v2058)
  t520 = extract<23:16>(v2058)
  t521 = extract<15:8>(v2058)
  t522 = extract<63:56>(v2053)
  t523 = extract<55:48>(v2053)
  t524 = extract<47:40>(v2053)
  t525 = extract<39:32>(v2053)
  t526 = extract<31:24>(v2053)
  t527 = extract<23:16>(v2053)
  t528 = extract<15:8>(v2053)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = extract<63:56>(v3018)
  t537 = extract<55:48>(v3018)
  t538 = extract<47:40>(v3018)
  t539 = extract<39:32>(v3018)
  t540 = extract<31:24>(v3018)
  t541 = extract<23:16>(v3018)
  t542 = extract<15:8>(v3018)
  t543 = extract<63:56>(v3057)
  t544 = extract<55:48>(v3057)
  t545 = extract<47:40>(v3057)
  t546 = extract<39:32>(v3057)
  t547 = extract<31:24>(v3057)
  t548 = extract<23:16>(v3057)
  t549 = extract<15:8>(v3057)
  t550 = extract<63:56>(v3083)
  t551 = extract<55:48>(v3083)
  t552 = extract<47:40>(v3083)
  t553 = extract<39:32>(v3083)
  t554 = extract<31:24>(v3083)
  t555 = extract<23:16>(v3083)
  t556 = extract<15:8>(v3083)
  t557 = extract<63:56>(v3096)
  t558 = extract<55:48>(v3096)
  t559 = extract<47:40>(v3096)
  t560 = extract<39:32>(v3096)
  t561 = extract<31:24>(v3096)
  t562 = extract<23:16>(v3096)
  t563 = extract<15:8>(v3096)
  t564 = extract<63:56>(v3109)
  t565 = extract<55:48>(v3109)
  t566 = extract<47:40>(v3109)
  t567 = extract<39:32>(v3109)
  t568 = extract<31:24>(v3109)
  t569 = extract<23:16>(v3109)
  t570 = extract<15:8>(v3109)
  t571 = extract<63:56>(v3135)
  t572 = extract<55:48>(v3135)
  t573 = extract<47:40>(v3135)
  t574 = extract<39:32>(v3135)
  t575 = extract<31:24>(v3135)
  t576 = extract<23:16>(v3135)
  t577 = extract<15:8>(v3135)
  t578 = extract<63:56>(v3347)
  t579 = extract<55:48>(v3347)
  t580 = extract<47:40>(v3347)
  t581 = extract<39:32>(v3347)
  t582 = extract<31:24>(v3347)
  t583 = extract<23:16>(v3347)
  t584 = extract<15:8>(v3347)
  t585 = extract<63:56>(v3383)
  t586 = extract<55:48>(v3383)
  t587 = extract<47:40>(v3383)
  t588 = extract<39:32>(v3383)
  t589 = extract<31:24>(v3383)
  t590 = extract<23:16>(v3383)
  t591 = extract<15:8>(v3383)
  t592 = extract<63:56>(v4024)
  t593 = extract<55:48>(v4024)
  t594 = extract<47:40>(v4024)
  t595 = extract<39:32>(v4024)
  t596 = extract<31:24>(v4024)
  t597 = extract<23:16>(v4024)
  t598 = extract<15:8>(v4024)
  t599 = extract<63:56>(v4254)
  t600 = extract<55:48>(v4254)
  t601 = extract<47:40>(v4254)
  t602 = extract<39:32>(v4254)
  t603 = extract<31:24>(v4254)
  t604 = extract<23:16>(v4254)
  t605 = extract<15:8>(v4254)
  t606 = (v4349 - v4356)
  t607 = (extract<31:0>(v4368) & extract<31:0>(v4296))
  t608 = extract<63:56>(v4371)
  t609 = extract<55:48>(v4371)
  t610 = extract<47:40>(v4371)
  t611 = extract<39:32>(v4371)
  t612 = extract<31:24>(v4370)
  t613 = extract<23:16>(v4370)
  t614 = extract<15:8>(v4370)
  t615 = extract<63:56>(v4579)
  t616 = extract<55:48>(v4579)
  t617 = extract<47:40>(v4579)
  t618 = extract<39:32>(v4579)
  t619 = extract<31:24>(v4579)
  t620 = extract<23:16>(v4579)
  t621 = extract<15:8>(v4579)
  t622 = extract<63:56>(v4659)
  t623 = extract<55:48>(v4659)
  t624 = extract<47:40>(v4659)
  t625 = extract<39:32>(v4659)
  t626 = extract<31:24>(v4659)
  t627 = extract<23:16>(v4659)
  t628 = extract<15:8>(v4659)
  t629 = extract<63:56>(v4699)
  t630 = extract<55:48>(v4699)
  t631 = extract<47:40>(v4699)
  t632 = extract<39:32>(v4699)
  t633 = extract<31:24>(v4699)
  t634 = extract<23:16>(v4699)
  t635 = extract<15:8>(v4699)
  t636 = (extract<31:0>(v4773) & 0x1)
  t637 = extract<63:56>(v4776)
  t638 = extract<55:48>(v4776)
  t639 = extract<47:40>(v4776)
  t640 = extract<39:32>(v4776)
  t641 = extract<31:24>(v4775)
  t642 = extract<23:16>(v4775)
  t643 = extract<15:8>(v4775)
  t644 = extract<63:56>(v4847)
  t645 = extract<55:48>(v4847)
  t646 = extract<47:40>(v4847)
  t647 = extract<39:32>(v4847)
  t648 = extract<31:24>(v4847)
  t649 = extract<23:16>(v4847)
  t650 = extract<15:8>(v4847)
  t651 = extract<63:56>(v5088)
  t652 = extract<55:48>(v5088)
  t653 = extract<47:40>(v5088)
  t654 = extract<39:32>(v5088)
  t655 = extract<31:24>(v5088)
  t656 = extract<23:16>(v5088)
  t657 = extract<15:8>(v5088)
  t658 = extract<63:56>(v5944)
  t659 = extract<55:48>(v5944)
  t660 = extract<47:40>(v5944)
  t661 = extract<39:32>(v5944)
  t662 = extract<31:24>(v5944)
  t663 = extract<23:16>(v5944)
  t664 = extract<15:8>(v5944)
  t665 = extract<63:56>(v6007)
  t666 = extract<55:48>(v6007)
  t667 = extract<47:40>(v6007)
  t668 = extract<39:32>(v6007)
  t669 = extract<31:24>(v6007)
  t670 = extract<23:16>(v6007)
  t671 = extract<15:8>(v6007)
  t672 = (((v6119 == 0) ? 0x1 : 0x0) & 0xb2)
  t673 = zext<?>(v6137)
  t674 = extract<63:56>(v5952)
  t675 = extract<55:48>(v5952)
  t676 = extract<47:40>(v5952)
  t677 = extract<39:32>(v5952)
  t678 = extract<31:24>(v5952)
  t679 = extract<23:16>(v5952)
  t680 = extract<15:8>(v5952)
  t681 = extract<63:56>(v6179)
  t682 = extract<55:48>(v6179)
  t683 = extract<47:40>(v6179)
  t684 = extract<39:32>(v6179)
  t685 = extract<31:24>(v6179)
  t686 = extract<23:16>(v6179)
  t687 = extract<15:8>(v6179)
  t688 = extract<63:56>(v6187)
  t689 = extract<55:48>(v6187)
  t690 = extract<47:40>(v6187)
  t691 = extract<39:32>(v6187)
  t692 = extract<31:24>(v6187)
  t693 = extract<23:16>(v6187)
  t694 = extract<15:8>(v6187)
  t695 = extract<63:56>(v6313)
  t696 = extract<55:48>(v6313)
  t697 = extract<47:40>(v6313)
  t698 = extract<39:32>(v6313)
  t699 = extract<31:24>(v6313)
  t700 = extract<23:16>(v6313)
  t701 = extract<15:8>(v6313)
  t702 = extract<63:56>(v6425)
  t703 = extract<55:48>(v6425)
  t704 = extract<47:40>(v6425)
  t705 = extract<39:32>(v6425)
  t706 = extract<31:24>(v6425)
  t707 = extract<23:16>(v6425)
  t708 = extract<15:8>(v6425)
  t709 = extract<63:56>(v6440)
  t710 = extract<55:48>(v6440)
  t711 = extract<47:40>(v6440)
  t712 = extract<39:32>(v6440)
  t713 = extract<31:24>(v6440)
  t714 = extract<23:16>(v6440)
  t715 = extract<15:8>(v6440)
  t716 = extract<63:56>(v6471)
  t717 = extract<55:48>(v6471)
  t718 = extract<47:40>(v6471)
  t719 = extract<39:32>(v6471)
  t720 = extract<31:24>(v6471)
  t721 = extract<23:16>(v6471)
  t722 = extract<15:8>(v6471)
  t723 = extract<63:56>(v6647)
  t724 = extract<55:48>(v6647)
  t725 = extract<47:40>(v6647)
  t726 = extract<39:32>(v6647)
  t727 = extract<31:24>(v6647)
  t728 = extract<23:16>(v6647)
  t729 = extract<15:8>(v6647)
  t730 = extract<63:56>(v6692)
  t731 = extract<55:48>(v6692)
  t732 = extract<47:40>(v6692)
  t733 = extract<39:32>(v6692)
  t734 = extract<31:24>(v6692)
  t735 = extract<23:16>(v6692)
  t736 = extract<15:8>(v6692)
  t737 = extract<63:56>(v6866)
  t738 = extract<55:48>(v6866)
  t739 = extract<47:40>(v6866)
  t740 = extract<39:32>(v6866)
  t741 = extract<31:24>(v6866)
  t742 = extract<23:16>(v6866)
  t743 = extract<15:8>(v6866)
  t744 = extract<63:56>(v7075)
  t745 = extract<55:48>(v7075)
  t746 = extract<47:40>(v7075)
  t747 = extract<39:32>(v7075)
  t748 = extract<31:24>(v7075)
  t749 = extract<23:16>(v7075)
  t750 = extract<15:8>(v7075)
  t751 = extract<63:56>(v7096)
  t752 = extract<55:48>(v7096)
  t753 = extract<47:40>(v7096)
  t754 = extract<39:32>(v7096)
  t755 = extract<31:24>(v7096)
  t756 = extract<23:16>(v7096)
  t757 = extract<15:8>(v7096)
  t758 = extract<63:56>(v7127)
  t759 = extract<55:48>(v7127)
  t760 = extract<47:40>(v7127)
  t761 = extract<39:32>(v7127)
  t762 = extract<31:24>(v7127)
  t763 = extract<23:16>(v7127)
  t764 = extract<15:8>(v7127)
  t765 = extract<63:56>(v7182)
  t766 = extract<55:48>(v7182)
  t767 = extract<47:40>(v7182)
  t768 = extract<39:32>(v7182)
  t769 = extract<31:24>(v7182)
  t770 = extract<23:16>(v7182)
  t771 = extract<15:8>(v7182)
  t772 = extract<63:56>(v7338)
  t773 = extract<55:48>(v7338)
  t774 = extract<47:40>(v7338)
  t775 = extract<39:32>(v7338)
  t776 = extract<31:24>(v7338)
  t777 = extract<23:16>(v7338)
  t778 = extract<15:8>(v7338)
  t779 = extract<63:56>(v7365)
  t780 = extract<55:48>(v7365)
  t781 = extract<47:40>(v7365)
  t782 = extract<39:32>(v7365)
  t783 = extract<31:24>(v7365)
  t784 = extract<23:16>(v7365)
  t785 = extract<15:8>(v7365)
  t786 = (v7394 - v7405)
  t787 = ((v7409 == 1) ? 0x1 : 0x0)
  t788 = (v7394 - v7419)
  t789 = extract<63:56>(v7979)
  t790 = extract<55:48>(v7979)
  t791 = extract<47:40>(v7979)
  t792 = extract<39:32>(v7979)
  t793 = extract<31:24>(v7979)
  t794 = extract<23:16>(v7979)
  t795 = extract<15:8>(v7979)
  t796 = extract<63:56>(v8005)
  t797 = extract<55:48>(v8005)
  t798 = extract<47:40>(v8005)
  t799 = extract<39:32>(v8005)
  t800 = extract<31:24>(v8005)
  t801 = extract<23:16>(v8005)
  t802 = extract<15:8>(v8005)
  t803 = extract<63:56>(v8018)
  t804 = extract<55:48>(v8018)
  t805 = extract<47:40>(v8018)
  t806 = extract<39:32>(v8018)
  t807 = extract<31:24>(v8018)
  t808 = extract<23:16>(v8018)
  t809 = extract<15:8>(v8018)
  t810 = extract<63:56>(v8046)
  t811 = extract<55:48>(v8046)
  t812 = extract<47:40>(v8046)
  t813 = extract<39:32>(v8046)
  t814 = extract<31:24>(v8046)
  t815 = extract<23:16>(v8046)
  t816 = extract<15:8>(v8046)
  t817 = extract<63:56>(v8059)
  t818 = extract<55:48>(v8059)
  t819 = extract<47:40>(v8059)
  t820 = extract<39:32>(v8059)
  t821 = extract<31:24>(v8059)
  t822 = extract<23:16>(v8059)
  t823 = extract<15:8>(v8059)
  t824 = extract<63:56>(v8085)
  t825 = extract<55:48>(v8085)
  t826 = extract<47:40>(v8085)
  t827 = extract<39:32>(v8085)
  t828 = extract<31:24>(v8085)
  t829 = extract<23:16>(v8085)
  t830 = extract<15:8>(v8085)
  t831 = extract<63:56>(v8124)
  t832 = extract<55:48>(v8124)
  t833 = extract<47:40>(v8124)
  t834 = extract<39:32>(v8124)
  t835 = extract<31:24>(v8124)
  t836 = extract<23:16>(v8124)
  t837 = extract<15:8>(v8124)
  t838 = extract<63:56>(v8246)
  t839 = extract<55:48>(v8246)
  t840 = extract<47:40>(v8246)
  t841 = extract<39:32>(v8246)
  t842 = extract<31:24>(v8246)
  t843 = extract<23:16>(v8246)
  t844 = extract<15:8>(v8246)
  t845 = extract<63:56>(v8292)
  t846 = extract<55:48>(v8292)
  t847 = extract<47:40>(v8292)
  t848 = extract<39:32>(v8292)
  t849 = extract<31:24>(v8292)
  t850 = extract<23:16>(v8292)
  t851 = extract<15:8>(v8292)
  t852 = extract<63:56>(v8309)
  t853 = extract<55:48>(v8309)
  t854 = extract<47:40>(v8309)
  t855 = extract<39:32>(v8309)
  t856 = extract<31:24>(v8309)
  t857 = extract<23:16>(v8309)
  t858 = extract<15:8>(v8309)
  t859 = extract<31:0>(v7394)
  t860 = extract<63:56>(v7394)
  t861 = extract<55:48>(v7394)
  t862 = extract<47:40>(v7394)
  t863 = extract<39:32>(v7394)
  t864 = extract<31:24>(v7394)
  t865 = extract<23:16>(v7394)
  t866 = extract<15:8>(v7394)
  t867 = extract<31:0>(v8516)
  t868 = extract<31:0>(v8496)
  t869 = extract<63:56>(v9132)
  t870 = extract<55:48>(v9132)
  t871 = extract<47:40>(v9132)
  t872 = extract<39:32>(v9132)
  t873 = extract<31:24>(v8496)
  t874 = extract<23:16>(v8496)
  t875 = extract<15:8>(v8496)
  t876 = extract<31:0>(v9182)
  t877 = extract<31:0>(v10112)
  t878 = extract<31:0>(v10133)
  t879 = (extract<31:0>(v10279) + 0xffffff95)
  t880 = extract<31:24>(v10281)
  t881 = extract<23:16>(v10281)
  t882 = extract<15:8>(v10281)
  t883 = extract<31:0>(v10307)
  t884 = extract<7:0>(v10632)
  t885 = extract<31:0>(v12666)
  t886 = extract<31:0>(v12747)
  t887 = extract<31:0>(v12875)
  t888 = extract<7:0>(v13103)
  t889 = (extract<7:0>(v10112) ^ 0x1)
  t890 = zext<?>(v13574)
  t891 = extract<63:56>(v13576)
  t892 = extract<55:48>(v13576)
  t893 = extract<47:40>(v13576)
  t894 = extract<39:32>(v13576)
  t895 = extract<31:24>(v13575)
  t896 = extract<23:16>(v13575)
  t897 = extract<15:8>(v13575)
  t898 = (v13575 & 0x1)
  t899 = -(v13589)
  t900 = extract<31:0>(v13624)
  t901 = (v13613 & 0x3fff)
  t902 = extract<31:24>(v13764)
  t903 = extract<23:16>(v13764)
  t904 = extract<15:8>(v13764)
  t905 = extract<31:0>(v14618)
  t906 = extract<31:0>(v15462)
  t907 = extract<31:0>(v15483)
  t908 = extract<31:0>(v17781)
  t909 = extract<31:0>(v17855)
  t910 = extract<31:0>(v17876)
  t911 = extract<31:0>(v18032)
  t912 = extract<31:0>(v18067)
  t913 = extract<31:0>(v18525)
  t914 = extract<31:0>(v18565)
  t915 = extract<15:0>(v13764)
  t916 = extract<31:0>(v19059)
  t917 = extract<31:0>(v18956)
  t918 = -(v19182)
  t919 = (v19191 << 0xe)
  t920 = (v19202 + v13764)
  t921 = (v19191 & 0x3fff)
  t922 = extract<15:0>(v19239)
  t923 = (v19182 & 0x3fff)
  t924 = -((((((~(v18950) & ~(v18954)) == 1) ? 0x1 : 0x0) & ((v19304 == 1) ? 0x1 : 0x0)) | (((~(v19291) & ~(v19295)) == 1) ? 0x1 : 0x0)))
  t925 = zext<?>(v19378)
  t926 = (v19379 << 0x1c)
  t927 = (v19210 & 0xfffffff)
  t928 = (v19392 | v19382)
  t929 = extract<31:24>(v19400)
  t930 = extract<23:16>(v19400)
  t931 = extract<15:8>(v19400)
  t932 = (v19421 - v19430)
  t933 = (((v7409 == 1) ? 0x1 : 0x0) | (((~(v19441) & ~(v19445)) == 1) ? 0x1 : 0x0))
  t934 = zext<?>(v19489)
  t935 = extract<63:56>(v20224)
  t936 = extract<55:48>(v20224)
  t937 = extract<47:40>(v20224)
  t938 = extract<39:32>(v20224)
  t939 = extract<31:24>(v20224)
  t940 = extract<23:16>(v20224)
  t941 = extract<15:8>(v20224)
  t942 = extract<63:56>(v20270)
  t943 = extract<55:48>(v20270)
  t944 = extract<47:40>(v20270)
  t945 = extract<39:32>(v20270)
  t946 = extract<31:24>(v20270)
  t947 = extract<23:16>(v20270)
  t948 = extract<15:8>(v20270)
  t949 = extract<63:56>(v21445)
  t950 = extract<55:48>(v21445)
  t951 = extract<47:40>(v21445)
  t952 = extract<39:32>(v21445)
  t953 = extract<15:0>(v19400)
  t954 = zext<?>(v21462)
  t955 = extract<63:56>(v21464)
  t956 = extract<55:48>(v21464)
  t957 = extract<47:40>(v21464)
  t958 = extract<39:32>(v21464)
  t959 = extract<31:24>(v21463)
  t960 = extract<23:16>(v21463)
  t961 = extract<31:0>(v21579)
  t962 = extract<63:56>(v21888)
  t963 = extract<55:48>(v21888)
  t964 = extract<47:40>(v21888)
  t965 = extract<39:32>(v21888)
  t966 = extract<31:24>(v21888)
  t967 = extract<23:16>(v21888)
  t968 = extract<15:8>(v21888)
  t969 = extract<63:56>(v21903)
  t970 = extract<55:48>(v21903)
  t971 = extract<47:40>(v21903)
  t972 = extract<39:32>(v21903)
  t973 = extract<31:24>(v21903)
  t974 = extract<23:16>(v21903)
  t975 = extract<15:8>(v21903)
  t976 = extract<63:56>(v21918)
  t977 = extract<55:48>(v21918)
  t978 = extract<47:40>(v21918)
  t979 = extract<39:32>(v21918)
  t980 = extract<31:24>(v21918)
  t981 = extract<23:16>(v21918)
  t982 = extract<15:8>(v21918)
  t983 = extract<63:56>(v21936)
  t984 = extract<55:48>(v21936)
  t985 = extract<47:40>(v21936)
  t986 = extract<39:32>(v21936)
  t987 = extract<31:24>(v21936)
  t988 = extract<23:16>(v21936)
  t989 = extract<15:8>(v21936)
  t990 = extract<63:56>(v21951)
  t991 = extract<55:48>(v21951)
  t992 = extract<47:40>(v21951)
  t993 = extract<39:32>(v21951)
  t994 = extract<31:24>(v21951)
  t995 = extract<23:16>(v21951)
  t996 = extract<15:8>(v21951)
  t997 = (v22440 - v22447)
  t998 = ((v22455 == 1) ? 0x1 : 0x0)
  t999 = (v22514 - v22521)
  t1000 = extract<31:0>(v22540)
  t1001 = (((v22536 == 1) ? 0x1 : 0x0) & ((v22455 == 1) ? 0x1 : 0x0))
  t1002 = zext<?>(v22603)
  t1003 = extract<63:56>(v22605)
  t1004 = extract<55:48>(v22605)
  t1005 = extract<47:40>(v22605)
  t1006 = extract<39:32>(v22605)
  t1007 = extract<31:24>(v22604)
  t1008 = extract<23:16>(v22604)
  t1009 = extract<15:8>(v22604)
  t1010 = extract<63:56>(v22227)
  t1011 = extract<55:48>(v22227)
  t1012 = extract<47:40>(v22227)
  t1013 = extract<39:32>(v22227)
  t1014 = extract<31:24>(v22227)
  t1015 = extract<23:16>(v22227)
  t1016 = extract<15:8>(v22227)
  t1017 = (v22644 - v22651)
  t1018 = extract<31:0>(v22668)
  t1019 = ((v22666 == 1) ? 0x1 : 0x0)
  t1020 = (v22604 & v22670)
  t1021 = extract<63:56>(v22845)
  t1022 = extract<55:48>(v22845)
  t1023 = extract<47:40>(v22845)
  t1024 = extract<39:32>(v22845)
  t1025 = extract<31:24>(v22844)
  t1026 = extract<23:16>(v22844)
  t1027 = extract<15:8>(v22844)
  t1028 = extract<63:56>(v22867)
  t1029 = extract<55:48>(v22867)
  t1030 = extract<47:40>(v22867)
  t1031 = extract<39:32>(v22867)
  t1032 = extract<31:24>(v22867)
  t1033 = extract<23:16>(v22867)
  t1034 = extract<15:8>(v22867)
  t1035 = extract<63:56>(v22910)
  t1036 = extract<55:48>(v22910)
  t1037 = extract<47:40>(v22910)
  t1038 = extract<39:32>(v22910)
  t1039 = extract<31:24>(v22910)
  t1040 = extract<23:16>(v22910)
  t1041 = extract<15:8>(v22910)
  t1042 = (extract<31:0>(v22929) & concat(v7587, v7588, v7589, v7590))
  t1043 = extract<63:56>(v22932)
  t1044 = extract<55:48>(v22932)
  t1045 = extract<47:40>(v22932)
  t1046 = extract<39:32>(v22932)
  t1047 = extract<31:24>(v22931)
  t1048 = extract<23:16>(v22931)
  t1049 = extract<15:8>(v22931)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013132d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181143963: mov rbp, rsp
    rbp = v2791;

    // 0x18114396d: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x181143975: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x181143994: mov rsi, rcx
    rsi = v2828;

    // 0x1811439d4: mov r8, rdi
    r8 = v2903;

    // 0x1811439f2: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x181143a11: or rdi, r8
    rdi = v2905;

    // 0x181143a14: imul rax, rdi
    rax = v2848;

    // 0x181143a1e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181143a3f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181143a4b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181143a57: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181143a63: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181143a72: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181143a8d: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181143a99: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x181143aa8: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181143aad: mov r11, qword ptr [r12 + 0xc8]
    r11 = v2051;

    // 0x181143aed: mov r8, rcx
    r8 = v2828;

    // 0x181143b00: imul r9, rdi
    r9 = v3216;

    // 0x181143b3c: imul rcx, rdi
    rcx = v3278;

    // 0x181143b73: add rax, rdi
    rax = t1;

    // 0x181143b92: add r11, rdi
    r11 = t2;

    // 0x181143c46: mov r14, qword ptr [rbp - 0x80]
    r14 = v3018;

    // 0x181143c4a: mov rdx, r14
    rdx = v3698;

    // 0x181143c54: sub rdx, rax
    rdx = t3;

    // 0x181143c64: add rsi, rdx
    rsi = t4;

    // 0x181143c71: add rcx, rsi
    rcx = t5;

    // 0x181143c81: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3109;

    // 0x181143c85: sub rdi, rax
    rdi = t6;

    // 0x181143c88: add rdi, rsi
    rdi = t7;

    // 0x181143c95: add rsi, rdi
    rsi = t8;

    // 0x181143c98: mov r10, qword ptr [rbp - 0x18]
    r10 = v2903;

    // 0x181143c9c: mov rdi, r10
    rdi = v3776;

    // 0x181143c9f: imul rdi, rdx
    rdi = v3704;

    // 0x181143cb0: add r8, rdx
    r8 = t9;

    // 0x181143cb3: mov r9, qword ptr [rbp - 0x10]
    r9 = v2935;

    // 0x181143cb7: imul rsi, r9
    rsi = v3768;

    // 0x181143cbb: sub r8, rsi
    r8 = t10;

    // 0x181143cc8: add rdx, r8
    rdx = t11;

    // 0x181143ccb: mov r8, rax
    r8 = v3702;

    // 0x181143cd9: imul rcx, r10
    rcx = v3731;

    // 0x181143ce8: add rsi, r8
    rsi = t12;

    // 0x181143ceb: imul rdx, r10
    rdx = v3817;

    // 0x181143d00: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2813;

    // 0x181143d2a: imul rsi, r9
    rsi = v3900;

    // 0x181143d48: mov rbx, rax
    rbx = v3958;

    // 0x181143d4b: mov rdi, r15
    rdi = v3869;

    // 0x181143d4e: mov r8, qword ptr [rbp - 0x20]
    r8 = v3135;

    // 0x181143d52: sub rdi, r8
    rdi = t13;

    // 0x181143d5f: mov rsi, r14
    rsi = v3698;

    // 0x181143d62: xor rsi, rdx
    rsi = t14;

    // 0x181143d65: imul rsi, rdx
    rsi = t15;

    // 0x181143d69: mov rcx, rsi
    rcx = v3991;

    // 0x181143d6c: shr rcx, 0x3c
    rcx = t16;

    // 0x181143d70: mov r11, rsi
    r11 = v3991;

    // 0x181143d73: shr r11, 0x20
    r11 = t17;

    // 0x181143d77: shr r11, cl
    r11 = t18;

    // 0x181143d7a: imul rdi, r10
    rdi = v3972;

    // 0x181143d7e: add rdi, r8
    rdi = t19;

    // 0x181143d88: xor r11, rsi
    r11 = t20;

    // 0x181143d8b: imul r11, rdx
    r11 = t21;

    // 0x181143d99: mov rsi, r14
    rsi = v3698;

    // 0x181143d9c: xor rsi, rax
    rsi = t22;

    // 0x181143d9f: imul rsi, rax
    rsi = t23;

    // 0x181143da3: mov rcx, rsi
    rcx = v4065;

    // 0x181143da6: shr rcx, 0x3c
    rcx = t24;

    // 0x181143daa: mov rdx, rsi
    rdx = v4065;

    // 0x181143dad: shr rdx, 0x20
    rdx = t25;

    // 0x181143db1: shr rdx, cl
    rdx = t26;

    // 0x181143dbe: mov r8, r14
    r8 = v3698;

    // 0x181143dc1: xor r8, rdi
    r8 = t27;

    // 0x181143dc4: imul r8, rdi
    r8 = t28;

    // 0x181143dc8: mov rcx, r8
    rcx = v4105;

    // 0x181143dcb: shr rcx, 0x3c
    rcx = t29;

    // 0x181143dcf: mov r9, r8
    r9 = v4105;

    // 0x181143dd2: shr r9, 0x20
    r9 = t30;

    // 0x181143dd6: shr r9, cl
    r9 = t31;

    // 0x181143dd9: xor rdx, rsi
    rdx = t32;

    // 0x181143ddc: imul rdx, rax
    rdx = t33;

    // 0x181143de0: xor r9, r8
    r9 = t34;

    // 0x181143de3: imul r9, rdi
    r9 = t35;

    // 0x181143de7: xor r9, rdx
    r9 = t36;

    // 0x181143df4: xor rdi, r9
    rdi = t37;

    // 0x181143e01: mov rsi, r14
    rsi = v3698;

    // 0x181143e04: xor rsi, rax
    rsi = t38;

    // 0x181143e07: imul rsi, rax
    rsi = t39;

    // 0x181143e0b: mov rcx, rsi
    rcx = v4183;

    // 0x181143e0e: shr rcx, 0x3c
    rcx = t40;

    // 0x181143e12: mov r8, rsi
    r8 = v4183;

    // 0x181143e15: shr r8, 0x20
    r8 = t41;

    // 0x181143e19: shr r8, cl
    r8 = t42;

    // 0x181143e1c: xor r8, rsi
    r8 = t43;

    // 0x181143e1f: imul r8, rax
    r8 = t44;

    // 0x181143e23: xor r8, rdx
    r8 = t45;

    // 0x181143e30: xor rcx, r8
    rcx = t46;

    // 0x181143e33: imul rbx, r10
    rbx = v3966;

    // 0x181143e3e: xor r11, rdx
    r11 = t47;

    // 0x181143e52: add rax, r11
    rax = t48;

    // 0x181143e57: or rcx, rdi
    rcx = t49;

    // 0x181143e5a: sete sil
    rsi = t50;

    // 0x181143e68: mov r8, r14
    r8 = v3698;

    // 0x181143e6b: xor r8, rdi
    r8 = t51;

    // 0x181143e6e: imul r8, rdi
    r8 = t52;

    // 0x181143e72: mov rcx, r8
    rcx = v4309;

    // 0x181143e75: shr rcx, 0x3c
    rcx = t53;

    // 0x181143e79: mov r9, r8
    r9 = v4309;

    // 0x181143e7c: shr r9, 0x20
    r9 = t54;

    // 0x181143e80: shr r9, cl
    r9 = t55;

    // 0x181143e83: xor r9, r8
    r9 = t56;

    // 0x181143e86: imul r9, rdi
    r9 = t57;

    // 0x181143e8a: xor r9, rdx
    r9 = t58;

    // 0x181143e9f: sete cl
    rcx = t59;

    // 0x181143ea2: and ecx, esi
    rcx = t60;

    // 0x181143ea8: imul rax, rcx
    rax = t61;

    // 0x181143ed9: mov r10, qword ptr [rbp - 0x68]
    r10 = v3083;

    // 0x181143edd: mov r8, r10
    r8 = v4428;

    // 0x181143ee0: xor r8, rsi
    r8 = t62;

    // 0x181143ee3: imul r8, rsi
    r8 = t63;

    // 0x181143ee7: mov rcx, r8
    rcx = v4439;

    // 0x181143eea: shr rcx, 0x3c
    rcx = t64;

    // 0x181143eee: mov rdi, r8
    rdi = v4439;

    // 0x181143ef1: shr rdi, 0x20
    rdi = t65;

    // 0x181143ef5: shr rdi, cl
    rdi = t66;

    // 0x181143ef8: xor rdi, r8
    rdi = t67;

    // 0x181143efb: imul rdi, rsi
    rdi = t68;

    // 0x181143f09: mov r9, r10
    r9 = v4428;

    // 0x181143f0c: mov rbx, r10
    rbx = v4428;

    // 0x181143f0f: xor r9, r8
    r9 = t69;

    // 0x181143f12: imul r9, r8
    r9 = t70;

    // 0x181143f16: mov rcx, r9
    rcx = v4492;

    // 0x181143f19: shr rcx, 0x3c
    rcx = t71;

    // 0x181143f1d: mov rsi, r9
    rsi = v4492;

    // 0x181143f20: shr rsi, 0x20
    rsi = t72;

    // 0x181143f24: shr rsi, cl
    rsi = t73;

    // 0x181143f27: xor rsi, r9
    rsi = t74;

    // 0x181143f2a: imul rsi, r8
    rsi = t75;

    // 0x181143f2e: xor rdi, rsi
    rdi = t76;

    // 0x181143f3b: xor r10, r9
    r10 = t77;

    // 0x181143f3e: imul r10, r9
    r10 = t78;

    // 0x181143f42: mov rcx, r10
    rcx = v4548;

    // 0x181143f45: shr rcx, 0x3c
    rcx = t79;

    // 0x181143f49: mov r8, r10
    r8 = v4548;

    // 0x181143f4c: shr r8, 0x20
    r8 = t80;

    // 0x181143f50: shr r8, cl
    r8 = t81;

    // 0x181143f5d: xor rcx, rdi
    rcx = t82;

    // 0x181143f60: mov r11, rcx
    r11 = v4579;

    // 0x181143f6a: xor r8, r10
    r8 = t83;

    // 0x181143f6d: imul r8, r9
    r8 = t84;

    // 0x181143f71: xor r8, rsi
    r8 = t85;

    // 0x181143f7e: mov r9, rbx
    r9 = v4483;

    // 0x181143f81: xor r9, rdi
    r9 = t86;

    // 0x181143f84: imul r9, rdi
    r9 = t87;

    // 0x181143f88: mov rcx, r9
    rcx = v4628;

    // 0x181143f8b: shr rcx, 0x3c
    rcx = t88;

    // 0x181143f8f: mov r10, r9
    r10 = v4628;

    // 0x181143f92: shr r10, 0x20
    r10 = t89;

    // 0x181143f96: shr r10, cl
    r10 = t90;

    // 0x181143fa3: xor rcx, r8
    rcx = t91;

    // 0x181143fa6: mov r14, rcx
    r14 = v4659;

    // 0x181143fb0: xor r10, r9
    r10 = t92;

    // 0x181143fb3: imul r10, rdi
    r10 = t93;

    // 0x181143fb7: xor r10, rsi
    r10 = t94;

    // 0x181143fc4: xor rcx, r10
    rcx = t95;

    // 0x181143fc7: mov rdi, rcx
    rdi = v4699;

    // 0x181143fea: sub r8, rax
    r8 = t96;

    // 0x181143fed: imul r8, rcx
    r8 = v4743;

    // 0x181143ff1: mov rcx, r14
    rcx = v4666;

    // 0x181143ff4: or rcx, r11
    rcx = t97;

    // 0x181143ff7: or rcx, rdi
    rcx = t98;

    // 0x181143fff: sete cl
    rcx = t99;

    // 0x181144002: and ecx, edx
    rcx = t100;

    // 0x181144004: mov r9, rcx
    r9 = v4776;

    // 0x181144015: mov rdi, rbx
    rdi = v4483;

    // 0x181144018: xor rdi, rdx
    rdi = t101;

    // 0x18114401b: imul rdi, rdx
    rdi = t102;

    // 0x18114401f: mov rcx, rdi
    rcx = v4807;

    // 0x181144022: shr rcx, 0x3c
    rcx = t103;

    // 0x181144026: mov r10, rdi
    r10 = v4807;

    // 0x181144029: shr r10, 0x20
    r10 = t104;

    // 0x18114402d: shr r10, cl
    r10 = t105;

    // 0x181144030: xor r10, rdi
    r10 = t106;

    // 0x181144033: imul r10, rdx
    r10 = t107;

    // 0x181144037: xor r10, rsi
    r10 = t108;

    // 0x181144041: add r8, rax
    r8 = t109;

    // 0x181144044: mov rax, r10
    rax = v4847;

    // 0x181144047: sub rax, r8
    rax = t110;

    // 0x181144054: add r10, rax
    r10 = t111;

    // 0x181144057: imul r10, r9
    r10 = t112;

    // 0x181144065: mov rsi, r15
    rsi = v3869;

    // 0x181144068: xor rsi, rax
    rsi = v4897;

    // 0x18114406f: mov rcx, rsi
    rcx = v4908;

    // 0x181144076: mov rdx, rsi
    rdx = v4908;

    // 0x181144080: add r10, r8
    r10 = t113;

    // 0x181144094: mov r8, r15
    r8 = v3869;

    // 0x181144097: mov rbx, r15
    rbx = v3869;

    // 0x18114409a: xor r8, rsi
    r8 = v4956;

    // 0x1811440a1: mov rcx, r8
    rcx = v4969;

    // 0x1811440a8: mov rax, r8
    rax = v4969;

    // 0x1811440c9: mov r9, qword ptr [rbp - 0x10]
    r9 = v2935;

    // 0x1811440d0: mov r15, r10
    r15 = v4937;

    // 0x1811440d3: neg r15
    r15 = t114;

    // 0x1811440e4: sub r13, r10
    r13 = t115;

    // 0x1811440ee: imul r13, rcx
    r13 = v5067;

    // 0x181144108: mov r11, rsi
    r11 = v5116;

    // 0x18114411c: mov rsi, rbx
    rsi = v4960;

    // 0x18114411f: xor rsi, rdx
    rsi = v5131;

    // 0x181144126: mov rcx, rsi
    rcx = v5142;

    // 0x18114412d: mov r8, rsi
    r8 = v5142;

    // 0x18114414e: sete r14b
    r14 = t116;

    // 0x181144160: mov rsi, rbx
    rsi = v4960;

    // 0x181144163: xor rsi, rdx
    rsi = v5205;

    // 0x18114416a: mov rcx, rsi
    rcx = v5216;

    // 0x181144171: mov r8, rsi
    r8 = v5216;

    // 0x1811441ac: mov r8, rbx
    r8 = v4960;

    // 0x1811441af: xor r8, rsi
    r8 = v5298;

    // 0x1811441b6: mov rcx, r8
    rcx = v5309;

    // 0x1811441bd: mov r9, r8
    r9 = v5309;

    // 0x1811441eb: mov r14, r15
    r14 = v5046;

    // 0x1811441f2: sub r14, r13
    r14 = t117;

    // 0x1811441f5: add rdi, r14
    rdi = t118;

    // 0x1811441fc: sub r15, r13
    r15 = t119;

    // 0x1811441ff: sub r15, rdi
    r15 = v5419;

    // 0x18114420c: add r9, r15
    r9 = t120;

    // 0x181144219: mov r15, rbx
    r15 = v4960;

    // 0x18114421c: xor r15, r11
    r15 = v5445;

    // 0x181144223: mov rcx, r15
    rcx = v5456;

    // 0x18114422a: mov rdx, r15
    rdx = v5456;

    // 0x18114423e: mov rax, rbx
    rax = v4960;

    // 0x181144241: xor rax, r8
    rax = v5485;

    // 0x181144248: mov rcx, rax
    rcx = v5496;

    // 0x18114424f: mov rsi, rax
    rsi = v5496;

    // 0x181144267: mov rax, qword ptr [rbp - 0x30]
    rax = v2815;

    // 0x18114426b: mov r13, qword ptr [rbp - 0x18]
    r13 = v2903;

    // 0x181144279: imul r9, rax
    r9 = v5437;

    // 0x18114429b: mov rdx, rbx
    rdx = v4960;

    // 0x18114429e: xor rdx, rax
    rdx = v5594;

    // 0x1811442a5: mov rcx, rdx
    rcx = v5605;

    // 0x1811442ac: mov r11, rdx
    r11 = v5605;

    // 0x1811442d2: mov rax, rcx
    rax = v5669;

    // 0x1811442e6: mov rdx, rbx
    rdx = v4960;

    // 0x1811442ed: xor rdx, r15
    rdx = v5684;

    // 0x1811442f4: mov rcx, rdx
    rcx = v5706;

    // 0x1811442fb: mov r11, rdx
    r11 = v5706;

    // 0x181144334: xor rbx, rax
    rbx = v5788;

    // 0x18114433b: mov rcx, rbx
    rcx = v5797;

    // 0x181144342: mov r11, rbx
    r11 = v5797;

    // 0x181144356: add r11, r14
    r11 = t121;

    // 0x181144359: sub r11, r9
    r11 = t122;

    // 0x18114435c: sub r11, rdi
    r11 = v5852;

    // 0x181144369: add rax, r11
    rax = t123;

    // 0x18114436c: add r10, qword ptr [rbp - 0x40]
    r10 = t124;

    // 0x181144370: add r10, qword ptr [rbp - 0x28]
    r10 = t125;

    // 0x181144374: add r10, rdi
    r10 = v5886;

    // 0x181144377: add r10, r9
    r10 = t126;

    // 0x181144384: add rsi, r10
    rsi = t127;

    // 0x181144395: add rsi, rax
    rsi = v5912;

    // 0x181144398: mov r13, rsi
    r13 = v5944;

    // 0x1811443ac: mov r14, qword ptr [rbp - 0x100]
    r14 = v3044;

    // 0x1811443b6: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3165;

    // 0x1811443bd: or rsi, r10
    rsi = v5976;

    // 0x1811443c3: mov r11, qword ptr [rbp - 0x108]
    r11 = v3031;

    // 0x1811443ca: mov rdi, r11
    rdi = v5993;

    // 0x1811443d0: mov rax, qword ptr [rbp - 0xd8]
    rax = v3929;

    // 0x1811443d7: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4024;

    // 0x1811443de: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4239;

    // 0x1811443ed: mov rax, qword ptr [rbp - 0x10]
    rax = v2935;

    // 0x1811443f4: mov r15, qword ptr [rbp - 0x18]
    r15 = v2903;

    // 0x18114440c: mov r8, qword ptr [rbp - 0x90]
    r8 = v5669;

    // 0x18114441a: mov r12, qword ptr [rbp - 0x98]
    r12 = v5116;

    // 0x181144424: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4699;

    // 0x18114442b: or rdx, qword ptr [rbp - 0xb8]
    rdx = t128;

    // 0x18114443e: or rdx, qword ptr [rbp - 0xc0]
    rdx = t129;

    // 0x181144445: setne dl
    rdx = t130;

    // 0x181144448: or dl, bl
    rdx = t130;

    // 0x18114444a: and dl, al
    rdx = t131;

    // 0x18114444c: movzx eax, dl
    rax = t132;

    // 0x18114444f: or rax, r9
    rax = t133;

    // 0x181144452: or rax, r8
    rax = v6141;

    // 0x181144455: or rax, r12
    rax = v6148;

    // 0x181144458: imul rdi, rax
    rdi = t134;

    // 0x18114445c: mul r14
    rax = t135;
    rdx = t136;

    // 0x18114445f: add rdx, rdi
    rdx = t137;

    // 0x181144462: add rax, rsi
    rax = t138;

    // 0x181144465: adc rdx, r11
    rdx = t139;

    // 0x181144468: mov r9, qword ptr [rbp - 0x50]
    r9 = v2673;

    // 0x181144477: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3057;

    // 0x18114447e: mov r8, qword ptr [rbp - 0x38]
    r8 = v3109;

    // 0x181144482: sub rdi, r8
    rdi = t140;

    // 0x181144490: mov rax, qword ptr [rbp - 0x48]
    rax = v2978;

    // 0x181144494: or rax, rdx
    rax = v6244;

    // 0x181144497: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5368;

    // 0x18114449e: or rax, r13
    rax = v6271;

    // 0x1811444a5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5558;

    // 0x1811444a9: or rdx, rcx
    rdx = v6291;

    // 0x1811444ac: or rdx, rax
    rdx = v6293;

    // 0x1811444af: mov rsi, rdi
    rsi = v6234;

    // 0x1811444b2: imul rsi, rdx
    rsi = v6307;

    // 0x1811444b6: add rsi, r8
    rsi = t141;

    // 0x1811444c7: mov rax, qword ptr [rbp - 0x40]
    rax = v2948;

    // 0x1811444ce: add r9, qword ptr [rbp - 0xf0]
    r9 = t142;

    // 0x1811444d5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4371;

    // 0x1811444d9: imul r9, rsi
    r9 = t143;

    // 0x1811444dd: mov rcx, r10
    rcx = v5976;

    // 0x1811444e0: sub rcx, r9
    rcx = t144;

    // 0x1811444ed: add rbx, rcx
    rbx = t145;

    // 0x1811444f0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3178;

    // 0x181144511: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3347;

    // 0x181144518: add rcx, r14
    rcx = t146;

    // 0x18114451b: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4728;

    // 0x181144522: or r11, qword ptr [rbp - 0x78]
    r11 = t147;

    // 0x181144526: imul rbx, r11
    rbx = t148;

    // 0x181144534: imul rdi, r11
    rdi = t149;

    // 0x18114453c: imul rax, r11
    rax = t150;

    // 0x18114454e: imul r10, rsi
    r10 = t151;

    // 0x18114455c: add rax, r10
    rax = t152;

    // 0x18114455f: imul rax, r11
    rax = t153;

    // 0x181144563: mov r8, rax
    r8 = v6471;

    // 0x18114456a: or r11, rsi
    r11 = t154;

    // 0x18114456d: mov r15, r11
    r15 = v6488;

    // 0x181144570: imul r15, rcx
    r15 = t155;

    // 0x181144574: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3332;

    // 0x18114457b: sub rsi, r15
    rsi = t156;

    // 0x18114457e: add r14, qword ptr [rbp - 0x58]
    r14 = v6398;

    // 0x181144582: add r14, rsi
    r14 = t157;

    // 0x18114458f: mov rax, qword ptr [rbp - 0x88]
    rax = v2813;

    // 0x18114459a: sub rcx, r15
    rcx = t158;

    // 0x18114459d: add r15, r12
    r15 = t159;

    // 0x1811445a0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5075;

    // 0x1811445a4: imul r14, rsi
    r14 = v6519;

    // 0x1811445a8: sub rcx, r14
    rcx = t160;

    // 0x1811445ab: add r15, r14
    r15 = t161;

    // 0x1811445b8: add r12, r15
    r12 = t162;

    // 0x1811445bb: sub r10, r8
    r10 = t163;

    // 0x1811445c8: add r14, r10
    r14 = t164;

    // 0x1811445cb: imul r14, rsi
    r14 = v6593;

    // 0x1811445cf: sub r10, r14
    r10 = t165;

    // 0x1811445dc: add r15, r10
    r15 = t166;

    // 0x1811445e3: or r13, qword ptr [rbp - 0x20]
    r13 = v5558;

    // 0x1811445e7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5922;

    // 0x1811445eb: or r13, rsi
    r13 = v6627;

    // 0x1811445ee: imul rcx, r13
    rcx = v6557;

    // 0x1811445f2: add r12, rcx
    r12 = t167;

    // 0x1811445f5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x1811445fd: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3259;

    // 0x181144604: add rcx, qword ptr [rbp - 0x68]
    rcx = t168;

    // 0x181144608: sub rcx, rax
    rcx = t169;

    // 0x18114460b: mov r8, rax
    r8 = v6529;

    // 0x18114460e: imul rcx, rdx
    rcx = v6678;

    // 0x181144612: add rcx, qword ptr [rbp - 0x128]
    rcx = t170;

    // 0x181144620: mov rdx, qword ptr [rbp - 0x180]
    rdx = v2873;

    // 0x181144627: or rdx, qword ptr [rbp - 0x18]
    rdx = v6244;

    // 0x18114462b: mov rax, qword ptr [rbp - 0x168]
    rax = v3096;

    // 0x181144632: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3827;

    // 0x181144639: sub rax, rcx
    rax = v6720;

    // 0x18114463c: or rdx, rsi
    rdx = v6634;

    // 0x181144643: mov r12, rdx
    r12 = v6732;

    // 0x181144646: add rax, rcx
    rax = v6722;

    // 0x181144668: mov rax, qword ptr [rbp - 0x158]
    rax = v3383;

    // 0x18114466f: add rax, rdx
    rax = t171;

    // 0x181144672: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3368;

    // 0x18114467c: imul r11, rax
    r11 = t172;

    // 0x181144680: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3018;

    // 0x181144684: sub rdx, r11
    rdx = t173;

    // 0x181144687: add rcx, rdx
    rcx = t174;

    // 0x18114468a: imul rcx, qword ptr [rbp - 0x60]
    rcx = v6806;

    // 0x18114468f: sub rax, rcx
    rax = t175;

    // 0x181144692: sub rax, r11
    rax = t176;

    // 0x181144695: imul rax, r13
    rax = v6826;

    // 0x181144699: mov rdx, rax
    rdx = v6834;

    // 0x18114469c: add r11, rsi
    r11 = t177;

    // 0x18114469f: add r11, rcx
    r11 = t178;

    // 0x1811446ac: add rax, r11
    rax = t179;

    // 0x1811446af: add rax, rdx
    rax = t180;

    // 0x1811446b2: mov r13, rdi
    r13 = v6655;

    // 0x1811446bc: mov rax, qword ptr [rbp - 0x170]
    rax = v3122;

    // 0x1811446c3: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3844;

    // 0x1811446ca: sub rax, rcx
    rax = v6887;

    // 0x1811446d1: add rax, rcx
    rax = v6889;

    // 0x1811446db: mov r11, qword ptr [rbp - 0x178]
    r11 = v3148;

    // 0x1811446e2: mov rax, qword ptr [rbp - 0x138]
    rax = v3673;

    // 0x1811446e9: sub r11, rax
    r11 = v6922;

    // 0x1811446ec: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6273;

    // 0x1811446f4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4960;

    // 0x1811446f8: sub rcx, rax
    rcx = v6940;

    // 0x1811446fb: add rax, rdx
    rax = v6936;

    // 0x1811446fe: sub rcx, rdx
    rcx = v6942;

    // 0x181144701: sub r11, rdx
    r11 = v6926;

    // 0x181144704: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5558;

    // 0x18114470c: add rax, rcx
    rax = v6976;

    // 0x18114470f: sub r11, rcx
    r11 = v6966;

    // 0x181144712: mov r8, qword ptr [rbp - 0x28]
    r8 = v5922;

    // 0x18114471a: add r11, rax
    r11 = v6980;

    // 0x181144724: mov r11, qword ptr [rbp - 0x40]
    r11 = v2948;

    // 0x181144728: mov rax, r11
    rax = v7021;

    // 0x18114472b: sub rax, r9
    rax = t181;

    // 0x18114472e: sub rax, rbx
    rax = t182;

    // 0x18114473b: add rdx, rax
    rdx = t183;

    // 0x18114473e: add rbx, r9
    rbx = t184;

    // 0x18114474b: add rax, rbx
    rax = t185;

    // 0x18114474e: imul rdx, rsi
    rdx = v7043;

    // 0x181144752: mov rcx, rsi
    rcx = v6974;

    // 0x181144755: add rax, rdx
    rax = t186;

    // 0x181144769: add rax, qword ptr [rbp - 0x38]
    rax = t187;

    // 0x18114477e: mov rdx, r11
    rdx = v7021;

    // 0x181144784: add rax, qword ptr [rbp - 0x10]
    rax = t188;

    // 0x181144799: add rax, qword ptr [rbp - 0xe8]
    rax = t189;

    // 0x1811447a0: imul rax, qword ptr [rbp - 0x78]
    rax = t190;

    // 0x1811447a5: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3070;

    // 0x1811447af: mov rsi, rdx
    rsi = v7162;

    // 0x1811447bf: add rdx, rax
    rdx = t191;

    // 0x1811447d4: mov r12, r13
    r12 = v6874;

    // 0x1811447e1: imul rax, qword ptr [rbp - 0x70]
    rax = t192;

    // 0x1811447e6: sub r10, r15
    r10 = v6605;

    // 0x1811447f3: add rdx, r10
    rdx = t193;

    // 0x1811447f6: imul rdx, rcx
    rdx = v7230;

    // 0x1811447fa: sub r10, rdx
    r10 = t194;

    // 0x181144807: add rsi, r10
    rsi = t195;

    // 0x18114480e: add rax, rdi
    rax = t196;

    // 0x181144811: add rax, qword ptr [rbp - 0x30]
    rax = t197;

    // 0x181144815: add rax, r14
    rax = t198;

    // 0x181144818: add rax, r15
    rax = v7280;

    // 0x18114481b: add rax, rdx
    rax = t199;

    // 0x18114481e: add rax, rsi
    rax = v7296;

    // 0x18114482b: add rcx, rax
    rcx = t200;

    // 0x18114482e: add rcx, qword ptr [rbp - 0xa8]
    rcx = t201;

    // 0x18114483c: pop rbp
    rbp = v2057;

    // 0x1815eaad5: mov rbp, rsp
    rbp = v7343;

    // 0x1815eaad8: sub rsp, 0x3d0
    rsp = 0x7fff001fea60;

    // 0x1815eaadf: mov r9, qword ptr [r12 + 0x80]
    r9 = v6692;

    // 0x1815eaae7: mov r8, qword ptr [r12 + 0x170]
    r8 = v7002;

    // 0x1815eaafd: imul rcx, r9
    rcx = t202;

    // 0x1815eab16: mov r13, qword ptr [r12 + 0x198]
    r13 = v7075;

    // 0x1815eab28: xor rdx, r13
    rdx = t203;

    // 0x1815eab4c: seta r10b
    r10 = t204;

    // 0x1815eab68: imul rsi, r9
    rsi = t205;

    // 0x1815eab6c: add rsi, rbp
    rsi = t206;

    // 0x1815eab6f: add rsi, -0x3d0
    rsi = t207;

    // 0x1815eab76: add rdi, rsi
    rdi = v7458;

    // 0x1815eab79: sub rdi, rdx
    rdi = t208;

    // 0x1815eab86: add rsi, rdi
    rsi = t209;

    // 0x1815eab89: add rax, rcx
    rax = v7373;

    // 0x1815eab8c: add rax, rdx
    rax = t210;

    // 0x1815eaba0: mov r11, r8
    r11 = v7367;

    // 0x1815eabb4: mov rdi, rcx
    rdi = v7517;

    // 0x1815eabb7: mov r8, rcx
    r8 = v7517;

    // 0x1815eabba: xor rdi, rdx
    rdi = v7534;

    // 0x1815eabc1: mov rcx, rdi
    rcx = v7547;

    // 0x1815eabc8: mov r14, rdi
    r14 = v7547;

    // 0x1815eabd2: imul rsi, r10
    rsi = t211;

    // 0x1815eabd6: mov r15, r10
    r15 = v7436;

    // 0x1815eabe0: add rax, rsi
    rax = t212;

    // 0x1815eabf4: mov rsi, r8
    rsi = v7538;

    // 0x1815eabf7: xor r8, rdi
    r8 = v7612;

    // 0x1815eabfe: mov rcx, r8
    rcx = v7623;

    // 0x1815eac05: mov rdx, r8
    rdx = v7623;

    // 0x1815eac19: mov r10, rsi
    r10 = v7614;

    // 0x1815eac1c: mov rbx, rsi
    rbx = v7614;

    // 0x1815eac1f: xor r10, r9
    r10 = v7652;

    // 0x1815eac26: mov rcx, r10
    rcx = v7665;

    // 0x1815eac2d: mov rsi, r10
    rsi = v7665;

    // 0x1815eac4f: mov r8, rbx
    r8 = v7656;

    // 0x1815eac59: xor r8, rdi
    r8 = v7716;

    // 0x1815eac60: mov rcx, r8
    rcx = v7738;

    // 0x1815eac67: mov r9, r8
    r9 = v7738;

    // 0x1815eacfd: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1815ead15: mov rcx, qword ptr [r12]
    rcx = v5952;

    // 0x1815ead2c: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6313;

    // 0x1815ead38: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6647;

    // 0x1815ead53: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1815ead5b: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v6866;

    // 0x1815ead6a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1815ead79: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6903;

    // 0x1815ead88: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1815eadb5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1815eae03: xor rax, r13
    rax = t213;

    // 0x1815eae29: add rcx, rsi
    rcx = v8180;

    // 0x1815eae2c: sub rcx, rax
    rcx = t214;

    // 0x1815eae39: add rdx, rcx
    rdx = t215;

    // 0x1815eae3c: mov r8, rdx
    r8 = v8234;

    // 0x1815eae49: add rcx, rax
    rcx = t216;

    // 0x1815eae4c: mov rsi, rcx
    rsi = v8246;

    // 0x1815eae69: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x1815eae6e: imul r8, r15
    r8 = t217;

    // 0x1815eae79: lea rcx, [rsi + rdi]
    rcx = t218;

    // 0x1815eae7d: add rcx, rbx
    rcx = v8307;

    // 0x1815eaec5: mov r11, rdi
    r11 = v8435;

    // 0x1815eaed9: mov rsi, r10
    rsi = v8267;

    // 0x1815eaedc: mov r10, r9
    r10 = v8150;

    // 0x1815eaee3: mov rdi, rcx
    rdi = v8472;

    // 0x1815eaeed: mov eax, r13d
    rax = t219;

    // 0x1815eaef0: mov r8, r13
    r8 = v7394;

    // 0x1815eaefa: xor al, 0x3a
    rax = t220;

    // 0x1815eaefc: add al, 0xa4
    rax = t221;

    // 0x1815eaf01: mov r13d, eax
    r13 = t222;

    // 0x1815eaf04: sub r13b, r11b
    r13 = t223;

    // 0x1815eaf1c: mov r11, rsi
    r11 = v8466;

    // 0x1815eafa0: mov rsi, rdx
    rsi = v8791;

    // 0x1815eafa3: xor rsi, r9
    rsi = v8798;

    // 0x1815eafaa: mov rcx, rsi
    rcx = v8809;

    // 0x1815eafb1: mov rdi, rsi
    rdi = v8809;

    // 0x1815eafc8: mov rbx, rdx
    rbx = v8791;

    // 0x1815eafcb: xor rbx, r10
    rbx = v8845;

    // 0x1815eafd2: mov rcx, rbx
    rcx = v8856;

    // 0x1815eafd9: mov rsi, rbx
    rsi = v8856;

    // 0x1815eaffb: mov r10, rdx
    r10 = v8791;

    // 0x1815eaffe: xor r10, r9
    r10 = v8907;

    // 0x1815eb005: mov rcx, r10
    rcx = v8918;

    // 0x1815eb00c: mov rbx, r10
    rbx = v8918;

    // 0x1815eb047: xor rdx, r9
    rdx = v8990;

    // 0x1815eb04e: mov rcx, rdx
    rcx = v8999;

    // 0x1815eb055: mov r10, rdx
    r10 = v8999;

    // 0x1815eb09f: mov eax, r8d
    rax = t224;

    // 0x1815eb0a2: xor al, 0xa
    rax = t225;

    // 0x1815eb0a8: mov r8, qword ptr [rbp - 0x88]
    r8 = v8435;

    // 0x1815eb0af: sub al, r8b
    rax = t225;

    // 0x1815eb0b2: sub al, cl
    rax = t225;

    // 0x1815eb0b4: add al, 0x95
    rax = t226;

    // 0x1815eb0bc: mul dl
    rax = t227;

    // 0x1815eb0be: mov r10d, eax
    r10 = t228;

    // 0x1815eb0c1: mov rsi, r11
    rsi = v8570;

    // 0x1815eb0c8: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8468;

    // 0x1815eb0cc: mov rax, rbx
    rax = v9198;

    // 0x1815eb0e7: sub r13b, cl
    r13 = t223;

    // 0x1815eb0fe: sub r13b, r10b
    r13 = t223;

    // 0x1815eb105: mov r11, r15
    r11 = v8353;

    // 0x1815eb108: mov rcx, r15
    rcx = v8353;

    // 0x1815eb13c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8570;

    // 0x1815eb16c: mov rsi, rdx
    rsi = v9458;

    // 0x1815eb192: mov rcx, r8
    rcx = v9386;

    // 0x1815eb195: mov r11, r8
    r11 = v9386;

    // 0x1815eb19c: mov r13, rbx
    r13 = v9198;

    // 0x1815eb19f: mov r9, rbx
    r9 = v9198;

    // 0x1815eb1f9: mov rax, r13
    rax = v9533;

    // 0x1815eb210: mov r8, rax
    r8 = v9695;

    // 0x1815eb22e: mov r13, rax
    r13 = v9745;

    // 0x1815eb231: xor r13, r9
    r13 = v9752;

    // 0x1815eb238: mov rcx, r13
    rcx = v9763;

    // 0x1815eb23f: mov r15, r13
    r15 = v9763;

    // 0x1815eb256: mov rdi, rax
    rdi = v9745;

    // 0x1815eb259: xor rdi, rsi
    rdi = v9799;

    // 0x1815eb260: mov rcx, rdi
    rcx = v9810;

    // 0x1815eb267: mov r13, rdi
    r13 = v9810;

    // 0x1815eb289: mov rdi, rax
    rdi = v9745;

    // 0x1815eb28c: xor rdi, rsi
    rdi = v9861;

    // 0x1815eb293: mov rcx, rdi
    rcx = v9872;

    // 0x1815eb29a: mov r9, rdi
    r9 = v9872;

    // 0x1815eb2d5: xor rax, rdi
    rax = v9944;

    // 0x1815eb2dc: mov rcx, rax
    rcx = v9953;

    // 0x1815eb2e3: mov r9, rax
    r9 = v9953;

    // 0x1815eb30e: mov rcx, r8
    rcx = v9718;

    // 0x1815eb31a: mov rdi, r8
    rdi = v9718;

    // 0x1815eb336: mov r9, r8
    r9 = v9718;

    // 0x1815eb346: mov r15, qword ptr [rbp - 0x90]
    r15 = v7394;

    // 0x1815eb34d: mov eax, r15d
    rax = t229;

    // 0x1815eb356: xor al, dl
    rax = t230;

    // 0x1815eb358: and al, r13b
    rax = t231;

    // 0x1815eb35b: xor al, dl
    rax = t231;

    // 0x1815eb35d: xor r15b, 1
    r15 = t232;

    // 0x1815eb365: mov edx, eax
    rdx = t233;

    // 0x1815eb367: xor dl, r15b
    rdx = t234;

    // 0x1815eb36a: and dl, r9b
    rdx = t235;

    // 0x1815eb36d: mov r15, r9
    r15 = v10091;

    // 0x1815eb377: xor dl, al
    rdx = t235;

    // 0x1815eb3a5: mov dl, byte ptr [rbp - 0x10]
    rdx = t236;

    // 0x1815eb3a8: sub dl, r10b
    rdx = t236;

    // 0x1815eb3af: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9134;

    // 0x1815eb3b3: add ecx, -0x6b
    rcx = t237;

    // 0x1815eb3b9: sub cl, r10b
    rcx = t238;

    // 0x1815eb3c0: sub cl, al
    rcx = t238;

    // 0x1815eb3c2: mov eax, ecx
    rax = t239;

    // 0x1815eb3c4: mul r8b
    rax = t240;

    // 0x1815eb3c7: add al, dl
    rax = t241;

    // 0x1815eb3e7: mov rax, rsi
    rax = v10350;

    // 0x1815eb3ea: xor rax, r10
    rax = v10357;

    // 0x1815eb3f1: mov rcx, rax
    rcx = v10368;

    // 0x1815eb3f8: mov r9, rax
    r9 = v10368;

    // 0x1815eb40f: mov r8, rsi
    r8 = v10350;

    // 0x1815eb412: xor r8, rdx
    r8 = v10404;

    // 0x1815eb419: mov rcx, r8
    rcx = v10415;

    // 0x1815eb420: mov rax, r8
    rax = v10415;

    // 0x1815eb442: mov rdx, rsi
    rdx = v10350;

    // 0x1815eb445: xor rdx, r10
    rdx = v10466;

    // 0x1815eb44c: mov rcx, rdx
    rcx = v10477;

    // 0x1815eb453: mov r8, rdx
    r8 = v10477;

    // 0x1815eb48e: xor rsi, rdx
    rsi = v10549;

    // 0x1815eb495: mov rcx, rsi
    rcx = v10558;

    // 0x1815eb49c: mov r8, rsi
    r8 = v10558;

    // 0x1815eb4cc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7394;

    // 0x1815eb4d3: xor dl, cl
    rdx = v10630;

    // 0x1815eb4e1: xor sil, byte ptr [rbp - 0x20]
    rsi = t242;

    // 0x1815eb51d: mov al, byte ptr [rbp - 0xe8]
    rax = t243;

    // 0x1815eb523: sub al, byte ptr [rbp - 1]
    rax = t243;

    // 0x1815eb52a: sub al, cl
    rax = t243;

    // 0x1815eb53b: mov r13, qword ptr [rbp - 0x58]
    r13 = v8353;

    // 0x1815eb53f: mov rax, r13
    rax = v10827;

    // 0x1815eb54d: mov rax, r11
    rax = v9524;

    // 0x1815eb559: mov r12, qword ptr [rbp - 0x50]
    r12 = v8468;

    // 0x1815eb55d: mov rcx, r12
    rcx = v10867;

    // 0x1815eb58e: mov rsi, r13
    rsi = v10827;

    // 0x1815eb591: mov r15, r13
    r15 = v10827;

    // 0x1815eb59c: mov r9, r11
    r9 = v9524;

    // 0x1815eb5a3: mov rsi, r12
    rsi = v10867;

    // 0x1815eb5a6: mov r13, r12
    r13 = v10867;

    // 0x1815eb5d4: mov rdx, r12
    rdx = v10867;

    // 0x1815eb5db: mov rdi, r11
    rdi = v9524;

    // 0x1815eb61a: mov rdi, r15
    rdi = v10946;

    // 0x1815eb68f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9677;

    // 0x1815eb6a1: mov r15, rcx
    r15 = v11338;

    // 0x1815eb6bb: mov r10, rsi
    r10 = v11386;

    // 0x1815eb6be: xor r10, r9
    r10 = v11393;

    // 0x1815eb6c5: mov rcx, r10
    rcx = v11404;

    // 0x1815eb6cc: mov r8, r10
    r8 = v11404;

    // 0x1815eb6e0: mov r14, rsi
    r14 = v11386;

    // 0x1815eb6e3: xor r14, rbx
    r14 = v11433;

    // 0x1815eb6ea: mov rcx, r14
    rcx = v11444;

    // 0x1815eb6f1: mov rdi, r14
    rdi = v11444;

    // 0x1815eb723: mov r10, rsi
    r10 = v11386;

    // 0x1815eb726: xor r10, r8
    r10 = v11511;

    // 0x1815eb72d: mov rcx, r10
    rcx = v11522;

    // 0x1815eb734: mov rbx, r10
    rbx = v11522;

    // 0x1815eb762: xor rsi, r9
    rsi = v11585;

    // 0x1815eb769: mov rcx, rsi
    rcx = v11594;

    // 0x1815eb770: mov r10, rsi
    r10 = v11594;

    // 0x1815eb7d9: mov rcx, r11
    rcx = v9524;

    // 0x1815eb7e0: mov rax, r13
    rax = v10977;

    // 0x1815eb7f9: mov r9, qword ptr [rbp - 0x58]
    r9 = v8353;

    // 0x1815eb7fd: mov rdx, r9
    rdx = v11833;

    // 0x1815eb827: mov rdi, r13
    rdi = v10977;

    // 0x1815eb82a: mov r12, r13
    r12 = v10977;

    // 0x1815eb831: mov r8, r9
    r8 = v11833;

    // 0x1815eb83c: mov r14, r11
    r14 = v9524;

    // 0x1815eb855: mov rsi, r11
    rsi = v9524;

    // 0x1815eb86d: mov r8, rdi
    r8 = v12012;

    // 0x1815eb881: mov r15, rcx
    r15 = v12042;

    // 0x1815eb88f: mov rcx, r9
    rcx = v11833;

    // 0x1815eb892: mov r13, r9
    r13 = v11833;

    // 0x1815eb8a0: mov r9, qword ptr [rbp - 0xf0]
    r9 = v8137;

    // 0x1815eb8a7: mov rcx, r9
    rcx = v12093;

    // 0x1815eb8fa: mov r10, r12
    r10 = v11897;

    // 0x1815eb913: mov r9, rdx
    r9 = v12248;

    // 0x1815eb916: xor r9, r8
    r9 = v12255;

    // 0x1815eb91d: mov rcx, r9
    rcx = v12266;

    // 0x1815eb924: mov rsi, r9
    rsi = v12266;

    // 0x1815eb931: mov r12, r10
    r12 = v12295;

    // 0x1815eb945: mov r9, rdx
    r9 = v12248;

    // 0x1815eb948: xor r9, r8
    r9 = v12315;

    // 0x1815eb94f: mov rcx, r9
    rcx = v12326;

    // 0x1815eb956: mov r10, r9
    r10 = v12326;

    // 0x1815eb974: mov r11, rdx
    r11 = v12248;

    // 0x1815eb977: xor r11, r9
    r11 = v12373;

    // 0x1815eb97e: mov rcx, r11
    rcx = v12384;

    // 0x1815eb985: mov r8, r11
    r8 = v12384;

    // 0x1815eb9b0: xor rdx, r9
    rdx = v12440;

    // 0x1815eb9b7: mov rcx, rdx
    rcx = v12449;

    // 0x1815eb9be: mov r10, rdx
    r10 = v12449;

    // 0x1815eb9c5: shr r10, cl
    r10 = v12464;

    // 0x1815eb9f4: mov rsi, r12
    rsi = v12302;

    // 0x1815eba26: mov r9, r12
    r9 = v12302;

    // 0x1815eba3b: mov r10b, byte ptr [rbp - 0x10]
    r10 = t244;

    // 0x1815eba3f: mov edx, r10d
    rdx = t245;

    // 0x1815eba42: mov r13, qword ptr [rbp - 0x108]
    r13 = v11133;

    // 0x1815eba49: sub dl, r13b
    rdx = t246;

    // 0x1815eba54: mov r8d, dword ptr [rbp - 0x80]
    r8 = t237;

    // 0x1815eba58: mov eax, r8d
    rax = t237;

    // 0x1815eba5b: sub al, r13b
    rax = t247;

    // 0x1815eba5e: sub al, r11b
    rax = t247;

    // 0x1815eba61: mul byte ptr [rbp - 1]
    rax = t248;

    // 0x1815eba67: add al, r11b
    rax = t249;

    // 0x1815eba6a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7394;

    // 0x1815eba77: xor dl, dil
    rdx = v12729;

    // 0x1815eba7a: and dl, bl
    rdx = t250;

    // 0x1815eba7c: xor dl, dil
    rdx = t250;

    // 0x1815eba7f: mov edi, edx
    rdi = t251;

    // 0x1815eba81: xor dil, byte ptr [rbp - 0x20]
    rdi = t252;

    // 0x1815eba85: and dil, r9b
    rdi = t253;

    // 0x1815eba88: xor dil, dl
    rdi = t253;

    // 0x1815ebab4: mov esi, r10d
    rsi = t254;

    // 0x1815ebab7: sub sil, r14b
    rsi = t255;

    // 0x1815ebabf: mov ecx, r8d
    rcx = t237;

    // 0x1815ebac2: sub cl, r14b
    rcx = t256;

    // 0x1815ebac9: sub cl, al
    rcx = t256;

    // 0x1815ebacb: mov eax, ecx
    rax = t257;

    // 0x1815ebacd: mul r12b
    rax = t258;

    // 0x1815ebad0: add al, sil
    rax = t259;

    // 0x1815ebaf0: mov r11, r10
    r11 = v12916;

    // 0x1815ebaf3: xor r11, rax
    r11 = v12923;

    // 0x1815ebafa: mov rcx, r11
    rcx = v12934;

    // 0x1815ebb01: mov r14, r11
    r14 = v12934;

    // 0x1815ebb15: mov r8, r10
    r8 = v12916;

    // 0x1815ebb18: xor r8, rax
    r8 = v12963;

    // 0x1815ebb1f: mov rcx, r8
    rcx = v12974;

    // 0x1815ebb26: mov rdx, r8
    rdx = v12974;

    // 0x1815ebb3a: mov rdi, r10
    rdi = v12916;

    // 0x1815ebb3d: xor rdi, r13
    rdi = v13003;

    // 0x1815ebb44: mov rcx, rdi
    rcx = v13014;

    // 0x1815ebb4b: mov rsi, rdi
    rsi = v13014;

    // 0x1815ebb5f: xor r10, r12
    r10 = v13043;

    // 0x1815ebb66: mov rcx, r10
    rcx = v13052;

    // 0x1815ebb6d: mov r9, r10
    r9 = v13052;

    // 0x1815ebb77: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9677;

    // 0x1815ebb89: mov rax, qword ptr [rbp - 0x90]
    rax = v7394;

    // 0x1815ebb90: xor al, cl
    rax = v13101;

    // 0x1815ebb9b: xor al, byte ptr [rbp - 0x20]
    rax = t242;

    // 0x1815ebc1d: mov r12, qword ptr [rbp - 0x58]
    r12 = v8353;

    // 0x1815ebc21: mov rax, r12
    rax = v13300;

    // 0x1815ebc49: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v11768;

    // 0x1815ebc5f: mov rax, rdx
    rax = v13390;

    // 0x1815ebc6c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10898;

    // 0x1815ebcdf: mov rsi, qword ptr [rbp - 0x208]
    rsi = v8111;

    // 0x1815ebce8: movzx ecx, byte ptr [rbp - 0x20]
    rcx = t260;

    // 0x1815ebcf3: and ecx, 1
    rcx = t261;

    // 0x1815ebcf6: lea eax, [rcx + rax*2]
    rax = t261;

    // 0x1815ebcff: mov r9, rsi
    r9 = v13565;

    // 0x1815ebd05: sub r8d, eax
    r8 = t262;

    // 0x1815ebd08: mov al, byte ptr [rbp - 0xe0]
    rax = t263;

    // 0x1815ebd0e: shr al, 1
    rax = t263;

    // 0x1815ebd10: mov ecx, eax
    rcx = t264;

    // 0x1815ebd12: mov edx, eax
    rdx = t265;

    // 0x1815ebd14: xor cl, 3
    rcx = t266;

    // 0x1815ebd5e: and r8d, eax
    r8 = t267;

    // 0x1815ebd71: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8137;

    // 0x1815ebd7c: mov r9, r12
    r9 = v13300;

    // 0x1815ebdac: mov r10, rdi
    r10 = v13795;

    // 0x1815ebdde: mov rax, qword ptr [rbp - 0xa8]
    rax = v8550;

    // 0x1815ebe05: mov al, byte ptr [rbp - 0x10]
    rax = t236;

    // 0x1815ebe08: sub al, cl
    rax = t236;

    // 0x1815ebe10: mov rsi, r12
    rsi = v13300;

    // 0x1815ebe22: mov r9, r10
    r9 = v13876;

    // 0x1815ebe39: mov rbx, r12
    rbx = v13300;

    // 0x1815ebe88: mov rdx, rsi
    rdx = v14186;

    // 0x1815ebe8b: xor rdx, rax
    rdx = v14193;

    // 0x1815ebe92: mov rcx, rdx
    rcx = v14204;

    // 0x1815ebe99: mov r8, rdx
    r8 = v14204;

    // 0x1815ebead: mov r10, rsi
    r10 = v14186;

    // 0x1815ebeb0: xor r10, rax
    r10 = v14233;

    // 0x1815ebeb7: mov rcx, r10
    rcx = v14244;

    // 0x1815ebebe: mov r11, r10
    r11 = v14244;

    // 0x1815ebed2: mov r14, rsi
    r14 = v14186;

    // 0x1815ebed5: xor r14, rax
    r14 = v14273;

    // 0x1815ebedc: mov rcx, r14
    rcx = v14284;

    // 0x1815ebee3: mov r15, r14
    r15 = v14284;

    // 0x1815ebef7: xor rsi, r12
    rsi = v14313;

    // 0x1815ebefe: mov rcx, rsi
    rcx = v14322;

    // 0x1815ebf05: mov r13, rsi
    r13 = v14322;

    // 0x1815ebfb8: mov r8, r9
    r8 = v14048;

    // 0x1815ebfbb: mov rdx, r9
    rdx = v14048;

    // 0x1815ebfc2: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9299;

    // 0x1815ebfe2: mov r11b, byte ptr [rbp - 0xa8]
    r11 = t268;

    // 0x1815ebff8: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v14001;

    // 0x1815ebfff: mov rax, qword ptr [rbp - 0x18]
    rax = v9134;

    // 0x1815ec003: sub al, dil
    rax = t225;

    // 0x1815ec006: sub al, cl
    rax = t225;

    // 0x1815ec008: add al, 0x95
    rax = t226;

    // 0x1815ec00e: mul sil
    rax = t227;

    // 0x1815ec011: mov esi, r11d
    rsi = t269;

    // 0x1815ec014: sub sil, cl
    rsi = t270;

    // 0x1815ec027: sub sil, al
    rsi = t270;

    // 0x1815ec051: mov r10, r8
    r10 = v14568;

    // 0x1815ec057: mov r8, qword ptr [rbp - 0x70]
    r8 = v9368;

    // 0x1815ec078: mov rsi, rax
    rsi = v14846;

    // 0x1815ec09c: mov rdx, r10
    rdx = v14774;

    // 0x1815ec09f: mov r11, r10
    r11 = v14774;

    // 0x1815ec0a6: mov r9, qword ptr [rbp - 0x170]
    r9 = v9504;

    // 0x1815ec115: mov rsi, rdx
    rsi = v15059;

    // 0x1815ec118: xor rsi, rax
    rsi = v15066;

    // 0x1815ec11f: mov rcx, rsi
    rcx = v15077;

    // 0x1815ec126: mov r8, rsi
    r8 = v15077;

    // 0x1815ec13a: mov r10, rdx
    r10 = v15059;

    // 0x1815ec13d: xor r10, rax
    r10 = v15106;

    // 0x1815ec144: mov rcx, r10
    rcx = v15117;

    // 0x1815ec14b: mov r15, r10
    r15 = v15117;

    // 0x1815ec15f: mov r12, rdx
    r12 = v15059;

    // 0x1815ec162: xor r12, r14
    r12 = v15146;

    // 0x1815ec169: mov rcx, r12
    rcx = v15157;

    // 0x1815ec170: mov r13, r12
    r13 = v15157;

    // 0x1815ec184: xor rdx, rbx
    rdx = v15186;

    // 0x1815ec18b: mov rcx, rdx
    rcx = v15195;

    // 0x1815ec192: mov rdi, rdx
    rdi = v15195;

    // 0x1815ec1a4: mov rax, qword ptr [rbp - 0x58]
    rax = v8353;

    // 0x1815ec1af: mov r11, rax
    r11 = v15240;

    // 0x1815ec252: mov r10, qword ptr [rbp - 0x90]
    r10 = v7394;

    // 0x1815ec259: mov eax, r10d
    rax = t271;

    // 0x1815ec262: xor al, dl
    rax = t272;

    // 0x1815ec264: and al, r15b
    rax = t273;

    // 0x1815ec267: xor al, dl
    rax = t273;

    // 0x1815ec269: mov edx, eax
    rdx = t274;

    // 0x1815ec26b: mov r8, qword ptr [rbp - 0xe8]
    r8 = v13576;

    // 0x1815ec272: xor dl, r8b
    rdx = t275;

    // 0x1815ec275: and dl, r11b
    rdx = t276;

    // 0x1815ec278: xor dl, al
    rdx = t276;

    // 0x1815ec2ba: mov rax, qword ptr [rbp - 0x70]
    rax = v14818;

    // 0x1815ec2c7: mov dl, byte ptr [rbp - 0x10]
    rdx = t277;

    // 0x1815ec2ca: sub dl, al
    rdx = t277;

    // 0x1815ec2cc: mov rsi, rax
    rsi = v15617;

    // 0x1815ec2d5: mov eax, dword ptr [rbp - 0x80]
    rax = t237;

    // 0x1815ec2d8: sub al, sil
    rax = t278;

    // 0x1815ec2db: sub al, cl
    rax = t278;

    // 0x1815ec2dd: mul dil
    rax = t279;

    // 0x1815ec2e2: add al, cl
    rax = t280;

    // 0x1815ec300: mov r11, rax
    r11 = v15703;

    // 0x1815ec303: xor r11, rcx
    r11 = v15710;

    // 0x1815ec30a: mov rcx, r11
    rcx = v15721;

    // 0x1815ec311: mov r14, r11
    r14 = v15721;

    // 0x1815ec325: mov rdi, rax
    rdi = v15703;

    // 0x1815ec328: xor rdi, rcx
    rdi = v15750;

    // 0x1815ec32f: mov rcx, rdi
    rcx = v15761;

    // 0x1815ec336: mov r13, rdi
    r13 = v15761;

    // 0x1815ec34a: mov rsi, rax
    rsi = v15703;

    // 0x1815ec34d: xor rsi, rcx
    rsi = v15790;

    // 0x1815ec354: mov rcx, rsi
    rcx = v15801;

    // 0x1815ec35b: mov rdx, rsi
    rdx = v15801;

    // 0x1815ec374: mov r12d, r10d
    r12 = t281;

    // 0x1815ec377: xor r12b, cl
    r12 = t282;

    // 0x1815ec38a: xor r12b, r8b
    r12 = t283;

    // 0x1815ec3a1: xor rax, r8
    rax = v15897;

    // 0x1815ec3a8: mov rcx, rax
    rcx = v15906;

    // 0x1815ec3af: mov r15, rax
    r15 = v15906;

    // 0x1815ec45c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14659;

    // 0x1815ec460: sub cl, byte ptr [rbp - 0x188]
    rcx = t226;

    // 0x1815ec469: sub cl, al
    rcx = t226;

    // 0x1815ec46b: mov rax, rcx
    rax = v16156;

    // 0x1815ec472: mul r12b
    rax = t227;

    // 0x1815ec475: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8137;

    // 0x1815ec47c: mov rcx, rdx
    rcx = v16177;

    // 0x1815ec483: mov r8, qword ptr [rbp - 0x180]
    r8 = v10831;

    // 0x1815ec49c: add al, r9b
    rax = t284;

    // 0x1815ec4a5: mov rax, rdx
    rax = v16177;

    // 0x1815ec4ac: mov rdx, qword ptr [rbp - 0x140]
    rdx = v11162;

    // 0x1815ec561: mov r14, r8
    r14 = v16465;

    // 0x1815ec564: xor r14, rax
    r14 = v16472;

    // 0x1815ec56b: mov rcx, r14
    rcx = v16483;

    // 0x1815ec572: mov r9, r14
    r9 = v16483;

    // 0x1815ec586: mov rbx, r8
    rbx = v16465;

    // 0x1815ec589: xor rbx, rax
    rbx = v16512;

    // 0x1815ec590: mov rcx, rbx
    rcx = v16523;

    // 0x1815ec597: mov r11, rbx
    r11 = v16523;

    // 0x1815ec5ab: mov r10, r8
    r10 = v16465;

    // 0x1815ec5ae: xor r10, r13
    r10 = v16552;

    // 0x1815ec5b5: mov rcx, r10
    rcx = v16563;

    // 0x1815ec5bc: mov rdx, r10
    rdx = v16563;

    // 0x1815ec5d0: xor r8, r12
    r8 = v16592;

    // 0x1815ec5d7: mov rcx, r8
    rcx = v16601;

    // 0x1815ec5de: mov rsi, r8
    rsi = v16601;

    // 0x1815ec5f0: mov r15, qword ptr [rbp - 0x58]
    r15 = v15240;

    // 0x1815ec6c6: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8137;

    // 0x1815ec6cd: mov rax, rdi
    rax = v16939;

    // 0x1815ec6d4: mov r9, qword ptr [rbp - 0x120]
    r9 = v11837;

    // 0x1815ec70e: mov rsi, rdi
    rsi = v16939;

    // 0x1815ec711: mov r11, rdi
    r11 = v16939;

    // 0x1815ec718: mov r8, qword ptr [rbp - 0x40]
    r8 = v11908;

    // 0x1815ec739: mov rdx, rcx
    rdx = v17094;

    // 0x1815ec752: mov r8, rsi
    r8 = v17127;

    // 0x1815ec765: mov rdx, r11
    rdx = v17022;

    // 0x1815ec76c: mov r10, qword ptr [rbp - 0x148]
    r10 = v12075;

    // 0x1815ec7cf: mov r9, r8
    r9 = v17298;

    // 0x1815ec7d2: xor r9, rax
    r9 = v17305;

    // 0x1815ec7d9: mov rcx, r9
    rcx = v17316;

    // 0x1815ec7e0: mov rdx, r9
    rdx = v17316;

    // 0x1815ec7f4: mov rdi, r8
    rdi = v17298;

    // 0x1815ec7f7: xor rdi, rbx
    rdi = v17345;

    // 0x1815ec7fe: mov rcx, rdi
    rcx = v17356;

    // 0x1815ec805: mov rsi, rdi
    rsi = v17356;

    // 0x1815ec819: mov r14, r8
    r14 = v17298;

    // 0x1815ec81c: xor r14, r11
    r14 = v17385;

    // 0x1815ec823: mov rcx, r14
    rcx = v17396;

    // 0x1815ec82a: mov r12, r14
    r12 = v17396;

    // 0x1815ec83e: xor r8, r15
    r8 = v17425;

    // 0x1815ec845: mov rcx, r8
    rcx = v17434;

    // 0x1815ec84c: mov rax, r8
    rax = v17434;

    // 0x1815ec85e: mov r13, qword ptr [rbp - 0x58]
    r13 = v15240;

    // 0x1815ec8fb: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8137;

    // 0x1815ec902: mov rax, r12
    rax = v17683;

    // 0x1815ec909: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10948;

    // 0x1815ec943: mov r15b, byte ptr [rbp - 0x10]
    r15 = t285;

    // 0x1815ec947: mov ecx, r15d
    rcx = t286;

    // 0x1815ec94a: sub cl, al
    rcx = t287;

    // 0x1815ec94c: mov rdi, rax
    rdi = v17774;

    // 0x1815ec95d: mov r14d, dword ptr [rbp - 0x80]
    r14 = t237;

    // 0x1815ec961: mov eax, r14d
    rax = t237;

    // 0x1815ec964: sub al, dil
    rax = t288;

    // 0x1815ec967: sub al, cl
    rax = t288;

    // 0x1815ec969: mul byte ptr [rbp - 0x180]
    rax = t289;

    // 0x1815ec972: add al, cl
    rax = t290;

    // 0x1815ec974: mov r10, qword ptr [rbp - 0x90]
    r10 = v7394;

    // 0x1815ec97b: mov ecx, r10d
    rcx = t291;

    // 0x1815ec984: xor cl, dil
    rcx = t292;

    // 0x1815ec987: and cl, sil
    rcx = t293;

    // 0x1815ec98a: xor cl, dil
    rcx = t293;

    // 0x1815ec98d: mov ebx, ecx
    rbx = t294;

    // 0x1815ec98f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v13576;

    // 0x1815ec996: xor bl, r8b
    rbx = t295;

    // 0x1815ec999: and bl, r13b
    rbx = t296;

    // 0x1815ec99c: xor bl, cl
    rbx = t296;

    // 0x1815ec9d4: mov rcx, r12
    rcx = v17683;

    // 0x1815ec9e8: mov eax, r10d
    rax = t297;

    // 0x1815ec9eb: xor al, cl
    rax = t298;

    // 0x1815ec9f3: and al, sil
    rax = t299;

    // 0x1815ec9f6: xor al, cl
    rax = t299;

    // 0x1815ec9f8: mov ecx, eax
    rcx = t300;

    // 0x1815ec9fa: xor cl, r8b
    rcx = t301;

    // 0x1815eca01: and cl, r13b
    rcx = t302;

    // 0x1815eca04: xor cl, al
    rcx = t302;

    // 0x1815eca11: mov r12d, ecx
    r12 = t303;

    // 0x1815eca14: xor r12b, r11b
    r12 = t304;

    // 0x1815eca17: and r12b, cl
    r12 = t305;

    // 0x1815eca1a: mov r10d, ecx
    r10 = t306;

    // 0x1815eca1d: xor r12b, r11b
    r12 = t304;

    // 0x1815eca20: mov rax, qword ptr [rbp - 0x40]
    rax = v17066;

    // 0x1815eca2d: mov ecx, r15d
    rcx = t307;

    // 0x1815eca30: sub cl, al
    rcx = t308;

    // 0x1815eca32: mov rdx, rax
    rdx = v18131;

    // 0x1815eca3b: mov eax, r14d
    rax = t237;

    // 0x1815eca3e: sub al, dl
    rax = t309;

    // 0x1815eca40: sub al, cl
    rax = t309;

    // 0x1815eca42: mul r13b
    rax = t310;

    // 0x1815eca47: add al, cl
    rax = t311;

    // 0x1815eca62: mov rax, rdi
    rax = v18216;

    // 0x1815eca65: xor rax, rcx
    rax = v18223;

    // 0x1815eca6c: mov rcx, rax
    rcx = v18234;

    // 0x1815eca73: mov r8, rax
    r8 = v18234;

    // 0x1815eca87: mov rbx, rdi
    rbx = v18216;

    // 0x1815eca8a: xor rbx, r13
    rbx = v18263;

    // 0x1815eca91: mov rcx, rbx
    rcx = v18274;

    // 0x1815eca98: mov r11, rbx
    r11 = v18274;

    // 0x1815ecaac: mov rdx, rdi
    rdx = v18216;

    // 0x1815ecaaf: xor rdx, r15
    rdx = v18303;

    // 0x1815ecab6: mov rcx, rdx
    rcx = v18314;

    // 0x1815ecabd: mov r14, rdx
    r14 = v18314;

    // 0x1815ecad1: xor rdi, r9
    rdi = v18343;

    // 0x1815ecad8: mov rcx, rdi
    rcx = v18352;

    // 0x1815ecadf: mov rsi, rdi
    rsi = v18352;

    // 0x1815ecb45: not r12b
    r12 = t312;

    // 0x1815ecb4e: mov ecx, r10d
    rcx = t306;

    // 0x1815ecb51: xor r10b, al
    r10 = t313;

    // 0x1815ecb54: and r10b, cl
    r10 = t313;

    // 0x1815ecb57: mov ebx, ecx
    rbx = t306;

    // 0x1815ecb59: xor r10b, al
    r10 = t313;

    // 0x1815ecb5c: and r10b, 1
    r10 = t313;

    // 0x1815ecb60: mov rsi, qword ptr [rbp - 0x228]
    rsi = v16920;

    // 0x1815ecb6a: mov eax, r10d
    rax = t314;

    // 0x1815ecb6d: mul dl
    rax = t315;

    // 0x1815ecb6f: mov cl, byte ptr [rbp - 0xb4]
    rcx = t316;

    // 0x1815ecb75: add cl, al
    rcx = t316;

    // 0x1815ecb7a: mov rax, rsi
    rax = v18553;

    // 0x1815ecb7d: mov edx, ebx
    rdx = t306;

    // 0x1815ecb7f: and dl, 1
    rdx = t317;

    // 0x1815ecb84: mov r13d, edx
    r13 = t318;

    // 0x1815ecb8f: mov rcx, qword ptr [rbp - 0x140]
    rcx = v16258;

    // 0x1815ecb96: mov r12, qword ptr [rbp - 0x118]
    r12 = v17971;

    // 0x1815ecbd1: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v11009;

    // 0x1815ecc2d: mov r15, qword ptr [rbp - 0x188]
    r15 = v16852;

    // 0x1815ecc4e: mov eax, r10d
    rax = t319;

    // 0x1815ecc51: mul sil
    rax = t320;

    // 0x1815ecc79: mov rax, qword ptr [rbp - 0x208]
    rax = v8111;

    // 0x1815ecca2: seta r15b
    r15 = t321;

    // 0x1815eccb2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17746;

    // 0x1815ecce4: mov eax, r10d
    rax = t322;

    // 0x1815ecce7: mul dil
    rax = t323;

    // 0x1815eccea: mov r8d, eax
    r8 = t324;

    // 0x1815ecd1e: mov eax, r10d
    rax = t325;

    // 0x1815ecd21: mul cl
    rax = t326;

    // 0x1815ecd30: add r13d, r15d
    r13 = t327;

    // 0x1815ecd33: sub r11d, r13d
    r11 = t328;

    // 0x1815ecd36: mov ecx, r11d
    rcx = t328;

    // 0x1815ecd39: shl r11d, 0xe
    r11 = t329;

    // 0x1815ecd3d: add r11d, dword ptr [rbp - 0xe0]
    r11 = t330;

    // 0x1815ecd44: mov r9, qword ptr [rbp - 0x208]
    r9 = v8111;

    // 0x1815ecd4b: mov rdx, r9
    rdx = v19219;

    // 0x1815ecd59: and ecx, edx
    rcx = t331;

    // 0x1815ecd5b: mov rdx, r9
    rdx = v19219;

    // 0x1815ecd72: sete r10b
    r10 = t332;

    // 0x1815ecd80: seta cl
    rcx = t333;

    // 0x1815ecd8a: sete r9b
    r9 = t334;

    // 0x1815ecd8e: and r15b, r9b
    r15 = t335;

    // 0x1815ecd91: or r15b, cl
    r15 = t336;

    // 0x1815ecd94: add r15b, al
    r15 = t336;

    // 0x1815ecda5: sub bl, r15b
    rbx = t337;

    // 0x1815ecda8: movzx eax, bl
    rax = t338;

    // 0x1815ecdab: shl eax, 0x1c
    rax = t339;

    // 0x1815ecdb3: and r11d, ecx
    r11 = t340;

    // 0x1815ecdb6: or r11d, eax
    r11 = t341;

    // 0x1815ecdb9: mov rax, qword ptr [rbp - 0x1b0]
    rax = v8292;

    // 0x1815ecdc0: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v8309;

    // 0x1815ecdd5: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7394;

    // 0x1815ecddc: xor rax, rdi
    rax = t342;

    // 0x1815ecdef: seta r13b
    r13 = t343;

    // 0x1815ecdf3: mov rdx, qword ptr [rbp - 0x178]
    rdx = v8180;

    // 0x1815ecdfa: sub rdx, rax
    rdx = t344;

    // 0x1815ece07: add rcx, rdx
    rcx = t345;

    // 0x1815ece0a: mov dl, byte ptr [rbp - 0x21]
    rdx = t346;

    // 0x1815ece0d: or dl, r13b
    rdx = t347;

    // 0x1815ece17: movzx edx, dl
    rdx = t348;

    // 0x1815ece1a: imul rcx, rdx
    rcx = t349;

    // 0x1815ece1e: mov r11, qword ptr [rbp - 0x30]
    r11 = v8044;

    // 0x1815ece22: add rax, r11
    rax = t350;

    // 0x1815ece25: add rax, rcx
    rax = t351;

    // 0x1815ece3d: mov rax, r12
    rax = v19519;

    // 0x1815ece4d: xor rdx, rdi
    rdx = t352;

    // 0x1815ece50: sub rax, rdx
    rax = t353;

    // 0x1815ece5d: mov r8, r10
    r8 = v19517;

    // 0x1815ece60: xor r8, rdi
    r8 = v19548;

    // 0x1815ece67: mov rcx, r8
    rcx = v19559;

    // 0x1815ece6e: mov r9, r8
    r9 = v19559;

    // 0x1815ece82: add rsi, rax
    rsi = t354;

    // 0x1815ece96: mov rdi, r10
    rdi = v19517;

    // 0x1815ece99: xor rdi, rax
    rdi = v19609;

    // 0x1815ecea0: mov rcx, rdi
    rcx = v19620;

    // 0x1815ecea7: mov r8, rdi
    r8 = v19620;

    // 0x1815ecebb: mov r14, r9
    r14 = v19605;

    // 0x1815eced5: mov r8, r10
    r8 = v19517;

    // 0x1815eced8: xor r8, rax
    r8 = v19678;

    // 0x1815ecedf: mov rcx, r8
    rcx = v19689;

    // 0x1815ecee6: mov r9, r8
    r9 = v19689;

    // 0x1815ecefa: mov r15, r14
    r15 = v19667;

    // 0x1815ecf11: mov r14, qword ptr [rbp - 0x168]
    r14 = v8246;

    // 0x1815ecf18: add r14, r11
    r14 = t355;

    // 0x1815ecf1b: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v7923;

    // 0x1815ecf28: or rcx, rdi
    rcx = v19671;

    // 0x1815ecf38: mov r8, r10
    r8 = v19517;

    // 0x1815ecf3b: xor r8, rdi
    r8 = v19798;

    // 0x1815ecf42: mov rcx, r8
    rcx = v19809;

    // 0x1815ecf49: mov r9, r8
    r9 = v19809;

    // 0x1815ecf78: add rdx, r11
    rdx = t356;

    // 0x1815ecf7b: sub rdx, r14
    rdx = v19888;

    // 0x1815ecf88: add rax, rdx
    rax = t357;

    // 0x1815ecf8b: imul rsi, rcx
    rsi = v19590;

    // 0x1815ecf8f: add rax, rsi
    rax = t358;

    // 0x1815ecf9c: mov rcx, rdx
    rcx = v19928;

    // 0x1815ecf9f: mov r9, rdx
    r9 = v19928;

    // 0x1815ecfa2: sub rcx, r14
    rcx = v19936;

    // 0x1815ecfa5: lea rdx, [r14 + r12]
    rdx = v19519;

    // 0x1815ecfa9: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v7436;

    // 0x1815ecfb0: imul rax, r8
    rax = t359;

    // 0x1815ecfb4: add rdx, rax
    rdx = t360;

    // 0x1815ecfb7: sub rcx, rax
    rcx = t361;

    // 0x1815ecfba: imul rcx, r13
    rcx = t362;

    // 0x1815ecfce: mov rax, rdi
    rax = v19976;

    // 0x1815ecfe0: mov rdx, rax
    rdx = v20015;

    // 0x1815ecfe7: or r14, rdx
    r14 = v19982;

    // 0x1815ecfea: mov rdx, rdi
    rdx = v19976;

    // 0x1815ed014: add r14, rsi
    r14 = v20095;

    // 0x1815ed021: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7394;

    // 0x1815ed028: xor rax, rcx
    rax = t363;

    // 0x1815ed02f: add rax, r11
    rax = t364;

    // 0x1815ed03c: add rsi, rax
    rsi = t365;

    // 0x1815ed049: xor rax, rcx
    rax = t366;

    // 0x1815ed04c: add rax, r11
    rax = t367;

    // 0x1815ed059: add rcx, rax
    rcx = t368;

    // 0x1815ed05c: mov rdx, rcx
    rdx = v20170;

    // 0x1815ed06a: mov r11, r9
    r11 = v19938;

    // 0x1815ed06d: sub r11, r14
    r11 = v20195;

    // 0x1815ed070: add r14, r12
    r14 = v19519;

    // 0x1815ed077: imul r11, r8
    r11 = t369;

    // 0x1815ed083: sub r9, rsi
    r9 = v19938;

    // 0x1815ed086: add rsi, r12
    rsi = v19519;

    // 0x1815ed08d: imul r9, r8
    r9 = t370;

    // 0x1815ed0a2: mov rax, r10
    rax = v19517;

    // 0x1815ed0b3: mov r8, r10
    r8 = v19517;

    // 0x1815ed0ed: mov r15, r10
    r15 = v19517;

    // 0x1815ed126: mov r9, rdi
    r9 = v19976;

    // 0x1815ed12d: mov rcx, rdi
    rcx = v19976;

    // 0x1815ed1de: mov r8, qword ptr [rbp - 0x178]
    r8 = v19517;

    // 0x1815ed1f1: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v19976;

    // 0x1815ed22d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v20324;

    // 0x1815ed26d: or r10, r13
    r10 = v21043;

    // 0x1815ed285: or r10, rax
    r10 = v21059;

    // 0x1815ed292: mov r9, r10
    r9 = v21075;

    // 0x1815ed295: xor r9, rax
    r9 = v21082;

    // 0x1815ed29c: mov rcx, r9
    rcx = v21093;

    // 0x1815ed2a3: mov r13, r9
    r13 = v21093;

    // 0x1815ed2b7: mov r8, r10
    r8 = v21075;

    // 0x1815ed2ba: xor r8, rax
    r8 = v21122;

    // 0x1815ed2c1: mov rcx, r8
    rcx = v21133;

    // 0x1815ed2c8: mov rax, r8
    rax = v21133;

    // 0x1815ed2dc: mov rsi, r10
    rsi = v21075;

    // 0x1815ed2df: xor rsi, rcx
    rsi = v21162;

    // 0x1815ed2e6: mov rcx, rsi
    rcx = v21173;

    // 0x1815ed2ed: mov rdx, rsi
    rdx = v21173;

    // 0x1815ed301: xor r10, r12
    r10 = v21202;

    // 0x1815ed308: mov rcx, r10
    rcx = v21211;

    // 0x1815ed30f: mov rdi, r10
    rdi = v21211;

    // 0x1815ed3aa: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13576;

    // 0x1815ed3b1: xor dl, al
    rdx = t371;

    // 0x1815ed3b3: and dl, bl
    rdx = t372;

    // 0x1815ed3b5: xor dl, al
    rdx = t373;

    // 0x1815ed3c1: mov rax, qword ptr [rbp - 0x10]
    rax = v20205;

    // 0x1815ed3c5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20224;

    // 0x1815ed3c9: mov eax, dword ptr [rdx + rax]
    rax = t341;

    // 0x1815ed3d3: mov rax, qword ptr [rbp - 0x70]
    rax = v20251;

    // 0x1815ed3d7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v20270;

    // 0x1815ed3db: movzx eax, word ptr [rdx + rax]
    rax = t374;

    // 0x1815ed3e6: mov rax, rcx
    rax = v21428;

    // 0x1815ed3ed: imul rax, qword ptr [rbp - 0x80]
    rax = v20495;

    // 0x1815ed3f9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v20285;

    // 0x1815ed3fd: lea rcx, [rdx + r14]
    rcx = v21490;

    // 0x1815ed411: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7394;

    // 0x1815ed418: xor rax, rdi
    rax = t375;

    // 0x1815ed41b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v19758;

    // 0x1815ed41f: add rax, rsi
    rax = t376;

    // 0x1815ed422: sub rax, rdx
    rax = v21525;

    // 0x1815ed425: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v7436;

    // 0x1815ed430: add rcx, r11
    rcx = v21494;

    // 0x1815ed433: sub rax, r11
    rax = v21533;

    // 0x1815ed440: add rdx, rax
    rdx = t377;

    // 0x1815ed443: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t378;

    // 0x1815ed44f: mov rdx, rdi
    rdx = v21514;

    // 0x1815ed452: mov ecx, edx
    rcx = t379;

    // 0x1815ed454: xor cl, 0x16
    rcx = t380;

    // 0x1815ed457: add cl, 0xbb
    rcx = t381;

    // 0x1815ed45a: mov rax, r8
    rax = v21577;

    // 0x1815ed471: mov rcx, rdi
    rcx = v21514;

    // 0x1815ed474: xor rax, rdi
    rax = t382;

    // 0x1815ed477: add rax, rsi
    rax = t383;

    // 0x1815ed484: add r11, rax
    r11 = t384;

    // 0x1815ed491: xor rax, rdi
    rax = t385;

    // 0x1815ed494: add rax, rsi
    rax = t386;

    // 0x1815ed4a1: add r9, rax
    r9 = t387;

    // 0x1815ed4ae: xor rax, rdi
    rax = t388;

    // 0x1815ed4bb: add rdx, rax
    rdx = t389;

    // 0x1815ed4be: mov rdi, rdx
    rdi = v21686;

    // 0x1815ed4cb: xor rax, rcx
    rax = t390;

    // 0x1815ed4ce: add rax, rsi
    rax = t391;

    // 0x1815ed4db: add r10, rax
    r10 = t392;

    // 0x1815ed4e8: xor rax, rcx
    rax = t393;

    // 0x1815ed4eb: add rax, rsi
    rax = t394;

    // 0x1815ed4f8: add rcx, rax
    rcx = t395;

    // 0x1815ed4fb: mov rax, qword ptr [rbp - 0x1c0]
    rax = v7923;

    // 0x1815ed506: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v19938;

    // 0x1815ed50d: mov rsi, rdx
    rsi = v21756;

    // 0x1815ed510: sub rsi, r11
    rsi = v21758;

    // 0x1815ed513: mov r15, rsi
    r15 = v21760;

    // 0x1815ed516: mov rsi, r14
    rsi = v21490;

    // 0x1815ed519: add r11, r14
    r11 = v21490;

    // 0x1815ed524: mov r11, rdx
    r11 = v21756;

    // 0x1815ed527: sub r11, r9
    r11 = v21795;

    // 0x1815ed52a: add r9, r14
    r9 = v21490;

    // 0x1815ed538: mov r9, rdx
    r9 = v21756;

    // 0x1815ed53b: sub r9, r10
    r9 = v21828;

    // 0x1815ed53e: add r10, r14
    r10 = v21490;

    // 0x1815ed54c: add rsi, rcx
    rsi = v21770;

    // 0x1815ed556: sub rdx, rcx
    rdx = v21756;

    // 0x1815ed559: imul r15, rbx
    r15 = t396;

    // 0x1815ed561: imul r11, rbx
    r11 = t397;

    // 0x1815ed56c: xor rdi, qword ptr [rbp - 0x298]
    rdi = t398;

    // 0x1815ed57a: imul r9, rbx
    r9 = t399;

    // 0x1815ed585: imul rdx, rbx
    rdx = t400;

    // 0x1815ed590: mov r15, r8
    r15 = v21577;

    // 0x1815ed59d: mov rax, r8
    rax = v21577;

    // 0x1815ed5d9: or r8, rsi
    r8 = v22058;

    // 0x1815ed61b: mov r11, qword ptr [rbp - 0x128]
    r11 = v7656;

    // 0x1815ed626: xor r11, rax
    r11 = v22181;

    // 0x1815ed62d: mov rcx, r11
    rcx = v22196;

    // 0x1815ed634: mov r14, r11
    r14 = v22196;

    // 0x1815ed648: mov r9, qword ptr [rbp - 0x100]
    r9 = v8085;

    // 0x1815ed64f: mov rax, r9
    rax = v22227;

    // 0x1815ed652: xor rax, rcx
    rax = t401;

    // 0x1815ed655: imul rax, rcx
    rax = t402;

    // 0x1815ed659: mov rcx, rax
    rcx = v22238;

    // 0x1815ed65c: shr rcx, 0x3c
    rcx = t403;

    // 0x1815ed660: mov r12, rax
    r12 = v22238;

    // 0x1815ed663: shr r12, 0x20
    r12 = t404;

    // 0x1815ed667: shr r12, cl
    r12 = t405;

    // 0x1815ed674: mov rdi, r9
    rdi = v22227;

    // 0x1815ed677: xor rdi, rsi
    rdi = t406;

    // 0x1815ed67a: imul rdi, rsi
    rdi = t407;

    // 0x1815ed67e: mov rcx, rdi
    rcx = v22278;

    // 0x1815ed681: shr rcx, 0x3c
    rcx = t408;

    // 0x1815ed685: mov rdx, rdi
    rdx = v22278;

    // 0x1815ed688: shr rdx, 0x20
    rdx = t409;

    // 0x1815ed68c: shr rdx, cl
    rdx = t410;

    // 0x1815ed6b3: or r8, r10
    r8 = v22348;

    // 0x1815ed6e2: xor r12, rax
    r12 = t411;

    // 0x1815ed6ef: imul r12, rax
    r12 = t412;

    // 0x1815ed6f3: xor rdx, rdi
    rdx = t413;

    // 0x1815ed6f6: imul rdx, rsi
    rdx = t414;

    // 0x1815ed702: xor r12, rdx
    r12 = t415;

    // 0x1815ed71c: mov rsi, r9
    rsi = v22227;

    // 0x1815ed71f: sete bl
    rbx = t416;

    // 0x1815ed725: xor rsi, rax
    rsi = t417;

    // 0x1815ed728: imul rsi, rax
    rsi = t418;

    // 0x1815ed72c: mov rcx, rsi
    rcx = v22474;

    // 0x1815ed72f: shr rcx, 0x3c
    rcx = t419;

    // 0x1815ed733: mov rdi, rsi
    rdi = v22474;

    // 0x1815ed736: shr rdi, 0x20
    rdi = t420;

    // 0x1815ed73a: shr rdi, cl
    rdi = t421;

    // 0x1815ed73d: xor rdi, rsi
    rdi = t422;

    // 0x1815ed740: imul rdi, rax
    rdi = t423;

    // 0x1815ed744: xor rdi, rdx
    rdi = t424;

    // 0x1815ed756: sete cl
    rcx = t425;

    // 0x1815ed759: mov r10, rcx
    r10 = v22538;

    // 0x1815ed76d: mov rsi, r9
    rsi = v22227;

    // 0x1815ed770: xor rsi, rax
    rsi = t426;

    // 0x1815ed773: imul rsi, rax
    rsi = t427;

    // 0x1815ed777: mov rcx, rsi
    rcx = v22564;

    // 0x1815ed77a: shr rcx, 0x3c
    rcx = t428;

    // 0x1815ed77e: mov rdi, rsi
    rdi = v22564;

    // 0x1815ed781: shr rdi, 0x20
    rdi = t429;

    // 0x1815ed785: shr rdi, cl
    rdi = t430;

    // 0x1815ed788: mov ecx, r10d
    rcx = t431;

    // 0x1815ed78b: and cl, bl
    rcx = t432;

    // 0x1815ed78d: movzx ecx, cl
    rcx = t433;

    // 0x1815ed794: mov rcx, qword ptr [rbp - 0x10]
    rcx = v21772;

    // 0x1815ed798: mov r10, qword ptr [rbp - 0x18]
    r10 = v21888;

    // 0x1815ed7a0: xor rdi, rsi
    rdi = t434;

    // 0x1815ed7a3: imul rdi, rax
    rdi = t435;

    // 0x1815ed7a7: xor rdi, rdx
    rdi = t436;

    // 0x1815ed7b9: sete cl
    rcx = t437;

    // 0x1815ed7bc: mov edi, ecx
    rdi = t438;

    // 0x1815ed7ce: mov rax, r9
    rax = v22227;

    // 0x1815ed7d1: xor rax, r12
    rax = t439;

    // 0x1815ed7d4: imul rax, r12
    rax = t440;

    // 0x1815ed7d8: mov rcx, rax
    rcx = v22691;

    // 0x1815ed7db: shr rcx, 0x3c
    rcx = t441;

    // 0x1815ed7df: mov r9, rax
    r9 = v22691;

    // 0x1815ed7e2: mov r15, rax
    r15 = v22691;

    // 0x1815ed7e5: shr r9, 0x20
    r9 = t442;

    // 0x1815ed7e9: shr r9, cl
    r9 = t443;

    // 0x1815ed7ec: movabs r10, 0xe5b447569aee5999
    r10 = 0xe5b447569aee5999;

    // 0x1815ed7f6: mov rax, qword ptr [rbp - 0x168]
    rax = v21577;

    // 0x1815ed7fd: mov r11, rax
    r11 = v22724;

    // 0x1815ed800: xor r11, r10
    r11 = v22722;

    // 0x1815ed803: imul r11, r10
    r11 = 0x64c2b282cbd7bd71;

    // 0x1815ed807: mov rcx, r11
    rcx = v22735;

    // 0x1815ed80e: mov rsi, r11
    rsi = v22735;

    // 0x1815ed822: mov r14, rax
    r14 = v22724;

    // 0x1815ed825: mov r13, rax
    r13 = v22724;

    // 0x1815ed828: xor r14, rbx
    r14 = v22764;

    // 0x1815ed82b: imul r14, rbx
    r14 = 0xe6b9d6c58eed3849;

    // 0x1815ed82f: mov rcx, r14
    rcx = v22777;

    // 0x1815ed836: mov rax, r14
    rax = v22777;

    // 0x1815ed840: xor r9, r15
    r9 = t444;

    // 0x1815ed843: imul r9, r12
    r9 = t445;

    // 0x1815ed847: xor r9, rdx
    r9 = t446;

    // 0x1815ed84a: sub r9, r8
    r9 = v22817;

    // 0x1815ed857: add rcx, r9
    rcx = t447;

    // 0x1815ed85a: mov r12, qword ptr [rbp - 0x70]
    r12 = v22605;

    // 0x1815ed85e: and r12d, edi
    r12 = t448;

    // 0x1815ed865: imul rcx, r12
    rcx = t449;

    // 0x1815ed869: add rcx, r8
    rcx = v22863;

    // 0x1815ed888: sub rdx, rcx
    rdx = t450;

    // 0x1815ed88f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7394;

    // 0x1815ed896: and ecx, dword ptr [rbp - 0x1b8]
    rcx = t451;

    // 0x1815ed8c4: mov rsi, r13
    rsi = v22768;

    // 0x1815ed8c7: sete r8b
    r8 = 0x0;

    // 0x1815ed8cf: xor rsi, rdx
    rsi = v22977;

    // 0x1815ed8d6: mov rcx, rsi
    rcx = v22994;

    // 0x1815ed8dd: mov rdi, rsi
    rdi = v22994;

    // 0x1815ed90f: mov rsi, r13
    rsi = v22768;

    // 0x1815ed918: xor rsi, rdx
    rsi = v23061;

    // 0x1815ed91b: imul rsi, rdx
    rsi = 0xc3f8ff78c41d5351;

    // 0x1815ed91f: mov rcx, rsi
    rcx = v23078;

    // 0x1815ed926: mov rdi, rsi
    rdi = v23078;

    // 0x1815ed937: xor rdi, rax
    rdi = 0xa3fda455b960db84;

    // 0x1815ed93a: and bl, r8b
    rbx = 0xcee9b2dc6b51a300;

    // 0x1815ed951: movabs rax, 0x5629b76eb6d75111
    rax = 0x5629b76eb6d75111;

    // 0x1815ed95b: mov r9, qword ptr [rbp - 0x178]
    r9 = v19517;

    // 0x1815ed962: sete dl
    rdx = 0x6dd6b129c5669d00;

    // 0x1815ed968: xor r9, rax
    r9 = v23152;

    // 0x1815ed96b: imul r9, rax
    r9 = 0xdcf8d4f97039c321;

    // 0x1815ed96f: mov rcx, r9
    rcx = v23169;

    // 0x1815ed972: shr rcx, 0x3c
    rcx = 0xd;

    // 0x1804076c5: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1804076ca;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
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
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t459;
    *(uint8_t*)0x7fff001fee7e = t460;
    *(uint8_t*)0x7fff001fee7d = t461;
    *(uint8_t*)0x7fff001fee7c = t462;
    *(uint8_t*)0x7fff001fee7b = t463;
    *(uint8_t*)0x7fff001fee7a = t464;
    *(uint8_t*)0x7fff001fee79 = t465;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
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
    *(uint8_t*)0x7fff001feebf = t473;
    *(uint8_t*)0x7fff001feebe = t474;
    *(uint8_t*)0x7fff001feebd = t475;
    *(uint8_t*)0x7fff001feebc = t476;
    *(uint8_t*)0x7fff001feebb = t477;
    *(uint8_t*)0x7fff001feeba = t478;
    *(uint8_t*)0x7fff001feeb9 = t479;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t480;
    *(uint8_t*)0x7fff001feec6 = t481;
    *(uint8_t*)0x7fff001feec5 = t482;
    *(uint8_t*)0x7fff001feec4 = t483;
    *(uint8_t*)0x7fff001feec3 = t484;
    *(uint8_t*)0x7fff001feec2 = t485;
    *(uint8_t*)0x7fff001feec1 = t486;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t487;
    *(uint8_t*)0x7fff001feee6 = t488;
    *(uint8_t*)0x7fff001feee5 = t489;
    *(uint8_t*)0x7fff001feee4 = t490;
    *(uint8_t*)0x7fff001feee3 = t491;
    *(uint8_t*)0x7fff001feee2 = t492;
    *(uint8_t*)0x7fff001feee1 = t493;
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
    *(uint8_t*)0x7fff001feeff = t494;
    *(uint8_t*)0x7fff001feefe = t495;
    *(uint8_t*)0x7fff001feefd = t496;
    *(uint8_t*)0x7fff001feefc = t497;
    *(uint8_t*)0x7fff001feefb = t498;
    *(uint8_t*)0x7fff001feefa = t499;
    *(uint8_t*)0x7fff001feef9 = t500;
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
    *(uint8_t*)0x7fff001fef0f = t501;
    *(uint8_t*)0x7fff001fef0e = t502;
    *(uint8_t*)0x7fff001fef0d = t503;
    *(uint8_t*)0x7fff001fef0c = t504;
    *(uint8_t*)0x7fff001fef0b = t505;
    *(uint8_t*)0x7fff001fef0a = t506;
    *(uint8_t*)0x7fff001fef09 = t507;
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
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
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
    *(uint8_t*)0x7fff001fef7f = t522;
    *(uint8_t*)0x7fff001fef7e = t523;
    *(uint8_t*)0x7fff001fef7d = t524;
    *(uint8_t*)0x7fff001fef7c = t525;
    *(uint8_t*)0x7fff001fef7b = t526;
    *(uint8_t*)0x7fff001fef7a = t527;
    *(uint8_t*)0x7fff001fef79 = t528;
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
    *(uint8_t*)0x7fff001fefbf = t529;
    *(uint8_t*)0x7fff001fefbe = t530;
    *(uint8_t*)0x7fff001fefbd = t531;
    *(uint8_t*)0x7fff001fefbc = t532;
    *(uint8_t*)0x7fff001fefbb = t533;
    *(uint8_t*)0x7fff001fefba = t534;
    *(uint8_t*)0x7fff001fefb9 = t535;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1804076d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013133e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180131349: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xf3a411af197dd783dfa3dde357bff9e8;

    // 0x18013135f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x181143962: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811439b3: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x38f7b48ca2896a09;

    // 0x1811439ba: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v2873;

    // 0x1811439cd: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x38f7b48ca2896a0a;

    // 0x1811439d7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x1811439e7: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x42920c0465bbbd72;

    // 0x1811439ee: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2935;

    // 0x1811439f6: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2948;

    // 0x181143a06: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x42920c0465bbbd71;

    // 0x181143a0d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2978;

    // 0x181143a23: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t536;
    *(uint8_t*)0x7fff001fedb6 = t537;
    *(uint8_t*)0x7fff001fedb5 = t538;
    *(uint8_t*)0x7fff001fedb4 = t539;
    *(uint8_t*)0x7fff001fedb3 = t540;
    *(uint8_t*)0x7fff001fedb2 = t541;
    *(uint8_t*)0x7fff001fedb1 = t542;
    *(uint64_t*)0x7fff001fedb0 = v3018;

    // 0x181143a2c: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3031;

    // 0x181143a38: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3044;

    // 0x181143a44: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t543;
    *(uint8_t*)0x7fff001fed26 = t544;
    *(uint8_t*)0x7fff001fed25 = t545;
    *(uint8_t*)0x7fff001fed24 = t546;
    *(uint8_t*)0x7fff001fed23 = t547;
    *(uint8_t*)0x7fff001fed22 = t548;
    *(uint8_t*)0x7fff001fed21 = t549;
    *(uint64_t*)0x7fff001fed20 = v3057;

    // 0x181143a50: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v3070;

    // 0x181143a5f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t550;
    *(uint8_t*)0x7fff001fedce = t551;
    *(uint8_t*)0x7fff001fedcd = t552;
    *(uint8_t*)0x7fff001fedcc = t553;
    *(uint8_t*)0x7fff001fedcb = t554;
    *(uint8_t*)0x7fff001fedca = t555;
    *(uint8_t*)0x7fff001fedc9 = t556;
    *(uint64_t*)0x7fff001fedc8 = v3083;

    // 0x181143a6b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t557;
    *(uint8_t*)0x7fff001fecce = t558;
    *(uint8_t*)0x7fff001feccd = t559;
    *(uint8_t*)0x7fff001feccc = t560;
    *(uint8_t*)0x7fff001feccb = t561;
    *(uint8_t*)0x7fff001fecca = t562;
    *(uint8_t*)0x7fff001fecc9 = t563;
    *(uint64_t*)0x7fff001fecc8 = v3096;

    // 0x181143a7a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t564;
    *(uint8_t*)0x7fff001fedfe = t565;
    *(uint8_t*)0x7fff001fedfd = t566;
    *(uint8_t*)0x7fff001fedfc = t567;
    *(uint8_t*)0x7fff001fedfb = t568;
    *(uint8_t*)0x7fff001fedfa = t569;
    *(uint8_t*)0x7fff001fedf9 = t570;
    *(uint64_t*)0x7fff001fedf8 = v3109;

    // 0x181143a86: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3122;

    // 0x181143a95: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t571;
    *(uint8_t*)0x7fff001fee16 = t572;
    *(uint8_t*)0x7fff001fee15 = t573;
    *(uint8_t*)0x7fff001fee14 = t574;
    *(uint8_t*)0x7fff001fee13 = t575;
    *(uint8_t*)0x7fff001fee12 = t576;
    *(uint8_t*)0x7fff001fee11 = t577;
    *(uint64_t*)0x7fff001fee10 = v3135;

    // 0x181143aa1: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3148;

    // 0x181143abd: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v3165;

    // 0x181143acc: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v3178;

    // 0x181143b32: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xbd;
    *(uint8_t*)0x7fff001fece6 = 0xc0;
    *(uint8_t*)0x7fff001fece5 = 0x9;
    *(uint8_t*)0x7fff001fece4 = 0x45;
    *(uint64_t*)0x7fff001fece0 = v3259;

    // 0x181143b4a: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v2813;

    // 0x181143b57: mov qword ptr [rbp - 0x128], r14
    *(uint64_t*)0x7fff001fed08 = v3311;

    // 0x181143b6c: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v3332;

    // 0x181143b76: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t578;
    *(uint8_t*)0x7fff001fed06 = t579;
    *(uint8_t*)0x7fff001fed05 = t580;
    *(uint8_t*)0x7fff001fed04 = t581;
    *(uint8_t*)0x7fff001fed03 = t582;
    *(uint8_t*)0x7fff001fed02 = t583;
    *(uint8_t*)0x7fff001fed01 = t584;
    *(uint64_t*)0x7fff001fed00 = v3347;

    // 0x181143b8b: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v3368;

    // 0x181143b95: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t585;
    *(uint8_t*)0x7fff001fecde = t586;
    *(uint8_t*)0x7fff001fecdd = t587;
    *(uint8_t*)0x7fff001fecdc = t588;
    *(uint8_t*)0x7fff001fecdb = t589;
    *(uint8_t*)0x7fff001fecda = t590;
    *(uint8_t*)0x7fff001fecd9 = t591;
    *(uint64_t*)0x7fff001fecd8 = v3383;

    // 0x181143bc4: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181143bce: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181143bfa: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181143c02: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181143c13: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181143c3b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3673;

    // 0x181143c42: mov dword ptr [rcx + r14], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x181143cd2: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3827;

    // 0x181143ce1: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3844;

    // 0x181143d31: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v3929;

    // 0x181143d81: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t592;
    *(uint8_t*)0x7fff001fed66 = t593;
    *(uint8_t*)0x7fff001fed65 = t594;
    *(uint8_t*)0x7fff001fed64 = t595;
    *(uint8_t*)0x7fff001fed63 = t596;
    *(uint8_t*)0x7fff001fed62 = t597;
    *(uint8_t*)0x7fff001fed61 = t598;
    *(uint64_t*)0x7fff001fed60 = v4024;

    // 0x181143e37: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v4239;

    // 0x181143e41: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t599;
    *(uint8_t*)0x7fff001fed46 = t600;
    *(uint8_t*)0x7fff001fed45 = t601;
    *(uint8_t*)0x7fff001fed44 = t602;
    *(uint8_t*)0x7fff001fed43 = t603;
    *(uint8_t*)0x7fff001fed42 = t604;
    *(uint8_t*)0x7fff001fed41 = t605;
    *(uint64_t*)0x7fff001fed40 = v4254;

    // 0x181143e97: cmp r9, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x181143ea2: and ecx, esi
    *(bytes<0>*)<sym> = t607;

    // 0x181143ea4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t608;
    *(uint8_t*)0x7fff001fedc6 = t609;
    *(uint8_t*)0x7fff001fedc5 = t610;
    *(uint8_t*)0x7fff001fedc4 = t611;
    *(uint8_t*)0x7fff001fedc3 = t612;
    *(uint8_t*)0x7fff001fedc2 = t613;
    *(uint8_t*)0x7fff001fedc1 = t614;
    *(uint64_t*)0x7fff001fedc0 = v4371;

    // 0x181143eb6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x53f250de20690607;

    // 0x181143ec9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x53f250de20690608;

    // 0x181143f63: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t615;
    *(uint8_t*)0x7fff001fed7e = t616;
    *(uint8_t*)0x7fff001fed7d = t617;
    *(uint8_t*)0x7fff001fed7c = t618;
    *(uint8_t*)0x7fff001fed7b = t619;
    *(uint8_t*)0x7fff001fed7a = t620;
    *(uint8_t*)0x7fff001fed79 = t621;
    *(uint64_t*)0x7fff001fed78 = v4579;

    // 0x181143fa9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t622;
    *(uint8_t*)0x7fff001fed76 = t623;
    *(uint8_t*)0x7fff001fed75 = t624;
    *(uint8_t*)0x7fff001fed74 = t625;
    *(uint8_t*)0x7fff001fed73 = t626;
    *(uint8_t*)0x7fff001fed72 = t627;
    *(uint8_t*)0x7fff001fed71 = t628;
    *(uint64_t*)0x7fff001fed70 = v4659;

    // 0x181143fca: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t629;
    *(uint8_t*)0x7fff001fed86 = t630;
    *(uint8_t*)0x7fff001fed85 = t631;
    *(uint8_t*)0x7fff001fed84 = t632;
    *(uint8_t*)0x7fff001fed83 = t633;
    *(uint8_t*)0x7fff001fed82 = t634;
    *(uint8_t*)0x7fff001fed81 = t635;
    *(uint64_t*)0x7fff001fed80 = v4699;

    // 0x181143fd9: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4728;

    // 0x181144002: and ecx, edx
    *(bytes<0>*)<sym> = t636;

    // 0x181144007: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t637;
    *(uint8_t*)0x7fff001fedbe = t638;
    *(uint8_t*)0x7fff001fedbd = t639;
    *(uint8_t*)0x7fff001fedbc = t640;
    *(uint8_t*)0x7fff001fedbb = t641;
    *(uint8_t*)0x7fff001fedba = t642;
    *(uint8_t*)0x7fff001fedb9 = t643;
    *(uint64_t*)0x7fff001fedb8 = v4776;

    // 0x18114403a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t644;
    *(uint8_t*)0x7fff001fed4e = t645;
    *(uint8_t*)0x7fff001fed4d = t646;
    *(uint8_t*)0x7fff001fed4c = t647;
    *(uint8_t*)0x7fff001fed4b = t648;
    *(uint8_t*)0x7fff001fed4a = t649;
    *(uint8_t*)0x7fff001fed49 = t650;
    *(uint64_t*)0x7fff001fed48 = v4847;

    // 0x1811440b9: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2815;

    // 0x1811440d6: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1811440ea: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5075;

    // 0x181144101: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf846a3464a3fbe5;

    // 0x18114410b: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5116;

    // 0x18114414b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8fae59c11df34e94;

    // 0x18114419b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x17710e014fb22d3e;

    // 0x1811441e4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5368;

    // 0x1811441ee: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t651;
    *(uint8_t*)0x7fff001fee0e = t652;
    *(uint8_t*)0x7fff001fee0d = t653;
    *(uint8_t*)0x7fff001fee0c = t654;
    *(uint8_t*)0x7fff001fee0b = t655;
    *(uint8_t*)0x7fff001fee0a = t656;
    *(uint8_t*)0x7fff001fee09 = t657;
    *(uint64_t*)0x7fff001fee08 = v5088;

    // 0x181144275: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5558;

    // 0x18114428a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9471fd2795ca6000;

    // 0x1811442cc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x94884a3d41d0df35;

    // 0x1811442d5: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5669;

    // 0x1811442e9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4960;

    // 0x181144324: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5a9fe45d51ac5b70;

    // 0x181144391: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5922;

    // 0x18114439b: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t658;
    *(uint8_t*)0x7fff001fed8e = t659;
    *(uint8_t*)0x7fff001fed8d = t660;
    *(uint8_t*)0x7fff001fed8c = t661;
    *(uint8_t*)0x7fff001fed8b = t662;
    *(uint8_t*)0x7fff001fed8a = t663;
    *(uint8_t*)0x7fff001fed89 = t664;
    *(uint64_t*)0x7fff001fed88 = v5944;

    // 0x1811443e5: mov qword ptr [rbx + rax], r9
    *(uint8_t*)0x7fff001ff05f = t665;
    *(uint8_t*)0x7fff001ff05e = t666;
    *(uint8_t*)0x7fff001ff05d = t667;
    *(uint8_t*)0x7fff001ff05c = t668;
    *(uint8_t*)0x7fff001ff05b = t669;
    *(uint8_t*)0x7fff001ff05a = t670;
    *(uint8_t*)0x7fff001ff059 = t671;
    *(uint64_t*)0x7fff001ff058 = v6007;

    // 0x18114444c: movzx eax, dl
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x18114446c: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v5952;

    // 0x18114446f: mov qword ptr [r9 + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = t681;
    *(uint8_t*)0x7fff001fee6e = t682;
    *(uint8_t*)0x7fff001fee6d = t683;
    *(uint8_t*)0x7fff001fee6c = t684;
    *(uint8_t*)0x7fff001fee6b = t685;
    *(uint8_t*)0x7fff001fee6a = t686;
    *(uint8_t*)0x7fff001fee69 = t687;
    *(uint64_t*)0x7fff001fee68 = v6179;

    // 0x181144473: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t688;
    *(uint8_t*)0x7fff001fee76 = t689;
    *(uint8_t*)0x7fff001fee75 = t690;
    *(uint8_t*)0x7fff001fee74 = t691;
    *(uint8_t*)0x7fff001fee73 = t692;
    *(uint8_t*)0x7fff001fee72 = t693;
    *(uint8_t*)0x7fff001fee71 = t694;
    *(uint64_t*)0x7fff001fee70 = v6187;

    // 0x18114448c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6244;

    // 0x1811444a1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6273;

    // 0x1811444b9: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t695;
    *(uint8_t*)0x7fff001fee7e = t696;
    *(uint8_t*)0x7fff001fee7d = t697;
    *(uint8_t*)0x7fff001fee7c = t698;
    *(uint8_t*)0x7fff001fee7b = t699;
    *(uint8_t*)0x7fff001fee7a = t700;
    *(uint8_t*)0x7fff001fee79 = t701;
    *(uint64_t*)0x7fff001fee78 = v6313;

    // 0x181144538: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t702;
    *(uint8_t*)0x7fff001fedfe = t703;
    *(uint8_t*)0x7fff001fedfd = t704;
    *(uint8_t*)0x7fff001fedfc = t705;
    *(uint8_t*)0x7fff001fedfb = t706;
    *(uint8_t*)0x7fff001fedfa = t707;
    *(uint8_t*)0x7fff001fedf9 = t708;
    *(uint64_t*)0x7fff001fedf8 = v6425;

    // 0x181144540: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t709;
    *(uint8_t*)0x7fff001fee26 = t710;
    *(uint8_t*)0x7fff001fee25 = t711;
    *(uint8_t*)0x7fff001fee24 = t712;
    *(uint8_t*)0x7fff001fee23 = t713;
    *(uint8_t*)0x7fff001fee22 = t714;
    *(uint8_t*)0x7fff001fee21 = t715;
    *(uint64_t*)0x7fff001fee20 = v6440;

    // 0x181144566: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t716;
    *(uint8_t*)0x7fff001fee06 = t717;
    *(uint8_t*)0x7fff001fee05 = t718;
    *(uint8_t*)0x7fff001fee04 = t719;
    *(uint8_t*)0x7fff001fee03 = t720;
    *(uint8_t*)0x7fff001fee02 = t721;
    *(uint8_t*)0x7fff001fee01 = t722;
    *(uint64_t*)0x7fff001fee00 = v6471;

    // 0x1811445f9: mov qword ptr [rdi + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t723;
    *(uint8_t*)0x7fff001feebe = t724;
    *(uint8_t*)0x7fff001feebd = t725;
    *(uint8_t*)0x7fff001feebc = t726;
    *(uint8_t*)0x7fff001feebb = t727;
    *(uint8_t*)0x7fff001feeba = t728;
    *(uint8_t*)0x7fff001feeb9 = t729;
    *(uint64_t*)0x7fff001feeb8 = v6647;

    // 0x181144619: mov qword ptr [rdi + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t730;
    *(uint8_t*)0x7fff001feec6 = t731;
    *(uint8_t*)0x7fff001feec5 = t732;
    *(uint8_t*)0x7fff001feec4 = t733;
    *(uint8_t*)0x7fff001feec3 = t734;
    *(uint8_t*)0x7fff001feec2 = t735;
    *(uint8_t*)0x7fff001feec1 = t736;
    *(uint64_t*)0x7fff001feec0 = v6692;

    // 0x181144649: mov qword ptr [rdi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v6745;

    // 0x1811446b5: mov qword ptr [rdi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t737;
    *(uint8_t*)0x7fff001fef0e = t738;
    *(uint8_t*)0x7fff001fef0d = t739;
    *(uint8_t*)0x7fff001fef0c = t740;
    *(uint8_t*)0x7fff001fef0b = t741;
    *(uint8_t*)0x7fff001fef0a = t742;
    *(uint8_t*)0x7fff001fef09 = t743;
    *(uint64_t*)0x7fff001fef08 = v6866;

    // 0x1811446d4: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6903;

    // 0x18114471d: mov qword ptr [rdi + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7002;

    // 0x181144758: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t744;
    *(uint8_t*)0x7fff001fefde = t745;
    *(uint8_t*)0x7fff001fefdd = t746;
    *(uint8_t*)0x7fff001fefdc = t747;
    *(uint8_t*)0x7fff001fefdb = t748;
    *(uint8_t*)0x7fff001fefda = t749;
    *(uint8_t*)0x7fff001fefd9 = t750;
    *(uint64_t*)0x7fff001fefd8 = v7075;

    // 0x18114476d: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t751;
    *(uint8_t*)0x7fff001fefe6 = t752;
    *(uint8_t*)0x7fff001fefe5 = t753;
    *(uint8_t*)0x7fff001fefe4 = t754;
    *(uint8_t*)0x7fff001fefe3 = t755;
    *(uint8_t*)0x7fff001fefe2 = t756;
    *(uint8_t*)0x7fff001fefe1 = t757;
    *(uint64_t*)0x7fff001fefe0 = v7096;

    // 0x181144788: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t758;
    *(uint8_t*)0x7fff001fefee = t759;
    *(uint8_t*)0x7fff001fefed = t760;
    *(uint8_t*)0x7fff001fefec = t761;
    *(uint8_t*)0x7fff001fefeb = t762;
    *(uint8_t*)0x7fff001fefea = t763;
    *(uint8_t*)0x7fff001fefe9 = t764;
    *(uint64_t*)0x7fff001fefe8 = v7127;

    // 0x1811447c2: mov qword ptr [r13 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x1811447cd: mov qword ptr [r13 + 0x1b8], rdx
    *(uint8_t*)0x7fff001fefff = t765;
    *(uint8_t*)0x7fff001feffe = t766;
    *(uint8_t*)0x7fff001feffd = t767;
    *(uint8_t*)0x7fff001feffc = t768;
    *(uint8_t*)0x7fff001feffb = t769;
    *(uint8_t*)0x7fff001feffa = t770;
    *(uint8_t*)0x7fff001feff9 = t771;
    *(uint64_t*)0x7fff001feff8 = v7182;

    // 0x1815eaad4: push rbp
    *(uint8_t*)0x7fff001fee37 = t772;
    *(uint8_t*)0x7fff001fee36 = t773;
    *(uint8_t*)0x7fff001fee35 = t774;
    *(uint8_t*)0x7fff001fee34 = t775;
    *(uint8_t*)0x7fff001fee33 = t776;
    *(uint8_t*)0x7fff001fee32 = t777;
    *(uint8_t*)0x7fff001fee31 = t778;
    *(uint64_t*)0x7fff001fee30 = v7338;

    // 0x1815eab01: mov qword ptr [rbp - 0x238], r9
    *(uint8_t*)0x7fff001febff = t779;
    *(uint8_t*)0x7fff001febfe = t780;
    *(uint8_t*)0x7fff001febfd = t781;
    *(uint8_t*)0x7fff001febfc = t782;
    *(uint8_t*)0x7fff001febfb = t783;
    *(uint8_t*)0x7fff001febfa = t784;
    *(uint8_t*)0x7fff001febf9 = t785;
    *(uint64_t*)0x7fff001febf8 = v7365;

    // 0x1815eab35: cmp r13, rsi
    *(bytes<0>*)<sym> = t786;

    // 0x1815eab38: setb byte ptr [rbp - 0x21]
    *(uint8_t*)0x7fff001fee0f = t787;
    *(uint8_t*)0x7fff001fee0f = t787;

    // 0x1815eab49: cmp r13, rsi
    *(bytes<0>*)<sym> = t788;

    // 0x1815eaba3: mov qword ptr [rbp - 0x398], r8
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v7367;

    // 0x1815eabd9: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7436;

    // 0x1815eac52: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7656;

    // 0x1815eac78: mov qword ptr [rbp - 0x198], r14
    *(uint64_t*)0x7fff001fec98 = v7608;

    // 0x1815eac97: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7c93ea81d7bf8b24;

    // 0x1815eac9e: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v7834;

    // 0x1815eacbc: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7865;

    // 0x1815eacd6: mov qword ptr [rbp - 0x370], rdi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v7894;

    // 0x1815eace8: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7923;

    // 0x1815ead02: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x1;
    *(uint8_t*)0x7fff001fea83 = 0x7f;
    *(uint8_t*)0x7fff001fea82 = 0xff;
    *(uint8_t*)0x7fff001fea81 = 0xb6;
    *(uint64_t*)0x7fff001fea80 = v7947;

    // 0x1815ead0e: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v7966;

    // 0x1815ead19: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = t789;
    *(uint8_t*)0x7fff001feb8e = t790;
    *(uint8_t*)0x7fff001feb8d = t791;
    *(uint8_t*)0x7fff001feb8c = t792;
    *(uint8_t*)0x7fff001feb8b = t793;
    *(uint8_t*)0x7fff001feb8a = t794;
    *(uint8_t*)0x7fff001feb89 = t795;
    *(uint64_t*)0x7fff001feb88 = v7979;

    // 0x1815ead25: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v7992;

    // 0x1815ead31: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = t796;
    *(uint8_t*)0x7fff001feabe = t797;
    *(uint8_t*)0x7fff001feabd = t798;
    *(uint8_t*)0x7fff001feabc = t799;
    *(uint8_t*)0x7fff001feabb = t800;
    *(uint8_t*)0x7fff001feaba = t801;
    *(uint8_t*)0x7fff001feab9 = t802;
    *(uint64_t*)0x7fff001feab8 = v8005;

    // 0x1815ead3d: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = t803;
    *(uint8_t*)0x7fff001feab6 = t804;
    *(uint8_t*)0x7fff001feab5 = t805;
    *(uint8_t*)0x7fff001feab4 = t806;
    *(uint8_t*)0x7fff001feab3 = t807;
    *(uint8_t*)0x7fff001feab2 = t808;
    *(uint8_t*)0x7fff001feab1 = t809;
    *(uint64_t*)0x7fff001feab0 = v8018;

    // 0x1815ead4c: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v8031;

    // 0x1815ead63: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = t810;
    *(uint8_t*)0x7fff001feaae = t811;
    *(uint8_t*)0x7fff001feaad = t812;
    *(uint8_t*)0x7fff001feaac = t813;
    *(uint8_t*)0x7fff001feaab = t814;
    *(uint8_t*)0x7fff001feaaa = t815;
    *(uint8_t*)0x7fff001feaa9 = t816;
    *(uint64_t*)0x7fff001feaa8 = v8046;

    // 0x1815ead72: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = t817;
    *(uint8_t*)0x7fff001feb96 = t818;
    *(uint8_t*)0x7fff001feb95 = t819;
    *(uint8_t*)0x7fff001feb94 = t820;
    *(uint8_t*)0x7fff001feb93 = t821;
    *(uint8_t*)0x7fff001feb92 = t822;
    *(uint8_t*)0x7fff001feb91 = t823;
    *(uint64_t*)0x7fff001feb90 = v8059;

    // 0x1815ead81: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v8072;

    // 0x1815ead90: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t824;
    *(uint8_t*)0x7fff001fed36 = t825;
    *(uint8_t*)0x7fff001fed35 = t826;
    *(uint8_t*)0x7fff001fed34 = t827;
    *(uint8_t*)0x7fff001fed33 = t828;
    *(uint8_t*)0x7fff001fed32 = t829;
    *(uint8_t*)0x7fff001fed31 = t830;
    *(uint64_t*)0x7fff001fed30 = v8085;

    // 0x1815ead9f: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8098;

    // 0x1815eadae: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8111;

    // 0x1815eadbd: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = t831;
    *(uint8_t*)0x7fff001feb9e = t832;
    *(uint8_t*)0x7fff001feb9d = t833;
    *(uint8_t*)0x7fff001feb9c = t834;
    *(uint8_t*)0x7fff001feb9b = t835;
    *(uint8_t*)0x7fff001feb9a = t836;
    *(uint8_t*)0x7fff001feb99 = t837;
    *(uint64_t*)0x7fff001feb98 = v8124;

    // 0x1815eadcc: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v8137;

    // 0x1815eade3: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v8152;

    // 0x1815eae10: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v8180;

    // 0x1815eae17: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v8044;

    // 0x1815eae4f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t838;
    *(uint8_t*)0x7fff001fecce = t839;
    *(uint8_t*)0x7fff001feccd = t840;
    *(uint8_t*)0x7fff001feccc = t841;
    *(uint8_t*)0x7fff001feccb = t842;
    *(uint8_t*)0x7fff001fecca = t843;
    *(uint8_t*)0x7fff001fecc9 = t844;
    *(uint64_t*)0x7fff001fecc8 = v8246;

    // 0x1815eae72: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t845;
    *(uint8_t*)0x7fff001fec86 = t846;
    *(uint8_t*)0x7fff001fec85 = t847;
    *(uint8_t*)0x7fff001fec84 = t848;
    *(uint8_t*)0x7fff001fec83 = t849;
    *(uint8_t*)0x7fff001fec82 = t850;
    *(uint8_t*)0x7fff001fec81 = t851;
    *(uint64_t*)0x7fff001fec80 = v8292;

    // 0x1815eae80: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t852;
    *(uint8_t*)0x7fff001fec8e = t853;
    *(uint8_t*)0x7fff001fec8d = t854;
    *(uint8_t*)0x7fff001fec8c = t855;
    *(uint8_t*)0x7fff001fec8b = t856;
    *(uint8_t*)0x7fff001fec8a = t857;
    *(uint8_t*)0x7fff001fec89 = t858;
    *(uint64_t*)0x7fff001fec88 = v8309;

    // 0x1815eaeb2: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eaeb9: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eaec8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8435;

    // 0x1815eaee6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8472;

    // 0x1815eaeed: mov eax, r13d
    *(bytes<0>*)<sym> = t859;

    // 0x1815eaef3: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t860;
    *(uint8_t*)0x7fff001feda6 = t861;
    *(uint8_t*)0x7fff001feda5 = t862;
    *(uint8_t*)0x7fff001feda4 = t863;
    *(uint8_t*)0x7fff001feda3 = t864;
    *(uint8_t*)0x7fff001feda2 = t865;
    *(uint8_t*)0x7fff001feda1 = t866;
    *(uint64_t*)0x7fff001feda0 = v7394;

    // 0x1815eaf01: mov r13d, eax
    *(bytes<0>*)<sym> = t867;

    // 0x1815eaf13: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v8550;

    // 0x1815eaf2f: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v8468;

    // 0x1815eaf39: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eaf43: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eaf52: cmp ax, si
    *(bytes<0>*)<sym> = 0x101;

    // 0x1815eaf58: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1815eaf6d: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v8570;

    // 0x1815eb088: mov dword ptr [rbp - 0x34], r14d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1815eb09c: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1815eb09f: mov eax, r8d
    *(bytes<0>*)<sym> = t868;

    // 0x1815eb0a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t869;
    *(uint8_t*)0x7fff001fee1e = t870;
    *(uint8_t*)0x7fff001fee1d = t871;
    *(uint8_t*)0x7fff001fee1c = t872;
    *(uint8_t*)0x7fff001fee1b = t873;
    *(uint8_t*)0x7fff001fee1a = t874;
    *(uint8_t*)0x7fff001fee19 = t875;
    *(uint64_t*)0x7fff001fee18 = v9134;

    // 0x1815eb0be: mov r10d, eax
    *(bytes<0>*)<sym> = t876;

    // 0x1815eb0e1: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1815eb0ea: mov qword ptr [rbp - 0x358], r12
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x7f;
    *(uint8_t*)0x7fff001feadc = 0xff;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x1f;
    *(uint8_t*)0x7fff001fead9 = 0xee;
    *(uint64_t*)0x7fff001fead8 = v7212;

    // 0x1815eb0fb: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1815eb10f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v9299;

    // 0x1815eb131: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v8353;

    // 0x1815eb138: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9368;

    // 0x1815eb157: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb15d: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb17c: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9477;

    // 0x1815eb18b: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9504;

    // 0x1815eb1b5: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb1bb: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9466;

    // 0x1815eb1ce: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb1e0: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb1ea: mov dword ptr [rbp - 0x274], esi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x1815eb1ff: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v9677;

    // 0x1815eb34d: mov eax, r15d
    *(bytes<0>*)<sym> = t877;

    // 0x1815eb365: mov edx, eax
    *(bytes<0>*)<sym> = t878;

    // 0x1815eb370: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10091;

    // 0x1815eb397: cmp ax, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x1815eb3b3: add ecx, -0x6b
    *(bytes<0>*)<sym> = t879;

    // 0x1815eb3b6: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t880;
    *(uint8_t*)0x7fff001fedb2 = t881;
    *(uint8_t*)0x7fff001fedb1 = t882;
    *(uint32_t*)0x7fff001fedb0 = v10281;

    // 0x1815eb3c2: mov eax, ecx
    *(bytes<0>*)<sym> = t883;

    // 0x1815eb4c6: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1815eb4d5: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = t884;
    *(uint8_t*)0x7fff001fee2d = t884;

    // 0x1815eb546: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10831;

    // 0x1815eb577: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10898;

    // 0x1815eb581: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10916;

    // 0x1815eb598: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v10948;

    // 0x1815eb5b3: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb5b9: mov byte ptr [rbp - 0x63], dil
    *(uint8_t*)0x7fff001fedcd = 0x0;

    // 0x1815eb5c1: mov qword ptr [rbp - 0x1f0], r10
    *(uint64_t*)0x7fff001fec40 = v11009;

    // 0x1815eb5c8: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb5cd: mov qword ptr [rbp - 0x1a0], r9
    *(uint64_t*)0x7fff001fec90 = v11036;

    // 0x1815eb5f1: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v11092;

    // 0x1815eb610: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11133;

    // 0x1815eb621: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v11162;

    // 0x1815eb643: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb64f: mov qword ptr [rbp - 0x340], r8
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v11227;

    // 0x1815eb667: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb66e: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x1815eb673: mov dword ptr [rbp - 0x26c], ecx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x1815eb67d: mov dword ptr [rbp - 0x270], edi
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1815eb7a3: mov qword ptr [rbp - 0x280], r15
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v11361;

    // 0x1815eb7c3: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815eb7d2: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v11768;

    // 0x1815eb7f3: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1815eb804: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11837;

    // 0x1815eb838: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v11908;

    // 0x1815eb849: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb84f: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb870: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v12012;

    // 0x1815eb884: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v12042;

    // 0x1815eb899: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v12075;

    // 0x1815eb8bf: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb8d0: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815eb8e0: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x1815eb8e8: mov dword ptr [rbp - 0x268], edx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x1815eba29: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12302;

    // 0x1815eba34: mov byte ptr [rbp - 0x5f], r12b
    *(uint8_t*)0x7fff001fedd1 = 0x0;

    // 0x1815eba3f: mov edx, r10d
    *(bytes<0>*)<sym> = t885;

    // 0x1815eba7f: mov edi, edx
    *(bytes<0>*)<sym> = t886;

    // 0x1815ebaa7: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ebab4: mov esi, r10d
    *(bytes<0>*)<sym> = t885;

    // 0x1815ebacb: mov eax, ecx
    *(bytes<0>*)<sym> = t887;

    // 0x1815ebb82: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13083;

    // 0x1815ebb92: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = t888;
    *(uint8_t*)0x7fff001fee2c = t888;

    // 0x1815ebc28: mov qword ptr [rbp - 0x230], rax
    *(uint64_t*)0x7fff001fec00 = v13304;

    // 0x1815ebcc0: mov byte ptr [rbp - 0x1e0], r9b
    *(uint8_t*)0x7fff001fec50 = 0x0;

    // 0x1815ebce8: movzx ecx, byte ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t889;
    *(bytes<0>*)<sym> = t890;

    // 0x1815ebcec: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t891;
    *(uint8_t*)0x7fff001fed4e = t892;
    *(uint8_t*)0x7fff001fed4d = t893;
    *(uint8_t*)0x7fff001fed4c = t894;
    *(uint8_t*)0x7fff001fed4b = t895;
    *(uint8_t*)0x7fff001fed4a = t896;
    *(uint8_t*)0x7fff001fed49 = t897;
    *(uint64_t*)0x7fff001fed48 = v13576;

    // 0x1815ebcf3: and ecx, 1
    *(bytes<0>*)<sym> = t898;

    // 0x1815ebd05: sub r8d, eax
    *(bytes<0>*)<sym> = t899;

    // 0x1815ebd10: mov ecx, eax
    *(bytes<0>*)<sym> = t900;

    // 0x1815ebd12: mov edx, eax
    *(bytes<0>*)<sym> = t900;

    // 0x1815ebd4d: mov dword ptr [rbp - 0x1d8], r15d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1815ebd57: mov dword ptr [rbp - 0x1d0], r10d
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1815ebd5e: and r8d, eax
    *(bytes<0>*)<sym> = t901;

    // 0x1815ebd61: mov dword ptr [rbp - 0xe0], r8d
    *(uint8_t*)0x7fff001fed53 = t902;
    *(uint8_t*)0x7fff001fed52 = t903;
    *(uint8_t*)0x7fff001fed51 = t904;
    *(uint32_t*)0x7fff001fed50 = v13764;

    // 0x1815ebd83: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x1815ebd94: mov qword ptr [rbp - 0x348], rsi
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v13828;

    // 0x1815ebd9e: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v13846;

    // 0x1815ebdbd: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ebdbf: mov byte ptr [rbp - 0x62], bl
    *(uint8_t*)0x7fff001fedce = 0x0;

    // 0x1815ebdc9: mov byte ptr [rbp - 0x61], dil
    *(uint8_t*)0x7fff001fedcf = 0x0;

    // 0x1815ebdcd: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ebdd2: mov dword ptr [rbp - 0x134], esi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1815ebdf2: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v13975;

    // 0x1815ebdfe: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14001;

    // 0x1815ebe30: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ebe41: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v14088;

    // 0x1815ebe58: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ebe5f: cmp si, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x1815ebe66: mov dword ptr [rbp - 0x264], eax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x1815ebfb0: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1815ebfda: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1815ebff4: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1815ec00a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t869;
    *(uint8_t*)0x7fff001fee1e = t870;
    *(uint8_t*)0x7fff001fee1d = t871;
    *(uint8_t*)0x7fff001fee1c = t872;
    *(uint8_t*)0x7fff001fee1b = t873;
    *(uint8_t*)0x7fff001fee1a = t874;
    *(uint8_t*)0x7fff001fee19 = t875;
    *(uint64_t*)0x7fff001fee18 = v14659;

    // 0x1815ec011: mov esi, r11d
    *(bytes<0>*)<sym> = t905;

    // 0x1815ec061: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec066: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec06c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v14818;

    // 0x1815ec07b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14846;

    // 0x1815ec0be: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v14879;

    // 0x1815ec0cd: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec0d3: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec0e3: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x101;

    // 0x1815ec0e7: mov dword ptr [rbp - 0x25c], r8d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x1815ec0f2: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x1815ec1ab: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15240;

    // 0x1815ec238: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v15260;

    // 0x1815ec259: mov eax, r10d
    *(bytes<0>*)<sym> = t906;

    // 0x1815ec269: mov edx, eax
    *(bytes<0>*)<sym> = t907;

    // 0x1815ec292: mov byte ptr [rbp - 0x5e], bl
    *(uint8_t*)0x7fff001fedd2 = 0x0;

    // 0x1815ec2b5: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec36e: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1815ec374: mov r12d, r10d
    *(bytes<0>*)<sym> = t906;

    // 0x1815ec499: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1815ec4bf: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v16258;

    // 0x1815ec501: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec50e: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v16360;

    // 0x1815ec527: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec52a: mov dword ptr [rbp - 0x254], ecx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x1815ec534: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec53b: mov dword ptr [rbp - 0x258], eax
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x1815ec679: mov qword ptr [rbp - 0x318], r15
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v16646;

    // 0x1815ec696: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16852;

    // 0x1815ec6bf: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v16920;

    // 0x1815ec6e9: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x1815ec722: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec727: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec72d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v17066;

    // 0x1815ec73c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17094;

    // 0x1815ec755: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v17127;

    // 0x1815ec782: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec792: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec7a2: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x1815ec7a9: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x1815ec917: cmp bl, byte ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec931: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ec937: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v17746;

    // 0x1815ec947: mov ecx, r15d
    *(bytes<0>*)<sym> = t908;

    // 0x1815ec94f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17774;

    // 0x1815ec97b: mov ecx, r10d
    *(bytes<0>*)<sym> = t909;

    // 0x1815ec98d: mov ebx, ecx
    *(bytes<0>*)<sym> = t910;

    // 0x1815ec9c0: cmp cx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x1815ec9cd: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v17971;

    // 0x1815ec9e1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17993;

    // 0x1815ec9e8: mov eax, r10d
    *(bytes<0>*)<sym> = t909;

    // 0x1815ec9f8: mov ecx, eax
    *(bytes<0>*)<sym> = t911;

    // 0x1815ec9fd: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17479;

    // 0x1815eca11: mov r12d, ecx
    *(bytes<0>*)<sym> = t912;

    // 0x1815eca1a: mov r10d, ecx
    *(bytes<0>*)<sym> = t912;

    // 0x1815eca2d: mov ecx, r15d
    *(bytes<0>*)<sym> = t908;

    // 0x1815ecb6a: mov eax, r10d
    *(bytes<0>*)<sym> = t913;

    // 0x1815ecb84: mov r13d, edx
    *(bytes<0>*)<sym> = t914;

    // 0x1815ecbba: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1815ecbc6: cmp word ptr [rbp - 0x1d8], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ecc4e: mov eax, r10d
    *(bytes<0>*)<sym> = t913;

    // 0x1815ecc8c: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1815ecc9b: cmp word ptr [rbp - 0xe0], di
    *(bytes<0>*)<sym> = t915;

    // 0x1815ecce4: mov eax, r10d
    *(bytes<0>*)<sym> = t913;

    // 0x1815eccea: mov r8d, eax
    *(bytes<0>*)<sym> = t916;

    // 0x1815ecd1e: mov eax, r10d
    *(bytes<0>*)<sym> = t913;

    // 0x1815ecd30: add r13d, r15d
    *(bytes<0>*)<sym> = t917;

    // 0x1815ecd33: sub r11d, r13d
    *(bytes<0>*)<sym> = t918;

    // 0x1815ecd39: shl r11d, 0xe
    *(bytes<0>*)<sym> = t919;

    // 0x1815ecd3d: add r11d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t920;

    // 0x1815ecd59: and ecx, edx
    *(bytes<0>*)<sym> = t921;

    // 0x1815ecd62: cmp word ptr [rbp - 0x10], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ecd6b: test dword ptr [rbp - 0x20], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ecd7c: cmp cx, r12w
    *(bytes<0>*)<sym> = t922;

    // 0x1815ecd83: test r13d, 0x3fff
    *(bytes<0>*)<sym> = t923;

    // 0x1815ecda8: movzx eax, bl
    *(bytes<0>*)<sym> = t924;
    *(bytes<0>*)<sym> = t925;

    // 0x1815ecdab: shl eax, 0x1c
    *(bytes<0>*)<sym> = t926;

    // 0x1815ecdb3: and r11d, ecx
    *(bytes<0>*)<sym> = t927;

    // 0x1815ecdb6: or r11d, eax
    *(bytes<0>*)<sym> = t928;

    // 0x1815ecdc7: mov dword ptr [rax + rcx], r11d
    *(uint8_t*)0x7fff001fea63 = t929;
    *(uint8_t*)0x7fff001fea62 = t930;
    *(uint8_t*)0x7fff001fea61 = t931;
    *(uint32_t*)0x7fff001fea60 = v19400;

    // 0x1815ecdec: cmp rdi, rcx
    *(bytes<0>*)<sym> = t932;

    // 0x1815ece10: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19447;

    // 0x1815ece17: movzx edx, dl
    *(bytes<0>*)<sym> = t933;
    *(bytes<0>*)<sym> = t934;

    // 0x1815ecefd: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xf7;
    *(uint8_t*)0x7fff001fee15 = 0xa7;
    *(uint8_t*)0x7fff001fee14 = 0x12;
    *(uint8_t*)0x7fff001fee13 = 0x70;
    *(uint8_t*)0x7fff001fee12 = 0x1d;
    *(uint8_t*)0x7fff001fee11 = 0x76;
    *(uint64_t*)0x7fff001fee10 = v19667;

    // 0x1815ecf67: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ecf74: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19870;

    // 0x1815ecfd7: cmp r14d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ecff3: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed02b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x5;
    *(uint64_t*)0x7fff001fee00 = v19758;

    // 0x1815ed063: mov qword ptr [rbp - 0x1a0], r9
    *(uint64_t*)0x7fff001fec90 = v19938;

    // 0x1815ed073: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v20205;

    // 0x1815ed07b: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t935;
    *(uint8_t*)0x7fff001fedf6 = t936;
    *(uint8_t*)0x7fff001fedf5 = t937;
    *(uint8_t*)0x7fff001fedf4 = t938;
    *(uint8_t*)0x7fff001fedf3 = t939;
    *(uint8_t*)0x7fff001fedf2 = t940;
    *(uint8_t*)0x7fff001fedf1 = t941;
    *(uint64_t*)0x7fff001fedf0 = v20224;

    // 0x1815ed089: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v20251;

    // 0x1815ed091: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t942;
    *(uint8_t*)0x7fff001fedee = t943;
    *(uint8_t*)0x7fff001feded = t944;
    *(uint8_t*)0x7fff001fedec = t945;
    *(uint8_t*)0x7fff001fedeb = t946;
    *(uint8_t*)0x7fff001fedea = t947;
    *(uint8_t*)0x7fff001fede9 = t948;
    *(uint64_t*)0x7fff001fede8 = v20270;

    // 0x1815ed099: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v20285;

    // 0x1815ed0c2: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x1815ed0c8: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1815ed0d4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20324;

    // 0x1815ed0f0: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v19517;

    // 0x1815ed0fb: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1815ed122: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v20495;

    // 0x1815ed136: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v19976;

    // 0x1815ed141: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed151: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed174: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed18f: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed195: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed1bb: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed1c5: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed1fb: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v20829;

    // 0x1815ed204: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v20848;

    // 0x1815ed212: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed219: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed227: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed239: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v20935;

    // 0x1815ed244: mov dword ptr [rbp - 0x188], esi
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1815ed251: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed25b: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed3ba: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v21428;

    // 0x1815ed3cc: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t949;
    *(uint8_t*)0x7fff001fec1e = t950;
    *(uint8_t*)0x7fff001fec1d = t951;
    *(uint8_t*)0x7fff001fec1c = t952;
    *(uint8_t*)0x7fff001fec1b = t929;
    *(uint8_t*)0x7fff001fec1a = t930;
    *(uint8_t*)0x7fff001fec19 = t931;
    *(uint64_t*)0x7fff001fec18 = v21445;

    // 0x1815ed3db: movzx eax, word ptr [rdx + rax]
    *(bytes<0>*)<sym> = t953;
    *(bytes<0>*)<sym> = t954;

    // 0x1815ed3df: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t955;
    *(uint8_t*)0x7fff001fec16 = t956;
    *(uint8_t*)0x7fff001fec15 = t957;
    *(uint8_t*)0x7fff001fec14 = t958;
    *(uint8_t*)0x7fff001fec13 = t959;
    *(uint8_t*)0x7fff001fec12 = t960;
    *(uint8_t*)0x7fff001fec11 = t931;
    *(uint64_t*)0x7fff001fec10 = v21464;

    // 0x1815ed452: mov ecx, edx
    *(bytes<0>*)<sym> = t961;

    // 0x1815ed460: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21601;

    // 0x1815ed51c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v21772;

    // 0x1815ed52d: mov qword ptr [rbp - 0x2d8], r9
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x7f;
    *(uint8_t*)0x7fff001feb5c = 0xff;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x1f;
    *(uint8_t*)0x7fff001feb59 = 0xea;
    *(uint64_t*)0x7fff001feb58 = v21805;

    // 0x1815ed541: mov qword ptr [rbp - 0x2d0], r10
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x7f;
    *(uint8_t*)0x7fff001feb64 = 0xff;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x1f;
    *(uint8_t*)0x7fff001feb61 = 0xea;
    *(uint64_t*)0x7fff001feb60 = v21838;

    // 0x1815ed54f: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x7f;
    *(uint8_t*)0x7fff001feb2c = 0xff;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x1f;
    *(uint8_t*)0x7fff001feb29 = 0xea;
    *(uint64_t*)0x7fff001feb28 = v21861;

    // 0x1815ed55d: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t962;
    *(uint8_t*)0x7fff001fee1e = t963;
    *(uint8_t*)0x7fff001fee1d = t964;
    *(uint8_t*)0x7fff001fee1c = t965;
    *(uint8_t*)0x7fff001fee1b = t966;
    *(uint8_t*)0x7fff001fee1a = t967;
    *(uint8_t*)0x7fff001fee19 = t968;
    *(uint64_t*)0x7fff001fee18 = v21888;

    // 0x1815ed565: mov qword ptr [rbp - 0x2c8], r11
    *(uint8_t*)0x7fff001feb6f = t969;
    *(uint8_t*)0x7fff001feb6e = t970;
    *(uint8_t*)0x7fff001feb6d = t971;
    *(uint8_t*)0x7fff001feb6c = t972;
    *(uint8_t*)0x7fff001feb6b = t973;
    *(uint8_t*)0x7fff001feb6a = t974;
    *(uint8_t*)0x7fff001feb69 = t975;
    *(uint64_t*)0x7fff001feb68 = v21903;

    // 0x1815ed573: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = t976;
    *(uint8_t*)0x7fff001fec46 = t977;
    *(uint8_t*)0x7fff001fec45 = t978;
    *(uint8_t*)0x7fff001fec44 = t979;
    *(uint8_t*)0x7fff001fec43 = t980;
    *(uint8_t*)0x7fff001fec42 = t981;
    *(uint8_t*)0x7fff001fec41 = t982;
    *(uint64_t*)0x7fff001fec40 = v21918;

    // 0x1815ed57e: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = t983;
    *(uint8_t*)0x7fff001feb76 = t984;
    *(uint8_t*)0x7fff001feb75 = t985;
    *(uint8_t*)0x7fff001feb74 = t986;
    *(uint8_t*)0x7fff001feb73 = t987;
    *(uint8_t*)0x7fff001feb72 = t988;
    *(uint8_t*)0x7fff001feb71 = t989;
    *(uint64_t*)0x7fff001feb70 = v21936;

    // 0x1815ed589: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t990;
    *(uint8_t*)0x7fff001fec96 = t991;
    *(uint8_t*)0x7fff001fec95 = t992;
    *(uint8_t*)0x7fff001fec94 = t993;
    *(uint8_t*)0x7fff001fec93 = t994;
    *(uint8_t*)0x7fff001fec92 = t995;
    *(uint8_t*)0x7fff001fec91 = t996;
    *(uint64_t*)0x7fff001fec90 = v21951;

    // 0x1815ed5a8: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v21577;

    // 0x1815ed5b3: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed5c0: cmp edx, esi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1815ed5ec: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed606: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815ed60f: cmp edi, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1815ed6b6: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v22364;

    // 0x1815ed70f: cmp r12, rax
    *(bytes<0>*)<sym> = t997;

    // 0x1815ed722: mov byte ptr [rbp - 0x5d], bl
    *(uint8_t*)0x7fff001fedd3 = t998;
    *(uint8_t*)0x7fff001fedd3 = t998;

    // 0x1815ed753: cmp rdi, rax
    *(bytes<0>*)<sym> = t999;

    // 0x1815ed75c: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v22538;

    // 0x1815ed788: mov ecx, r10d
    *(bytes<0>*)<sym> = t1000;

    // 0x1815ed78d: movzx ecx, cl
    *(bytes<0>*)<sym> = t1001;
    *(bytes<0>*)<sym> = t1002;

    // 0x1815ed790: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1003;
    *(uint8_t*)0x7fff001fedc6 = t1004;
    *(uint8_t*)0x7fff001fedc5 = t1005;
    *(uint8_t*)0x7fff001fedc4 = t1006;
    *(uint8_t*)0x7fff001fedc3 = t1007;
    *(uint8_t*)0x7fff001fedc2 = t1008;
    *(uint8_t*)0x7fff001fedc1 = t1009;
    *(uint64_t*)0x7fff001fedc0 = v22605;

    // 0x1815ed79c: mov qword ptr [r10 + rcx], r9
    *(uint8_t*)0x7fff001fea67 = t1010;
    *(uint8_t*)0x7fff001fea66 = t1011;
    *(uint8_t*)0x7fff001fea65 = t1012;
    *(uint8_t*)0x7fff001fea64 = t1013;
    *(uint8_t*)0x7fff001fea63 = t1014;
    *(uint8_t*)0x7fff001fea62 = t1015;
    *(uint8_t*)0x7fff001fea61 = t1016;
    *(uint64_t*)0x7fff001fea60 = v22227;

    // 0x1815ed7b6: cmp rdi, rax
    *(bytes<0>*)<sym> = t1017;

    // 0x1815ed7bc: mov edi, ecx
    *(bytes<0>*)<sym> = t1018;

    // 0x1815ed7be: mov dword ptr [rbp - 0x24c], ecx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = t1019;
    *(uint32_t*)0x7fff001febe4 = t1018;

    // 0x1815ed85e: and r12d, edi
    *(bytes<0>*)<sym> = t1020;

    // 0x1815ed861: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t1021;
    *(uint8_t*)0x7fff001fedc6 = t1022;
    *(uint8_t*)0x7fff001fedc5 = t1023;
    *(uint8_t*)0x7fff001fedc4 = t1024;
    *(uint8_t*)0x7fff001fedc3 = t1025;
    *(uint8_t*)0x7fff001fedc2 = t1026;
    *(uint8_t*)0x7fff001fedc1 = t1027;
    *(uint64_t*)0x7fff001fedc0 = v22845;

    // 0x1815ed86c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1028;
    *(uint8_t*)0x7fff001fee1e = t1029;
    *(uint8_t*)0x7fff001fee1d = t1030;
    *(uint8_t*)0x7fff001fee1c = t1031;
    *(uint8_t*)0x7fff001fee1b = t1032;
    *(uint8_t*)0x7fff001fee1a = t1033;
    *(uint8_t*)0x7fff001fee19 = t1034;
    *(uint64_t*)0x7fff001fee18 = v22867;

    // 0x1815ed88b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1035;
    *(uint8_t*)0x7fff001fee26 = t1036;
    *(uint8_t*)0x7fff001fee25 = t1037;
    *(uint8_t*)0x7fff001fee24 = t1038;
    *(uint8_t*)0x7fff001fee23 = t1039;
    *(uint8_t*)0x7fff001fee22 = t1040;
    *(uint8_t*)0x7fff001fee21 = t1041;
    *(uint64_t*)0x7fff001fee20 = v22910;

    // 0x1815ed896: and ecx, dword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t1042;

    // 0x1815ed89c: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t1043;
    *(uint8_t*)0x7fff001fec9e = t1044;
    *(uint8_t*)0x7fff001fec9d = t1045;
    *(uint8_t*)0x7fff001fec9c = t1046;
    *(uint8_t*)0x7fff001fec9b = t1047;
    *(uint8_t*)0x7fff001fec9a = t1048;
    *(uint8_t*)0x7fff001fec99 = t1049;
    *(uint64_t*)0x7fff001fec98 = v22932;

    // 0x1815ed8b3: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x43;
    *(uint8_t*)0x7fff001feb4e = 0x65;
    *(uint8_t*)0x7fff001feb4d = 0x5e;
    *(uint8_t*)0x7fff001feb4c = 0x29;
    *(uint8_t*)0x7fff001feb4b = 0xfc;
    *(uint8_t*)0x7fff001feb4a = 0xa1;
    *(uint8_t*)0x7fff001feb49 = 0x73;
    *(uint64_t*)0x7fff001feb48 = v22959;

    // 0x1815ed8cb: mov byte ptr [rbp - 0x5b], r8b
    *(uint8_t*)0x7fff001fedd5 = 0x0;

    // 0x1815ed8fe: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x1;
    *(uint8_t*)0x7fff001feb56 = 0xb;
    *(uint8_t*)0x7fff001feb55 = 0x1b;
    *(uint8_t*)0x7fff001feb54 = 0x64;
    *(uint8_t*)0x7fff001feb53 = 0xf0;
    *(uint8_t*)0x7fff001feb52 = 0xd2;
    *(uint8_t*)0x7fff001feb51 = 0x8a;
    *(uint64_t*)0x7fff001feb50 = v23043;

    // 0x1815ed915: mov byte ptr [rbp - 0x5c], bl
    *(uint8_t*)0x7fff001fedd4 = 0x0;

    // 0x1815ed94a: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x88;
    *(uint8_t*)0x7fff001feb7e = 0x12;
    *(uint8_t*)0x7fff001feb7d = 0x71;
    *(uint8_t*)0x7fff001feb7c = 0x16;
    *(uint8_t*)0x7fff001feb7b = 0x5e;
    *(uint8_t*)0x7fff001feb7a = 0x87;
    *(uint8_t*)0x7fff001feb79 = 0xe2;
    *(uint64_t*)0x7fff001feb78 = v23134;

    // 0x1815ed965: mov byte ptr [rbp - 0x5a], dl
    *(uint8_t*)0x7fff001fedd6 = 0x0;
```
