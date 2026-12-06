# Devirtualized pseudocode — chain driver_1403ec063

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ec063` |
| seed | `0xd357f58bd0dbe1e4` |
| insns_emulated | `1138` |
| expected_insns | `951` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1031 |
| raw mem_writes | 1305 |
| stmts after lifting | 2336 |
| constant-only writes before fold | 979 |
| constant-only writes after fold  | 979 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 630 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2977 ^ v3269)
    t2 = (v3273 * v3269)
    t3 = (v3284 >> 0x3c)
    t4 = (v3293 >> 0x20)
    t5 = (v3295 >> (zext<64>(extract<7:0>(v3286)) & 0x3f))
    t6 = (v3311 ^ v3309)
    t7 = (v3313 * v3309)
    t8 = (v3324 >> 0x3c)
    t9 = (v3333 >> 0x20)
   t10 = (v3335 >> (zext<64>(extract<7:0>(v3326)) & 0x3f))
   t11 = (v3302 ^ v3280)
   t12 = (v3349 * v3269)
   t13 = (v3342 ^ v3320)
   t14 = (v3360 * v3309)
   t15 = (v3367 ^ v3356)
   t16 = (v3378 + v3371)
   t17 = (v3390 ^ v3388)
   t18 = (v3392 * v3388)
   t19 = (v3403 >> 0x3c)
   t20 = (v3412 >> 0x20)
   t21 = (v3414 >> (zext<64>(extract<7:0>(v3405)) & 0x3f))
   t22 = (v3421 ^ v3399)
   t23 = (v3428 * v3388)
   t24 = (v3435 ^ v3356)
   t25 = (v3446 ^ v3439)
   t26 = (v3457 ^ v3455)
   t27 = (v3470 * v3455)
   t28 = (v3481 >> 0x3c)
   t29 = (v3490 >> 0x20)
   t30 = (v3492 >> (zext<64>(extract<7:0>(v3483)) & 0x3f))
   t31 = (v3499 ^ v3477)
   t32 = (v3506 * v3455)
   t33 = (v3513 ^ v3356)
   t34 = (v3524 ^ v3517)
   t35 = (v3526 | v3448)
   t36 = concat(0x0, ((v3591 == 1) ? 0x1 : 0x0))
   t37 = (v3612 ^ v3610)
   t38 = (v3614 * v3610)
   t39 = (v3625 >> 0x3c)
   t40 = (v3634 >> 0x20)
   t41 = (v3636 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t42 = (v3643 ^ v3621)
   t43 = (v3670 * v3610)
   t44 = (v3677 ^ v3356)
   t45 = concat(0x0, ((v3703 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3707)
   t47 = (v3708 * v3380)
   t48 = (v3744 ^ v3740)
   t49 = (v3746 * v3740)
   t50 = (v3757 >> 0x3c)
   t51 = (v3766 >> 0x20)
   t52 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t53 = (v3775 ^ v3753)
   t54 = (v3797 * v3740)
   t55 = (v3810 ^ v3808)
   t56 = (v3814 * v3808)
   t57 = (v3825 >> 0x3c)
   t58 = (v3834 >> 0x20)
   t59 = (v3836 >> (zext<64>(extract<7:0>(v3827)) & 0x3f))
   t60 = (v3843 ^ v3821)
   t61 = (v3850 * v3808)
   t62 = (v3857 ^ v3804)
   t63 = (v3868 ^ v3861)
   t64 = (v3879 ^ v3877)
   t65 = (v3881 * v3877)
   t66 = (v3892 >> 0x3c)
   t67 = (v3901 >> 0x20)
   t68 = (v3903 >> (zext<64>(extract<7:0>(v3894)) & 0x3f))
   t69 = (v3910 ^ v3888)
   t70 = (v3917 * v3877)
   t71 = (v3924 ^ v3804)
   t72 = (v3937 ^ v3935)
   t73 = (v3939 * v3935)
   t74 = (v3950 >> 0x3c)
   t75 = (v3959 >> 0x20)
   t76 = (v3961 >> (zext<64>(extract<7:0>(v3952)) & 0x3f))
   t77 = (v3975 ^ v3928)
   t78 = (v3977 | v3870)
   t79 = (v3968 ^ v3946)
   t80 = (v3991 * v3935)
   t81 = (v3998 ^ v3804)
   t82 = (v4009 ^ v4002)
   t83 = (v4029 - v3715)
   t84 = (v4031 + v4039)
   t85 = (v4011 | v3984)
   t86 = concat(0x0, ((v4058 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4064)
   t88 = (v4087 ^ v4085)
   t89 = (v4089 * v4085)
   t90 = (v4100 >> 0x3c)
   t91 = (v4120 >> 0x20)
   t92 = (v4122 >> (zext<64>(extract<7:0>(v4102)) & 0x3f))
   t93 = (v4129 ^ v4096)
   t94 = (v4136 * v4085)
   t95 = (v4143 ^ v3804)
   t96 = (v4049 + v3715)
   t97 = (v4162 - v4154)
   t98 = (v4172 + v4164)
   t99 = (v4184 ^ v4182)
  t100 = (v4186 * v4182)
  t101 = (v4197 >> 0x3c)
  t102 = (v4206 >> 0x20)
  t103 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
  t104 = (v4215 ^ v4193)
  t105 = (v4231 ^ v4229)
  t106 = (v4233 * v4229)
  t107 = (v4244 >> 0x3c)
  t108 = (v4253 >> 0x20)
  t109 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
  t110 = (v4222 * v4182)
  t111 = (v4262 ^ v4240)
  t112 = (v4273 * v4229)
  t113 = (v4269 ^ v4280)
  t114 = (v4293 ^ v4291)
  t115 = (v4295 * v4291)
  t116 = (v4306 >> 0x3c)
  t117 = (v4315 >> 0x20)
  t118 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
  t119 = (v4331 ^ v4284)
  t120 = (v4324 ^ v4302)
  t121 = (v4340 * v4291)
  t122 = (v4347 ^ v4280)
  t123 = (v4358 ^ v4351)
  t124 = (v4360 | v4333)
  t125 = (v4376 ^ v4374)
  t126 = (v4378 * v4374)
  t127 = (v4389 >> 0x3c)
  t128 = (v4398 >> 0x20)
  t129 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
  t130 = (v4407 ^ v4385)
  t131 = (v4414 * v4374)
  t132 = (v4421 ^ v4280)
  t133 = (v4432 ^ v4425)
  t134 = (v4174 * v4072)
  t135 = (v4154 + v4441)
  t136 = (v4458 - v4456)
  t137 = (v4434 | v4367)
  t138 = concat(0x0, ((v4486 == 1) ? 0x1 : 0x0))
  t139 = (v4492 ^ v4490)
  t140 = (v4494 * v4490)
  t141 = (v4505 >> 0x3c)
  t142 = (v4514 >> 0x20)
  t143 = (v4516 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
  t144 = (v4523 ^ v4501)
  t145 = (v4537 * v4490)
  t146 = (v4544 ^ v4280)
  t147 = (v4548 - v4154)
  t148 = (v4555 - v4441)
  t149 = (v4579 + v4571)
  t150 = (v4456 + v4589)
  t151 = (v4599 + v4611)
  t152 = (v4638 - v4636)
  t153 = (v4022 | v4705)
  t154 = (v4686 * v4707)
  t155 = (v4714 + v4718)
  t156 = (v4718 - v4728)
  t157 = (v4730 + v4698)
  t158 = (v4746 + v4738)
  t159 = (v4781 - v4783)
  t160 = (v4795 * v4785)
  t161 = (v4802 + v4783)
  t162 = (v4827 - v4834)
  t163 = (v4844 + v4836)
  t164 = (v4959 - v4961)
  t165 = (v5007 + v4147)
  t166 = (v5009 * v4705)
  t167 = (v5023 + v5017)
  t168 = (v4707 * v5052)
  t169 = (v5058 + v5054)
  t170 = (v5080 + v5072)
  t171 = (v5082 + v4621)
  t172 = concat(0x0, (((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0))
  t173 = (v5225 ^ v5189)
  t174 = (v5251 + v5227)
  t175 = (v5267 + v5259)
  t176 = (v5269 * v5210)
  t177 = (v5337 ^ v5189)
  t178 = (v5339 + v5346)
  t179 = (v5362 + v5354)
  t180 = (v5372 ^ v5189)
  t181 = (v5381 + v5374)
  t182 = (v5364 * v5210)
  t183 = (v5406 ^ v5189)
  t184 = (v5410 + v5346)
  t185 = (v5425 + v5417)
  t186 = (v5435 ^ v5189)
  t187 = (v5444 + v5437)
  t188 = (v5465 ^ v5189)
  t189 = (v5467 + v5346)
  t190 = (v5482 + v5474)
  t191 = (v5492 ^ v5189)
  t192 = (v5494 + v5346)
  t193 = (v5509 + v5501)
  t194 = (v5519 ^ v5189)
  t195 = (v5521 + v5346)
  t196 = (v5536 + v5528)
  t197 = (v5548 ^ v5189)
  t198 = (v5570 + v5550)
  t199 = (v5305 ^ v5597)
  t200 = (v5601 * v5597)
  t201 = (v5612 >> 0x3c)
  t202 = (v5621 >> 0x20)
  t203 = (v5623 >> (zext<64>(extract<7:0>(v5614)) & 0x3f))
  t204 = (v5639 ^ v5637)
  t205 = (v5641 * v5637)
  t206 = (v5652 >> 0x3c)
  t207 = (v5661 >> 0x20)
  t208 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
  t209 = (v5630 ^ v5608)
  t210 = (v5677 * v5597)
  t211 = (v5670 ^ v5648)
  t212 = (v5688 * v5637)
  t213 = (v5695 ^ v5684)
  t214 = (v5706 + v5699)
  t215 = (v5718 ^ v5716)
  t216 = (v5720 * v5716)
  t217 = (v5731 >> 0x3c)
  t218 = (v5740 >> 0x20)
  t219 = (v5742 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
  t220 = (v5749 ^ v5727)
  t221 = (v5756 * v5716)
  t222 = (v5763 ^ v5684)
  t223 = (v5774 ^ v5767)
  t224 = (v5785 ^ v5783)
  t225 = (v5798 * v5783)
  t226 = (v5809 >> 0x3c)
  t227 = (v5818 >> 0x20)
  t228 = (v5820 >> (zext<64>(extract<7:0>(v5811)) & 0x3f))
  t229 = (v5827 ^ v5805)
  t230 = (v5834 * v5783)
  t231 = (v5841 ^ v5684)
  t232 = (v5852 ^ v5845)
  t233 = (v5427 * v5861)
  t234 = (v5484 * v5861)
  t235 = (v5511 * v5861)
  t236 = zext<?>(v5875)
  t237 = zext<?>(v5878)
  t238 = zext<?>(v5886)
  t239 = (v5546 * v5861)
  t240 = (v5854 | v5776)
  t241 = concat(0x0, ((v5922 == 1) ? 0x1 : 0x0))
  t242 = (v5943 ^ v5941)
  t243 = (v5945 * v5941)
  t244 = (v5956 >> 0x3c)
  t245 = (v5965 >> 0x20)
  t246 = (v5967 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
  t247 = (v5974 ^ v5952)
  t248 = (v6001 * v5941)
  t249 = (v6008 ^ v5684)
  t250 = concat(0x0, ((v6034 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v6038)
  t252 = (v6039 * v5708)
  t253 = concat(0x0, (((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0))
  t254 = (v6075 ^ v6071)
  t255 = (v6077 * v6071)
  t256 = (v6088 >> 0x3c)
  t257 = (v6097 >> 0x20)
  t258 = (v6099 >> (zext<64>(extract<7:0>(v6090)) & 0x3f))
  t259 = (v6106 ^ v6084)
  t260 = (v6128 * v6071)
  t261 = (v6141 ^ v6139)
  t262 = (v6145 * v6139)
  t263 = (v6156 >> 0x3c)
  t264 = (v6165 >> 0x20)
  t265 = (v6167 >> (zext<64>(extract<7:0>(v6158)) & 0x3f))
  t266 = (v6174 ^ v6152)
  t267 = (v6181 * v6139)
  t268 = (v6188 ^ v6135)
  t269 = (v6199 ^ v6192)
  t270 = (v6210 ^ v6208)
  t271 = (v6212 * v6208)
  t272 = (v6223 >> 0x3c)
  t273 = (v6232 >> 0x20)
  t274 = (v6234 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t275 = (v6241 ^ v6219)
  t276 = (v6248 * v6208)
  t277 = (v6255 ^ v6135)
  t278 = (v6268 ^ v6266)
  t279 = (v6270 * v6266)
  t280 = (v6281 >> 0x3c)
  t281 = (v6290 >> 0x20)
  t282 = (v6292 >> (zext<64>(extract<7:0>(v6283)) & 0x3f))
  t283 = (v6306 ^ v6259)
  t284 = (v6308 | v6201)
  t285 = (v6299 ^ v6277)
  t286 = (v6322 * v6266)
  t287 = (v6329 ^ v6135)
  t288 = (v6340 ^ v6333)
  t289 = zext<?>(v6349)
  t290 = zext<?>(v6354)
  t291 = (v6362 - v6046)
  t292 = (v6364 + v6372)
  t293 = (v6374 * v6355)
  t294 = (v6342 | v6315)
  t295 = concat(0x0, ((v6391 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v6397)
  t297 = (v6420 ^ v6418)
  t298 = (v6422 * v6418)
  t299 = (v6433 >> 0x3c)
  t300 = (v6453 >> 0x20)
  t301 = (v6455 >> (zext<64>(extract<7:0>(v6435)) & 0x3f))
  t302 = (v6462 ^ v6429)
  t303 = (v6469 * v6418)
  t304 = (v6476 ^ v6135)
  t305 = (v6382 + v6046)
  t306 = (v6495 - v6487)
  t307 = (v6505 + v6497)
  t308 = (v6517 ^ v6515)
  t309 = (v6519 * v6515)
  t310 = (v6530 >> 0x3c)
  t311 = (v6539 >> 0x20)
  t312 = (v6541 >> (zext<64>(extract<7:0>(v6532)) & 0x3f))
  t313 = (v6548 ^ v6526)
  t314 = (v6564 ^ v6562)
  t315 = (v6566 * v6562)
  t316 = (v6577 >> 0x3c)
  t317 = (v6586 >> 0x20)
  t318 = (v6588 >> (zext<64>(extract<7:0>(v6579)) & 0x3f))
  t319 = (v6555 * v6515)
  t320 = (v6595 ^ v6573)
  t321 = (v6606 * v6562)
  t322 = (v6602 ^ v6613)
  t323 = (v6626 ^ v6624)
  t324 = (v6628 * v6624)
  t325 = (v6639 >> 0x3c)
  t326 = (v6648 >> 0x20)
  t327 = (v6650 >> (zext<64>(extract<7:0>(v6641)) & 0x3f))
  t328 = (v6664 ^ v6617)
  t329 = (v6657 ^ v6635)
  t330 = (v6673 * v6624)
  t331 = (v6680 ^ v6613)
  t332 = (v6691 ^ v6684)
  t333 = (v6693 | v6666)
  t334 = (v6709 ^ v6707)
  t335 = (v6711 * v6707)
  t336 = (v6722 >> 0x3c)
  t337 = (v6731 >> 0x20)
  t338 = (v6733 >> (zext<64>(extract<7:0>(v6724)) & 0x3f))
  t339 = (v6740 ^ v6718)
  t340 = (v6747 * v6707)
  t341 = (v6754 ^ v6613)
  t342 = (v6765 ^ v6758)
  t343 = (v6507 * v6405)
  t344 = zext<?>(v6780)
  t345 = concat(extract<63:8>(v6781), ((((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6352)))
  t346 = (v6487 + v6774)
  t347 = (v6792 - v6790)
  t348 = zext<?>(v6803)
  t349 = (v6794 * v6804)
  t350 = (v6767 | v6700)
  t351 = concat(0x0, ((v6822 == 1) ? 0x1 : 0x0))
  t352 = (v6828 ^ v6826)
  t353 = (v6830 * v6826)
  t354 = (v6841 >> 0x3c)
  t355 = (v6850 >> 0x20)
  t356 = (v6852 >> (zext<64>(extract<7:0>(v6843)) & 0x3f))
  t357 = zext<?>(v6866)
  t358 = (v6859 ^ v6837)
  t359 = (v6874 * v6826)
  t360 = (v6881 ^ v6613)
  t361 = (v6885 - v6487)
  t362 = (v6892 - v6774)
  t363 = (v6900 - v6806)
  t364 = (v6916 + v6908)
  t365 = (v6790 + v6926)
  t366 = (v6928 + v6806)
  t367 = (v6918 * v6867)
  t368 = (v6936 + v6948)
  t369 = (v6950 + v6944)
  t370 = (v6867 | v6804)
  t371 = (v6975 - v6973)
  t372 = (v6977 * v6966)
  t373 = (v6985 + v6973)
  t374 = (v7031 ^ v7033)
  t375 = (v6355 | v7042)
  t376 = (v7023 * v7044)
  t377 = (v7051 + v7055)
  t378 = (v7055 - v7065)
  t379 = (v7067 + v7035)
  t380 = (v7083 + v7075)
  t381 = (v7085 * v6966)
  t382 = (v7093 + v7065)
  t383 = (v7118 - v7120)
  t384 = (v7130 | v7044)
  t385 = (v7132 * v7122)
  t386 = (v7139 + v7120)
  t387 = (v7162 ^ v7033)
  t388 = (v7164 - v7171)
  t389 = (v7181 + v7173)
  t390 = (v7183 * v6966)
  t391 = (v7191 + v7171)
  t392 = (v7214 ^ v7033)
  t393 = (v7233 + v7225)
  t394 = (v7235 * v7044)
  t395 = (v7249 - v7243)
  t396 = (v7257 * v6966)
  t397 = (v7265 + v7243)
  t398 = (v7296 - v7298)
  t399 = (v7300 * v6966)
  t400 = (v7308 + v7298)
  t401 = (v7344 + v6480)
  t402 = (v7346 * v7042)
  t403 = (v7358 + v6926)
  t404 = (v7360 + v7354)
  t405 = (v7044 * v7389)
  t406 = (v7395 + v7391)
  t407 = (v7397 * v6966)
  t408 = (v7057 + v7405)
  t409 = (v7417 + v7409)
  t410 = (v7419 + v6958)
  t411 = (v7670 * v7668)
  t412 = (v7676 >> 0x20)
  t413 = (v7685 >> 0x3c)
  t414 = (v7678 >> (zext<64>(extract<7:0>(v7687)) & 0x3f))
  t415 = (v7694 ^ v7672)
  t416 = (v7701 * v7668)
  t417 = (v7708 ^ v7662)
  t418 = (v7719 * v7712)
  t419 = (v7725 ^ v7721)
  t420 = (v7727 * v7660)
  t421 = (v7738 * v7712)
  t422 = -(v7740)
  t423 = (v7756 * v7712)
  t424 = -(v7758)
  t425 = (v7774 * v7712)
  t426 = (v7780 ^ v7662)
  t427 = (v7782 ^ v7776)
  t428 = (v7664 * v7712)
  t429 = (v7816 - v7812)
  t430 = (v7902 * v7900)
  t431 = (v7908 >> 0x20)
  t432 = (v7917 >> 0x3c)
  t433 = (v7910 >> (zext<64>(extract<7:0>(v7919)) & 0x3f))
  t434 = (v7926 ^ v7904)
  t435 = (v7935 * v7900)
  t436 = (v7942 ^ v7896)
  t437 = (v7967 * v7946)
  t438 = -(v7969)
  t439 = (v7985 * v7946)
  t440 = (v7991 ^ v7896)
  t441 = (v7993 ^ v7987)
  t442 = (v8007 * v7946)
  t443 = (v8013 - v8009)
  t444 = (v8079 * v8077)
  t445 = (v8085 >> 0x20)
  t446 = (v8094 >> 0x3c)
  t447 = (v8087 >> (zext<64>(extract<7:0>(v8096)) & 0x3f))
  t448 = (v8103 ^ v8081)
  t449 = (v8110 * v8077)
  t450 = (v8117 ^ v8075)
  t451 = (v8128 * v8121)
  t452 = (v8134 ^ v8130)
  t453 = (v8143 * v8121)
  t454 = (v8149 ^ v8145)
  t455 = (v8158 * v8121)
  t456 = (v8164 ^ v8160)
  t457 = extract<63:56>(v2048)
  t458 = extract<55:48>(v2048)
  t459 = extract<47:40>(v2048)
  t460 = extract<39:32>(v2048)
  t461 = extract<31:24>(v2048)
  t462 = extract<23:16>(v2048)
  t463 = extract<15:8>(v2048)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2057)
  t514 = extract<55:48>(v2057)
  t515 = extract<47:40>(v2057)
  t516 = extract<39:32>(v2057)
  t517 = extract<31:24>(v2057)
  t518 = extract<23:16>(v2057)
  t519 = extract<15:8>(v2057)
  t520 = extract<63:56>(v2403)
  t521 = extract<55:48>(v2403)
  t522 = extract<47:40>(v2403)
  t523 = extract<39:32>(v2403)
  t524 = extract<31:24>(v2403)
  t525 = extract<23:16>(v2403)
  t526 = extract<15:8>(v2403)
  t527 = extract<63:56>(v2059)
  t528 = extract<55:48>(v2059)
  t529 = extract<47:40>(v2059)
  t530 = extract<39:32>(v2059)
  t531 = extract<31:24>(v2059)
  t532 = extract<23:16>(v2059)
  t533 = extract<15:8>(v2059)
  t534 = extract<63:56>(v2049)
  t535 = extract<55:48>(v2049)
  t536 = extract<47:40>(v2049)
  t537 = extract<39:32>(v2049)
  t538 = extract<31:24>(v2049)
  t539 = extract<23:16>(v2049)
  t540 = extract<15:8>(v2049)
  t541 = extract<63:56>(v2818)
  t542 = extract<55:48>(v2818)
  t543 = extract<47:40>(v2818)
  t544 = extract<39:32>(v2818)
  t545 = extract<31:24>(v2818)
  t546 = extract<23:16>(v2818)
  t547 = extract<15:8>(v2818)
  t548 = extract<63:56>(v2831)
  t549 = extract<55:48>(v2831)
  t550 = extract<47:40>(v2831)
  t551 = extract<39:32>(v2831)
  t552 = extract<31:24>(v2831)
  t553 = extract<23:16>(v2831)
  t554 = extract<15:8>(v2831)
  t555 = extract<63:56>(v2844)
  t556 = extract<55:48>(v2844)
  t557 = extract<47:40>(v2844)
  t558 = extract<39:32>(v2844)
  t559 = extract<31:24>(v2844)
  t560 = extract<23:16>(v2844)
  t561 = extract<15:8>(v2844)
  t562 = extract<63:56>(v2884)
  t563 = extract<55:48>(v2884)
  t564 = extract<47:40>(v2884)
  t565 = extract<39:32>(v2884)
  t566 = extract<31:24>(v2884)
  t567 = extract<23:16>(v2884)
  t568 = extract<15:8>(v2884)
  t569 = extract<63:56>(v2979)
  t570 = extract<55:48>(v2979)
  t571 = extract<47:40>(v2979)
  t572 = extract<39:32>(v2979)
  t573 = extract<31:24>(v2979)
  t574 = extract<23:16>(v2979)
  t575 = extract<15:8>(v2979)
  t576 = extract<63:56>(v3271)
  t577 = extract<55:48>(v3271)
  t578 = extract<47:40>(v3271)
  t579 = extract<39:32>(v3271)
  t580 = extract<31:24>(v3271)
  t581 = extract<23:16>(v3271)
  t582 = extract<15:8>(v3271)
  t583 = (v3681 - v3688)
  t584 = (extract<31:0>(v3705) & extract<31:0>(v3608))
  t585 = (extract<31:0>(v4062) & 0x1)
  t586 = extract<63:56>(v4065)
  t587 = extract<55:48>(v4065)
  t588 = extract<47:40>(v4065)
  t589 = extract<39:32>(v4065)
  t590 = extract<31:24>(v4064)
  t591 = extract<23:16>(v4064)
  t592 = extract<15:8>(v4064)
  t593 = extract<63:56>(v4621)
  t594 = extract<55:48>(v4621)
  t595 = extract<47:40>(v4621)
  t596 = extract<39:32>(v4621)
  t597 = extract<31:24>(v4621)
  t598 = extract<23:16>(v4621)
  t599 = extract<15:8>(v4621)
  t600 = extract<63:56>(v4652)
  t601 = extract<55:48>(v4652)
  t602 = extract<47:40>(v4652)
  t603 = extract<39:32>(v4652)
  t604 = extract<31:24>(v4652)
  t605 = extract<23:16>(v4652)
  t606 = extract<15:8>(v4652)
  t607 = extract<63:56>(v4760)
  t608 = extract<55:48>(v4760)
  t609 = extract<47:40>(v4760)
  t610 = extract<39:32>(v4760)
  t611 = extract<31:24>(v4760)
  t612 = extract<23:16>(v4760)
  t613 = extract<15:8>(v4760)
  t614 = extract<63:56>(v4806)
  t615 = extract<55:48>(v4806)
  t616 = extract<47:40>(v4806)
  t617 = extract<39:32>(v4806)
  t618 = extract<31:24>(v4806)
  t619 = extract<23:16>(v4806)
  t620 = extract<15:8>(v4806)
  t621 = extract<63:56>(v4858)
  t622 = extract<55:48>(v4858)
  t623 = extract<47:40>(v4858)
  t624 = extract<39:32>(v4858)
  t625 = extract<31:24>(v4858)
  t626 = extract<23:16>(v4858)
  t627 = extract<15:8>(v4858)
  t628 = extract<63:56>(v4975)
  t629 = extract<55:48>(v4975)
  t630 = extract<47:40>(v4975)
  t631 = extract<39:32>(v4975)
  t632 = extract<31:24>(v4975)
  t633 = extract<23:16>(v4975)
  t634 = extract<15:8>(v4975)
  t635 = extract<63:56>(v5031)
  t636 = extract<55:48>(v5031)
  t637 = extract<47:40>(v5031)
  t638 = extract<39:32>(v5031)
  t639 = extract<31:24>(v5031)
  t640 = extract<23:16>(v5031)
  t641 = extract<15:8>(v5031)
  t642 = extract<63:56>(v5106)
  t643 = extract<55:48>(v5106)
  t644 = extract<47:40>(v5106)
  t645 = extract<39:32>(v5106)
  t646 = extract<31:24>(v5106)
  t647 = extract<23:16>(v5106)
  t648 = extract<15:8>(v5106)
  t649 = extract<63:56>(v5133)
  t650 = extract<55:48>(v5133)
  t651 = extract<47:40>(v5133)
  t652 = extract<39:32>(v5133)
  t653 = extract<31:24>(v5133)
  t654 = extract<23:16>(v5133)
  t655 = extract<15:8>(v5133)
  t656 = extract<63:56>(v5146)
  t657 = extract<55:48>(v5146)
  t658 = extract<47:40>(v5146)
  t659 = extract<39:32>(v5146)
  t660 = extract<31:24>(v5146)
  t661 = extract<23:16>(v5146)
  t662 = extract<15:8>(v5146)
  t663 = extract<63:56>(v5159)
  t664 = extract<55:48>(v5159)
  t665 = extract<47:40>(v5159)
  t666 = extract<39:32>(v5159)
  t667 = extract<31:24>(v5159)
  t668 = extract<23:16>(v5159)
  t669 = extract<15:8>(v5159)
  t670 = extract<63:56>(v5172)
  t671 = extract<55:48>(v5172)
  t672 = extract<47:40>(v5172)
  t673 = extract<39:32>(v5172)
  t674 = extract<31:24>(v5172)
  t675 = extract<23:16>(v5172)
  t676 = extract<15:8>(v5172)
  t677 = (v5189 - v5191)
  t678 = extract<63:56>(v5212)
  t679 = extract<55:48>(v5212)
  t680 = extract<47:40>(v5212)
  t681 = extract<39:32>(v5212)
  t682 = extract<31:24>(v5212)
  t683 = extract<23:16>(v5212)
  t684 = extract<15:8>(v5212)
  t685 = extract<63:56>(v5307)
  t686 = extract<55:48>(v5307)
  t687 = extract<47:40>(v5307)
  t688 = extract<39:32>(v5307)
  t689 = extract<31:24>(v5307)
  t690 = extract<23:16>(v5307)
  t691 = extract<15:8>(v5307)
  t692 = extract<63:56>(v5383)
  t693 = extract<55:48>(v5383)
  t694 = extract<47:40>(v5383)
  t695 = extract<39:32>(v5383)
  t696 = extract<31:24>(v5383)
  t697 = extract<23:16>(v5383)
  t698 = extract<15:8>(v5383)
  t699 = extract<63:56>(v5446)
  t700 = extract<55:48>(v5446)
  t701 = extract<47:40>(v5446)
  t702 = extract<39:32>(v5446)
  t703 = extract<31:24>(v5446)
  t704 = extract<23:16>(v5446)
  t705 = extract<15:8>(v5446)
  t706 = extract<63:56>(v5189)
  t707 = extract<55:48>(v5189)
  t708 = extract<47:40>(v5189)
  t709 = extract<39:32>(v5189)
  t710 = extract<31:24>(v5189)
  t711 = extract<23:16>(v5189)
  t712 = extract<15:8>(v5189)
  t713 = extract<63:56>(v5578)
  t714 = extract<55:48>(v5578)
  t715 = extract<47:40>(v5578)
  t716 = extract<39:32>(v5578)
  t717 = extract<31:24>(v5578)
  t718 = extract<23:16>(v5578)
  t719 = extract<15:8>(v5578)
  t720 = extract<63:56>(v5599)
  t721 = extract<55:48>(v5599)
  t722 = extract<47:40>(v5599)
  t723 = extract<39:32>(v5599)
  t724 = extract<31:24>(v5599)
  t725 = extract<23:16>(v5599)
  t726 = extract<15:8>(v5599)
  t727 = extract<31:0>(v5408)
  t728 = (v5875 ^ 0x57638e48)
  t729 = (v5878 + 0x35a5f4b7)
  t730 = extract<63:56>(v5895)
  t731 = extract<55:48>(v5895)
  t732 = extract<47:40>(v5895)
  t733 = extract<39:32>(v5895)
  t734 = extract<31:24>(v5895)
  t735 = extract<23:16>(v5895)
  t736 = extract<15:8>(v5895)
  t737 = extract<63:56>(v5924)
  t738 = extract<55:48>(v5924)
  t739 = extract<47:40>(v5924)
  t740 = extract<39:32>(v5924)
  t741 = extract<31:24>(v5924)
  t742 = extract<23:16>(v5924)
  t743 = extract<15:8>(v5924)
  t744 = extract<31:24>(v5886)
  t745 = extract<23:16>(v5886)
  t746 = extract<15:8>(v5886)
  t747 = extract<7:0>(v5886)
  t748 = (v6012 - v6019)
  t749 = (extract<31:0>(v6036) & extract<31:0>(v5939))
  t750 = (v6059 - v6050)
  t751 = extract<63:56>(v6113)
  t752 = extract<55:48>(v6113)
  t753 = extract<47:40>(v6113)
  t754 = extract<39:32>(v6113)
  t755 = extract<31:24>(v6113)
  t756 = extract<23:16>(v6113)
  t757 = extract<15:8>(v6113)
  t758 = extract<31:0>(v6059)
  t759 = (v6349 & extract<31:0>(v6069))
  t760 = (extract<31:0>(v6395) & extract<31:0>(v6069))
  t761 = extract<63:56>(v6398)
  t762 = extract<55:48>(v6398)
  t763 = extract<47:40>(v6398)
  t764 = extract<39:32>(v6398)
  t765 = extract<31:24>(v6397)
  t766 = extract<23:16>(v6397)
  t767 = extract<15:8>(v6397)
  t768 = extract<31:0>(v6778)
  t769 = ((((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6352))
  t770 = zext<?>(v6802)
  t771 = (extract<31:0>(v6824) & extract<31:0>(v6778))
  t772 = extract<63:56>(v6958)
  t773 = extract<55:48>(v6958)
  t774 = extract<47:40>(v6958)
  t775 = extract<39:32>(v6958)
  t776 = extract<31:24>(v6958)
  t777 = extract<23:16>(v6958)
  t778 = extract<15:8>(v6958)
  t779 = extract<63:56>(v6989)
  t780 = extract<55:48>(v6989)
  t781 = extract<47:40>(v6989)
  t782 = extract<39:32>(v6989)
  t783 = extract<31:24>(v6989)
  t784 = extract<23:16>(v6989)
  t785 = extract<15:8>(v6989)
  t786 = extract<63:56>(v7097)
  t787 = extract<55:48>(v7097)
  t788 = extract<47:40>(v7097)
  t789 = extract<39:32>(v7097)
  t790 = extract<31:24>(v7097)
  t791 = extract<23:16>(v7097)
  t792 = extract<15:8>(v7097)
  t793 = extract<63:56>(v7143)
  t794 = extract<55:48>(v7143)
  t795 = extract<47:40>(v7143)
  t796 = extract<39:32>(v7143)
  t797 = extract<31:24>(v7143)
  t798 = extract<23:16>(v7143)
  t799 = extract<15:8>(v7143)
  t800 = extract<63:56>(v7195)
  t801 = extract<55:48>(v7195)
  t802 = extract<47:40>(v7195)
  t803 = extract<39:32>(v7195)
  t804 = extract<31:24>(v7195)
  t805 = extract<23:16>(v7195)
  t806 = extract<15:8>(v7195)
  t807 = extract<63:56>(v7277)
  t808 = extract<55:48>(v7277)
  t809 = extract<47:40>(v7277)
  t810 = extract<39:32>(v7277)
  t811 = extract<31:24>(v7277)
  t812 = extract<23:16>(v7277)
  t813 = extract<15:8>(v7277)
  t814 = extract<63:56>(v7312)
  t815 = extract<55:48>(v7312)
  t816 = extract<47:40>(v7312)
  t817 = extract<39:32>(v7312)
  t818 = extract<31:24>(v7312)
  t819 = extract<23:16>(v7312)
  t820 = extract<15:8>(v7312)
  t821 = extract<63:56>(v7368)
  t822 = extract<55:48>(v7368)
  t823 = extract<47:40>(v7368)
  t824 = extract<39:32>(v7368)
  t825 = extract<31:24>(v7368)
  t826 = extract<23:16>(v7368)
  t827 = extract<15:8>(v7368)
  t828 = extract<63:56>(v7497)
  t829 = extract<55:48>(v7497)
  t830 = extract<47:40>(v7497)
  t831 = extract<39:32>(v7497)
  t832 = extract<31:24>(v7497)
  t833 = extract<23:16>(v7497)
  t834 = extract<15:8>(v7497)
  t835 = extract<63:56>(v7473)
  t836 = extract<55:48>(v7473)
  t837 = extract<47:40>(v7473)
  t838 = extract<39:32>(v7473)
  t839 = extract<31:24>(v7473)
  t840 = extract<23:16>(v7473)
  t841 = extract<15:8>(v7473)
  t842 = extract<63:56>(v7495)
  t843 = extract<55:48>(v7495)
  t844 = extract<47:40>(v7495)
  t845 = extract<39:32>(v7495)
  t846 = extract<31:24>(v7495)
  t847 = extract<23:16>(v7495)
  t848 = extract<15:8>(v7495)
  t849 = extract<63:56>(v7481)
  t850 = extract<55:48>(v7481)
  t851 = extract<47:40>(v7481)
  t852 = extract<39:32>(v7481)
  t853 = extract<31:24>(v7481)
  t854 = extract<23:16>(v7481)
  t855 = extract<15:8>(v7481)
  t856 = extract<63:56>(v7513)
  t857 = extract<55:48>(v7513)
  t858 = extract<47:40>(v7513)
  t859 = extract<39:32>(v7513)
  t860 = extract<31:24>(v7513)
  t861 = extract<23:16>(v7513)
  t862 = extract<15:8>(v7513)
  t863 = extract<63:56>(v7503)
  t864 = extract<55:48>(v7503)
  t865 = extract<47:40>(v7503)
  t866 = extract<39:32>(v7503)
  t867 = extract<31:24>(v7503)
  t868 = extract<23:16>(v7503)
  t869 = extract<15:8>(v7503)
  t870 = extract<63:56>(v7511)
  t871 = extract<55:48>(v7511)
  t872 = extract<47:40>(v7511)
  t873 = extract<39:32>(v7511)
  t874 = extract<31:24>(v7511)
  t875 = extract<23:16>(v7511)
  t876 = extract<15:8>(v7511)
  t877 = extract<63:56>(v7517)
  t878 = extract<55:48>(v7517)
  t879 = extract<47:40>(v7517)
  t880 = extract<39:32>(v7517)
  t881 = extract<31:24>(v7517)
  t882 = extract<23:16>(v7517)
  t883 = extract<15:8>(v7517)
  t884 = extract<63:56>(v7734)
  t885 = extract<55:48>(v7734)
  t886 = extract<47:40>(v7734)
  t887 = extract<39:32>(v7734)
  t888 = extract<31:24>(v7734)
  t889 = extract<23:16>(v7734)
  t890 = extract<15:8>(v7734)
  t891 = extract<63:56>(v7645)
  t892 = extract<55:48>(v7645)
  t893 = extract<47:40>(v7645)
  t894 = extract<39:32>(v7645)
  t895 = extract<31:24>(v7645)
  t896 = extract<23:16>(v7645)
  t897 = extract<15:8>(v7645)
  t898 = extract<63:56>(v7643)
  t899 = extract<55:48>(v7643)
  t900 = extract<47:40>(v7643)
  t901 = extract<39:32>(v7643)
  t902 = extract<31:24>(v7643)
  t903 = extract<23:16>(v7643)
  t904 = extract<15:8>(v7643)
  t905 = extract<63:56>(v7662)
  t906 = extract<55:48>(v7662)
  t907 = extract<47:40>(v7662)
  t908 = extract<39:32>(v7662)
  t909 = extract<31:24>(v7662)
  t910 = extract<23:16>(v7662)
  t911 = extract<15:8>(v7662)
  t912 = extract<63:56>(v7896)
  t913 = extract<55:48>(v7896)
  t914 = extract<47:40>(v7896)
  t915 = extract<39:32>(v7896)
  t916 = extract<31:24>(v7896)
  t917 = extract<23:16>(v7896)
  t918 = extract<15:8>(v7896)
  t919 = extract<63:56>(v7946)
  t920 = extract<55:48>(v7946)
  t921 = extract<47:40>(v7946)
  t922 = extract<39:32>(v7946)
  t923 = extract<31:24>(v7946)
  t924 = extract<23:16>(v7946)
  t925 = extract<15:8>(v7946)
  t926 = (v8151 & v8136)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414655ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421500e1: mov rbp, rsp
    rbp = v2783;

    // 0x1421500eb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421500f3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1421500fc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142150105: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142150111: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142150119: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142150121: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x14215013b: mov r9, rdx
    r9 = v2880;

    // 0x14215013e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14215015b: mov rdx, rsi
    rdx = v2859;

    // 0x14215015e: mov r11, rsi
    r11 = v2859;

    // 0x142150178: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14215018c: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x142150194: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1421501a0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1421501fc: mov r8, rdi
    r8 = v2861;

    // 0x142150287: mov rsi, rax
    rsi = v3210;

    // 0x1421502b9: mov rdx, rbx
    rdx = v2977;

    // 0x1421502bc: xor rbx, r11
    rbx = t1;

    // 0x1421502bf: imul rbx, r11
    rbx = t2;

    // 0x1421502c3: mov rcx, rbx
    rcx = v3280;

    // 0x1421502c6: shr rcx, 0x3c
    rcx = t3;

    // 0x1421502ca: mov rdi, rbx
    rdi = v3280;

    // 0x1421502cd: shr rdi, 0x20
    rdi = t4;

    // 0x1421502d1: shr rdi, cl
    rdi = t5;

    // 0x1421502de: mov rax, rdx
    rax = v3271;

    // 0x1421502e1: xor rax, r14
    rax = t6;

    // 0x1421502e4: imul rax, r14
    rax = t7;

    // 0x1421502e8: mov rcx, rax
    rcx = v3320;

    // 0x1421502eb: shr rcx, 0x3c
    rcx = t8;

    // 0x1421502ef: mov r13, rax
    r13 = v3320;

    // 0x1421502f2: shr r13, 0x20
    r13 = t9;

    // 0x1421502f6: shr r13, cl
    r13 = t10;

    // 0x1421502f9: xor rdi, rbx
    rdi = t11;

    // 0x1421502fc: imul rdi, r11
    rdi = t12;

    // 0x142150300: xor r13, rax
    r13 = t13;

    // 0x142150303: imul r13, r14
    r13 = t14;

    // 0x142150307: xor r13, rdi
    r13 = t15;

    // 0x142150314: add r14, r13
    r14 = t16;

    // 0x142150321: mov r11, rdx
    r11 = v3271;

    // 0x142150324: xor r11, rax
    r11 = t17;

    // 0x142150327: imul r11, rax
    r11 = t18;

    // 0x14215032b: mov rcx, r11
    rcx = v3399;

    // 0x14215032e: shr rcx, 0x3c
    rcx = t19;

    // 0x142150332: mov rbx, r11
    rbx = v3399;

    // 0x142150335: shr rbx, 0x20
    rbx = t20;

    // 0x142150339: shr rbx, cl
    rbx = t21;

    // 0x14215033c: xor rbx, r11
    rbx = t22;

    // 0x14215033f: imul rbx, rax
    rbx = t23;

    // 0x142150343: xor rbx, rdi
    rbx = t24;

    // 0x142150350: xor r11, rbx
    r11 = t25;

    // 0x14215035d: mov rbx, rdx
    rbx = v3271;

    // 0x142150364: xor rbx, rax
    rbx = t26;

    // 0x142150367: imul rbx, rax
    rbx = t27;

    // 0x14215036b: mov rcx, rbx
    rcx = v3477;

    // 0x14215036e: shr rcx, 0x3c
    rcx = t28;

    // 0x142150372: mov r13, rbx
    r13 = v3477;

    // 0x142150375: shr r13, 0x20
    r13 = t29;

    // 0x142150379: shr r13, cl
    r13 = t30;

    // 0x14215037c: xor r13, rbx
    r13 = t31;

    // 0x14215037f: imul r13, rax
    r13 = t32;

    // 0x142150383: xor r13, rdi
    r13 = t33;

    // 0x142150390: xor rax, r13
    rax = t34;

    // 0x142150393: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2882;

    // 0x1421503be: or rax, r11
    rax = t35;

    // 0x1421503c1: mov rax, qword ptr [rbp - 0x30]
    rax = v3118;

    // 0x1421503cd: sete bl
    rbx = t36;

    // 0x1421503da: mov r9, rdx
    r9 = v3271;

    // 0x1421503dd: xor r9, rsi
    r9 = t37;

    // 0x1421503e0: imul r9, rsi
    r9 = t38;

    // 0x1421503e4: mov rcx, r9
    rcx = v3621;

    // 0x1421503e7: shr rcx, 0x3c
    rcx = t39;

    // 0x1421503eb: mov r11, r9
    r11 = v3621;

    // 0x1421503ee: shr r11, 0x20
    r11 = t40;

    // 0x1421503f2: shr r11, cl
    r11 = t41;

    // 0x1421503fd: mov rdx, r8
    rdx = v3595;

    // 0x142150400: xor r11, r9
    r11 = t42;

    // 0x142150403: imul r11, rsi
    r11 = t43;

    // 0x142150407: xor r11, rdi
    r11 = t44;

    // 0x142150419: sete al
    rax = t45;

    // 0x14215041c: and eax, ebx
    rax = t46;

    // 0x14215041e: imul rax, r14
    rax = t47;

    // 0x14215042f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2861;

    // 0x142150444: mov r11, qword ptr [rbp - 0x20]
    r11 = v2844;

    // 0x142150448: mov r9, r11
    r9 = v3742;

    // 0x14215044b: xor r9, r8
    r9 = t48;

    // 0x14215044e: imul r9, r8
    r9 = t49;

    // 0x142150452: mov rcx, r9
    rcx = v3753;

    // 0x142150455: shr rcx, 0x3c
    rcx = t50;

    // 0x142150459: mov rdi, r9
    rdi = v3753;

    // 0x14215045c: shr rdi, 0x20
    rdi = t51;

    // 0x142150460: shr rdi, cl
    rdi = t52;

    // 0x142150463: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3250;

    // 0x142150467: mov rsi, qword ptr [rbp - 8]
    rsi = v3564;

    // 0x14215046f: xor rdi, r9
    rdi = t53;

    // 0x142150472: imul rdi, r8
    rdi = t54;

    // 0x142150480: mov rsi, r11
    rsi = v3742;

    // 0x142150483: mov r15, r11
    r15 = v3742;

    // 0x142150486: xor rsi, rdx
    rsi = t55;

    // 0x142150489: imul rsi, rdx
    rsi = t56;

    // 0x14215048d: mov rcx, rsi
    rcx = v3821;

    // 0x142150490: shr rcx, 0x3c
    rcx = t57;

    // 0x142150494: mov r8, rsi
    r8 = v3821;

    // 0x142150497: shr r8, 0x20
    r8 = t58;

    // 0x14215049b: shr r8, cl
    r8 = t59;

    // 0x14215049e: xor r8, rsi
    r8 = t60;

    // 0x1421504a1: imul r8, rdx
    r8 = t61;

    // 0x1421504a5: xor r8, rdi
    r8 = t62;

    // 0x1421504b2: xor rdx, r8
    rdx = t63;

    // 0x1421504bf: mov r9, r11
    r9 = v3742;

    // 0x1421504c2: xor r9, r8
    r9 = t64;

    // 0x1421504c5: imul r9, r8
    r9 = t65;

    // 0x1421504c9: mov rcx, r9
    rcx = v3888;

    // 0x1421504cc: shr rcx, 0x3c
    rcx = t66;

    // 0x1421504d0: mov rsi, r9
    rsi = v3888;

    // 0x1421504d3: shr rsi, 0x20
    rsi = t67;

    // 0x1421504d7: shr rsi, cl
    rsi = t68;

    // 0x1421504da: xor rsi, r9
    rsi = t69;

    // 0x1421504dd: imul rsi, r8
    rsi = t70;

    // 0x1421504e1: xor rsi, rdi
    rsi = t71;

    // 0x1421504ee: mov r9, r11
    r9 = v3742;

    // 0x1421504f1: xor r9, r8
    r9 = t72;

    // 0x1421504f4: imul r9, r8
    r9 = t73;

    // 0x1421504f8: mov rcx, r9
    rcx = v3946;

    // 0x1421504fb: shr rcx, 0x3c
    rcx = t74;

    // 0x1421504ff: mov r11, r9
    r11 = v3946;

    // 0x142150502: shr r11, 0x20
    r11 = t75;

    // 0x142150506: shr r11, cl
    r11 = t76;

    // 0x142150513: xor rcx, rsi
    rcx = t77;

    // 0x142150516: or rcx, rdx
    rcx = t78;

    // 0x142150519: xor r11, r9
    r11 = t79;

    // 0x14215051c: imul r11, r8
    r11 = t80;

    // 0x142150520: xor r11, rdi
    r11 = t81;

    // 0x14215052d: xor rdx, r11
    rdx = t82;

    // 0x142150533: mov r11, rbx
    r11 = v3728;

    // 0x142150543: sub r8, rax
    r8 = t83;

    // 0x14215054b: add r8, rsi
    r8 = t84;

    // 0x14215054e: imul r8, r13
    r8 = v4041;

    // 0x142150552: or rdx, rcx
    rdx = t85;

    // 0x14215055a: sete cl
    rcx = t86;

    // 0x14215055d: and ecx, r10d
    rcx = t87;

    // 0x142150560: mov r10, rcx
    r10 = v4065;

    // 0x142150571: mov rsi, r15
    rsi = v3812;

    // 0x142150574: xor rsi, rdx
    rsi = t88;

    // 0x142150577: imul rsi, rdx
    rsi = t89;

    // 0x14215057b: mov rcx, rsi
    rcx = v4096;

    // 0x14215057e: shr rcx, 0x3c
    rcx = t90;

    // 0x142150586: mov r12, rsi
    r12 = v4096;

    // 0x142150589: shr r12, 0x20
    r12 = t91;

    // 0x14215058d: shr r12, cl
    r12 = t92;

    // 0x142150590: xor r12, rsi
    r12 = t93;

    // 0x142150593: imul r12, rdx
    r12 = t94;

    // 0x142150597: xor r12, rdi
    r12 = t95;

    // 0x14215059a: add r8, rax
    r8 = t96;

    // 0x14215059d: mov rax, r12
    rax = v4147;

    // 0x1421505a0: sub rax, r8
    rax = t97;

    // 0x1421505ad: add r14, rax
    r14 = t98;

    // 0x1421505ba: mov rax, r15
    rax = v3812;

    // 0x1421505bd: xor rax, rbx
    rax = t99;

    // 0x1421505c0: imul rax, rbx
    rax = t100;

    // 0x1421505c4: mov rcx, rax
    rcx = v4193;

    // 0x1421505c7: shr rcx, 0x3c
    rcx = t101;

    // 0x1421505cb: mov rdx, rax
    rdx = v4193;

    // 0x1421505ce: shr rdx, 0x20
    rdx = t102;

    // 0x1421505d2: shr rdx, cl
    rdx = t103;

    // 0x1421505d5: xor rdx, rax
    rdx = t104;

    // 0x1421505e2: mov r9, r15
    r9 = v3812;

    // 0x1421505e5: xor r9, rdi
    r9 = t105;

    // 0x1421505e8: imul r9, rdi
    r9 = t106;

    // 0x1421505ec: mov rcx, r9
    rcx = v4240;

    // 0x1421505ef: shr rcx, 0x3c
    rcx = t107;

    // 0x1421505f3: mov rsi, r9
    rsi = v4240;

    // 0x1421505f6: shr rsi, 0x20
    rsi = t108;

    // 0x1421505fa: shr rsi, cl
    rsi = t109;

    // 0x1421505fd: imul rdx, rbx
    rdx = t110;

    // 0x142150601: xor rsi, r9
    rsi = t111;

    // 0x142150604: imul rsi, rdi
    rsi = t112;

    // 0x142150608: xor rdx, rsi
    rdx = t113;

    // 0x142150615: mov rdi, r15
    rdi = v3812;

    // 0x142150618: xor rdi, rax
    rdi = t114;

    // 0x14215061b: imul rdi, rax
    rdi = t115;

    // 0x14215061f: mov rcx, rdi
    rcx = v4302;

    // 0x142150622: shr rcx, 0x3c
    rcx = t116;

    // 0x142150626: mov r9, rdi
    r9 = v4302;

    // 0x142150629: shr r9, 0x20
    r9 = t117;

    // 0x14215062d: shr r9, cl
    r9 = t118;

    // 0x14215063a: xor rcx, rdx
    rcx = t119;

    // 0x14215063d: xor r9, rdi
    r9 = t120;

    // 0x142150640: imul r9, rax
    r9 = t121;

    // 0x142150644: xor r9, rsi
    r9 = t122;

    // 0x142150651: xor rax, r9
    rax = t123;

    // 0x142150654: or rax, rcx
    rax = t124;

    // 0x142150661: mov rdi, r15
    rdi = v3812;

    // 0x142150664: xor rdi, rdx
    rdi = t125;

    // 0x142150667: imul rdi, rdx
    rdi = t126;

    // 0x14215066b: mov rcx, rdi
    rcx = v4385;

    // 0x14215066e: shr rcx, 0x3c
    rcx = t127;

    // 0x142150672: mov r9, rdi
    r9 = v4385;

    // 0x142150675: shr r9, 0x20
    r9 = t128;

    // 0x142150679: shr r9, cl
    r9 = t129;

    // 0x14215067c: xor r9, rdi
    r9 = t130;

    // 0x14215067f: imul r9, rdx
    r9 = t131;

    // 0x142150683: xor r9, rsi
    r9 = t132;

    // 0x142150690: xor rcx, r9
    rcx = t133;

    // 0x142150693: imul r14, r10
    r14 = t134;

    // 0x142150697: mov r9, qword ptr [rbp - 0x28]
    r9 = v2882;

    // 0x1421506a1: lea r11, [r8 + r14]
    r11 = t135;

    // 0x1421506af: sub rdx, r11
    rdx = t136;

    // 0x1421506bb: or rcx, rax
    rcx = t137;

    // 0x1421506be: sete dil
    rdi = t138;

    // 0x1421506cc: mov rax, r15
    rax = v3812;

    // 0x1421506cf: xor rax, r10
    rax = t139;

    // 0x1421506d2: imul rax, r10
    rax = t140;

    // 0x1421506d6: mov rcx, rax
    rcx = v4501;

    // 0x1421506d9: shr rcx, 0x3c
    rcx = t141;

    // 0x1421506dd: mov r15, rax
    r15 = v4501;

    // 0x1421506e0: shr r15, 0x20
    r15 = t142;

    // 0x1421506e4: shr r15, cl
    r15 = t143;

    // 0x1421506ea: xor r15, rax
    r15 = t144;

    // 0x1421506ed: imul r15, r10
    r15 = t145;

    // 0x1421506f1: xor r15, rsi
    r15 = t146;

    // 0x1421506f4: sub r15, r8
    r15 = t147;

    // 0x1421506f7: sub r15, r14
    r15 = t148;

    // 0x1421506fa: sub r15, rdx
    r15 = v4563;

    // 0x142150707: add rax, r15
    rax = t149;

    // 0x14215070a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2805;

    // 0x14215070e: add r11, rsi
    r11 = t150;

    // 0x142150711: add r11, rdx
    r11 = v4591;

    // 0x142150722: add r11, rcx
    r11 = t151;

    // 0x142150725: add r11, rax
    r11 = v4613;

    // 0x142150728: or rdi, rbx
    rdi = v4468;

    // 0x14215072b: mov rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x14215072f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3271;

    // 0x142150733: sub rdx, rax
    rdx = t152;

    // 0x14215073a: add rdx, rax
    rdx = v4636;

    // 0x14215073d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2673;

    // 0x14215075a: mov r10, qword ptr [rbp - 0x18]
    r10 = v2861;

    // 0x142150761: mov r9, qword ptr [rbp - 8]
    r9 = v4065;

    // 0x142150765: or r13, r9
    r13 = t153;

    // 0x142150768: imul rcx, r13
    rcx = t154;

    // 0x14215076c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2859;

    // 0x142150770: add rcx, rdx
    rcx = t155;

    // 0x142150773: mov r8, qword ptr [rbp - 0x68]
    r8 = v2831;

    // 0x142150777: sub rdx, r8
    rdx = t156;

    // 0x14215077a: add rdx, rax
    rdx = t157;

    // 0x142150787: add rax, rdx
    rax = t158;

    // 0x14215078e: add rax, r8
    rax = v4728;

    // 0x142150795: mov r14, qword ptr [rbp - 0x20]
    r14 = v2844;

    // 0x142150799: mov rax, r14
    rax = v4779;

    // 0x14215079c: mov r8, qword ptr [rbp - 0x58]
    r8 = v2992;

    // 0x1421507a0: sub rax, r8
    rax = t159;

    // 0x1421507a3: mov rdx, rdi
    rdx = v4629;

    // 0x1421507a6: or rdx, r13
    rdx = v4707;

    // 0x1421507a9: imul rdx, rax
    rdx = t160;

    // 0x1421507ad: add rdx, r8
    rdx = t161;

    // 0x1421507c4: mov r8, qword ptr [rbp - 0x78]
    r8 = v2884;

    // 0x1421507c8: sub rax, r8
    rax = t162;

    // 0x1421507d5: add rdx, rax
    rdx = t163;

    // 0x1421507dc: add rdx, r8
    rdx = v4834;

    // 0x1421507f3: mov r8, qword ptr [rbp - 0x60]
    r8 = v2949;

    // 0x1421507f7: sub rax, r8
    rax = v4879;

    // 0x14215080b: mov r10, qword ptr [rbp - 0x30]
    r10 = v3118;

    // 0x14215080f: sub r10, r8
    r10 = v4910;

    // 0x142150812: sub r10, rdx
    r10 = v4912;

    // 0x142150819: add r10, rdx
    r10 = v4906;

    // 0x14215081c: add r10, r8
    r10 = v4886;

    // 0x142150826: mov rax, r14
    rax = v4779;

    // 0x142150829: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2979;

    // 0x14215082d: sub rax, rdx
    rax = t164;

    // 0x142150834: add rax, rdx
    rax = v4961;

    // 0x142150859: add rax, r12
    rax = t165;

    // 0x14215085c: imul rax, r9
    rax = t166;

    // 0x14215086d: add rdx, rax
    rdx = t167;

    // 0x142150877: mov r12, rbx
    r12 = v4660;

    // 0x142150884: imul r13, rax
    r13 = t168;

    // 0x142150892: add rax, r13
    rax = t169;

    // 0x142150899: add rcx, rax
    rcx = v4720;

    // 0x1421508a6: add rax, rcx
    rax = t170;

    // 0x1421508a9: add rax, r11
    rax = t171;

    // 0x1421508b3: pop rbp
    rbp = v2057;

    // 0x1421500e1: mov rbp, rsp
    rbp = v5111;

    // 0x1421500eb: mov rax, qword ptr [r12]
    rax = v4621;

    // 0x1421500f3: mov rax, qword ptr [r12 + 8]
    rax = v4652;

    // 0x1421500fc: mov rax, qword ptr [r12 + 0x30]
    rax = v4760;

    // 0x142150105: mov rax, qword ptr [r12 + 0x88]
    rax = v4806;

    // 0x142150111: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142150119: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142150121: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v5031;

    // 0x142150138: seta dl
    rdx = t172;

    // 0x14215013b: mov r9, rdx
    r9 = v5208;

    // 0x14215013e: mov rax, qword ptr [r12 + 0xe8]
    rax = v4858;

    // 0x142150154: xor rax, rdi
    rax = t173;

    // 0x14215015b: mov rdx, rsi
    rdx = v5187;

    // 0x14215015e: mov r11, rsi
    r11 = v5187;

    // 0x142150168: add rdx, rax
    rdx = t174;

    // 0x142150175: add rax, rdx
    rax = t175;

    // 0x142150178: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v4940;

    // 0x142150184: imul rax, r9
    rax = t176;

    // 0x14215018c: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x142150194: mov rdx, qword ptr [r12 + 0x170]
    rdx = v4975;

    // 0x1421501a0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v4994;

    // 0x1421501ba: xor rax, rdi
    rax = t177;

    // 0x1421501c0: add rax, rcx
    rax = t178;

    // 0x1421501cd: add rdx, rax
    rdx = t179;

    // 0x1421501da: xor rax, rdi
    rax = t180;

    // 0x1421501e7: add rsi, rax
    rsi = t181;

    // 0x1421501ea: imul rdx, r9
    rdx = t182;

    // 0x1421501fc: mov r8, rdi
    r8 = v5189;

    // 0x1421501ff: xor rdx, rdi
    rdx = t183;

    // 0x142150202: add rdx, rcx
    rdx = t184;

    // 0x14215020f: add r9, rdx
    r9 = t185;

    // 0x14215021c: xor rdx, rdi
    rdx = t186;

    // 0x142150229: add rax, rdx
    rax = t187;

    // 0x14215023a: xor rdx, rdi
    rdx = t188;

    // 0x14215023d: add rdx, rcx
    rdx = t189;

    // 0x14215024a: add r15, rdx
    r15 = t190;

    // 0x142150257: xor rdx, rdi
    rdx = t191;

    // 0x14215025a: add rdx, rcx
    rdx = t192;

    // 0x142150267: add r10, rdx
    r10 = t193;

    // 0x142150274: xor rsi, rdi
    rsi = t194;

    // 0x142150277: add rsi, rcx
    rsi = t195;

    // 0x142150284: add rax, rsi
    rax = t196;

    // 0x142150287: mov rsi, rax
    rsi = v5538;

    // 0x142150294: xor rcx, rdi
    rcx = t197;

    // 0x1421502a8: add rax, rcx
    rax = t198;

    // 0x1421502b9: mov rdx, rbx
    rdx = v5305;

    // 0x1421502bc: xor rbx, r11
    rbx = t199;

    // 0x1421502bf: imul rbx, r11
    rbx = t200;

    // 0x1421502c3: mov rcx, rbx
    rcx = v5608;

    // 0x1421502c6: shr rcx, 0x3c
    rcx = t201;

    // 0x1421502ca: mov rdi, rbx
    rdi = v5608;

    // 0x1421502cd: shr rdi, 0x20
    rdi = t202;

    // 0x1421502d1: shr rdi, cl
    rdi = t203;

    // 0x1421502de: mov rax, rdx
    rax = v5599;

    // 0x1421502e1: xor rax, r14
    rax = t204;

    // 0x1421502e4: imul rax, r14
    rax = t205;

    // 0x1421502e8: mov rcx, rax
    rcx = v5648;

    // 0x1421502eb: shr rcx, 0x3c
    rcx = t206;

    // 0x1421502ef: mov r13, rax
    r13 = v5648;

    // 0x1421502f2: shr r13, 0x20
    r13 = t207;

    // 0x1421502f6: shr r13, cl
    r13 = t208;

    // 0x1421502f9: xor rdi, rbx
    rdi = t209;

    // 0x1421502fc: imul rdi, r11
    rdi = t210;

    // 0x142150300: xor r13, rax
    r13 = t211;

    // 0x142150303: imul r13, r14
    r13 = t212;

    // 0x142150307: xor r13, rdi
    r13 = t213;

    // 0x142150314: add r14, r13
    r14 = t214;

    // 0x142150321: mov r11, rdx
    r11 = v5599;

    // 0x142150324: xor r11, rax
    r11 = t215;

    // 0x142150327: imul r11, rax
    r11 = t216;

    // 0x14215032b: mov rcx, r11
    rcx = v5727;

    // 0x14215032e: shr rcx, 0x3c
    rcx = t217;

    // 0x142150332: mov rbx, r11
    rbx = v5727;

    // 0x142150335: shr rbx, 0x20
    rbx = t218;

    // 0x142150339: shr rbx, cl
    rbx = t219;

    // 0x14215033c: xor rbx, r11
    rbx = t220;

    // 0x14215033f: imul rbx, rax
    rbx = t221;

    // 0x142150343: xor rbx, rdi
    rbx = t222;

    // 0x142150350: xor r11, rbx
    r11 = t223;

    // 0x14215035d: mov rbx, rdx
    rbx = v5599;

    // 0x142150364: xor rbx, rax
    rbx = t224;

    // 0x142150367: imul rbx, rax
    rbx = t225;

    // 0x14215036b: mov rcx, rbx
    rcx = v5805;

    // 0x14215036e: shr rcx, 0x3c
    rcx = t226;

    // 0x142150372: mov r13, rbx
    r13 = v5805;

    // 0x142150375: shr r13, 0x20
    r13 = t227;

    // 0x142150379: shr r13, cl
    r13 = t228;

    // 0x14215037c: xor r13, rbx
    r13 = t229;

    // 0x14215037f: imul r13, rax
    r13 = t230;

    // 0x142150383: xor r13, rdi
    r13 = t231;

    // 0x142150390: xor rax, r13
    rax = t232;

    // 0x142150393: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5210;

    // 0x142150397: imul r9, rcx
    r9 = t233;

    // 0x14215039b: imul r15, rcx
    r15 = t234;

    // 0x14215039f: imul r10, rcx
    r10 = t235;

    // 0x1421503a3: mov r13d, r8d
    r13 = t236;

    // 0x1421503a6: xor r13d, 0x57638e48
    r13 = t237;

    // 0x1421503ad: add r13d, 0x35a5f4b7
    r13 = t238;

    // 0x1421503b4: imul rsi, rcx
    rsi = t239;

    // 0x1421503be: or rax, r11
    rax = t240;

    // 0x1421503c1: mov rax, qword ptr [rbp - 0x30]
    rax = v5446;

    // 0x1421503cd: sete bl
    rbx = t241;

    // 0x1421503da: mov r9, rdx
    r9 = v5599;

    // 0x1421503dd: xor r9, rsi
    r9 = t242;

    // 0x1421503e0: imul r9, rsi
    r9 = t243;

    // 0x1421503e4: mov rcx, r9
    rcx = v5952;

    // 0x1421503e7: shr rcx, 0x3c
    rcx = t244;

    // 0x1421503eb: mov r11, r9
    r11 = v5952;

    // 0x1421503ee: shr r11, 0x20
    r11 = t245;

    // 0x1421503f2: shr r11, cl
    r11 = t246;

    // 0x1421503fd: mov rdx, r8
    rdx = v5926;

    // 0x142150400: xor r11, r9
    r11 = t247;

    // 0x142150403: imul r11, rsi
    r11 = t248;

    // 0x142150407: xor r11, rdi
    r11 = t249;

    // 0x142150419: sete al
    rax = t250;

    // 0x14215041c: and eax, ebx
    rax = t251;

    // 0x14215041e: imul rax, r14
    rax = t252;

    // 0x14215042f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5189;

    // 0x142150436: seta r10b
    r10 = t253;

    // 0x142150444: mov r11, qword ptr [rbp - 0x20]
    r11 = v5172;

    // 0x142150448: mov r9, r11
    r9 = v6073;

    // 0x14215044b: xor r9, r8
    r9 = t254;

    // 0x14215044e: imul r9, r8
    r9 = t255;

    // 0x142150452: mov rcx, r9
    rcx = v6084;

    // 0x142150455: shr rcx, 0x3c
    rcx = t256;

    // 0x142150459: mov rdi, r9
    rdi = v6084;

    // 0x14215045c: shr rdi, 0x20
    rdi = t257;

    // 0x142150460: shr rdi, cl
    rdi = t258;

    // 0x142150463: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5578;

    // 0x142150467: mov rsi, qword ptr [rbp - 8]
    rsi = v5895;

    // 0x14215046f: xor rdi, r9
    rdi = t259;

    // 0x142150472: imul rdi, r8
    rdi = t260;

    // 0x142150480: mov rsi, r11
    rsi = v6073;

    // 0x142150483: mov r15, r11
    r15 = v6073;

    // 0x142150486: xor rsi, rdx
    rsi = t261;

    // 0x142150489: imul rsi, rdx
    rsi = t262;

    // 0x14215048d: mov rcx, rsi
    rcx = v6152;

    // 0x142150490: shr rcx, 0x3c
    rcx = t263;

    // 0x142150494: mov r8, rsi
    r8 = v6152;

    // 0x142150497: shr r8, 0x20
    r8 = t264;

    // 0x14215049b: shr r8, cl
    r8 = t265;

    // 0x14215049e: xor r8, rsi
    r8 = t266;

    // 0x1421504a1: imul r8, rdx
    r8 = t267;

    // 0x1421504a5: xor r8, rdi
    r8 = t268;

    // 0x1421504b2: xor rdx, r8
    rdx = t269;

    // 0x1421504bf: mov r9, r11
    r9 = v6073;

    // 0x1421504c2: xor r9, r8
    r9 = t270;

    // 0x1421504c5: imul r9, r8
    r9 = t271;

    // 0x1421504c9: mov rcx, r9
    rcx = v6219;

    // 0x1421504cc: shr rcx, 0x3c
    rcx = t272;

    // 0x1421504d0: mov rsi, r9
    rsi = v6219;

    // 0x1421504d3: shr rsi, 0x20
    rsi = t273;

    // 0x1421504d7: shr rsi, cl
    rsi = t274;

    // 0x1421504da: xor rsi, r9
    rsi = t275;

    // 0x1421504dd: imul rsi, r8
    rsi = t276;

    // 0x1421504e1: xor rsi, rdi
    rsi = t277;

    // 0x1421504ee: mov r9, r11
    r9 = v6073;

    // 0x1421504f1: xor r9, r8
    r9 = t278;

    // 0x1421504f4: imul r9, r8
    r9 = t279;

    // 0x1421504f8: mov rcx, r9
    rcx = v6277;

    // 0x1421504fb: shr rcx, 0x3c
    rcx = t280;

    // 0x1421504ff: mov r11, r9
    r11 = v6277;

    // 0x142150502: shr r11, 0x20
    r11 = t281;

    // 0x142150506: shr r11, cl
    r11 = t282;

    // 0x142150513: xor rcx, rsi
    rcx = t283;

    // 0x142150516: or rcx, rdx
    rcx = t284;

    // 0x142150519: xor r11, r9
    r11 = t285;

    // 0x14215051c: imul r11, r8
    r11 = t286;

    // 0x142150520: xor r11, rdi
    r11 = t287;

    // 0x14215052d: xor rdx, r11
    rdx = t288;

    // 0x142150530: mov r13d, ebx
    r13 = t289;

    // 0x142150533: mov r11, rbx
    r11 = v6059;

    // 0x142150536: and r13d, r10d
    r13 = t290;

    // 0x142150543: sub r8, rax
    r8 = t291;

    // 0x14215054b: add r8, rsi
    r8 = t292;

    // 0x14215054e: imul r8, r13
    r8 = t293;

    // 0x142150552: or rdx, rcx
    rdx = t294;

    // 0x14215055a: sete cl
    rcx = t295;

    // 0x14215055d: and ecx, r10d
    rcx = t296;

    // 0x142150560: mov r10, rcx
    r10 = v6398;

    // 0x142150571: mov rsi, r15
    rsi = v6143;

    // 0x142150574: xor rsi, rdx
    rsi = t297;

    // 0x142150577: imul rsi, rdx
    rsi = t298;

    // 0x14215057b: mov rcx, rsi
    rcx = v6429;

    // 0x14215057e: shr rcx, 0x3c
    rcx = t299;

    // 0x142150586: mov r12, rsi
    r12 = v6429;

    // 0x142150589: shr r12, 0x20
    r12 = t300;

    // 0x14215058d: shr r12, cl
    r12 = t301;

    // 0x142150590: xor r12, rsi
    r12 = t302;

    // 0x142150593: imul r12, rdx
    r12 = t303;

    // 0x142150597: xor r12, rdi
    r12 = t304;

    // 0x14215059a: add r8, rax
    r8 = t305;

    // 0x14215059d: mov rax, r12
    rax = v6480;

    // 0x1421505a0: sub rax, r8
    rax = t306;

    // 0x1421505ad: add r14, rax
    r14 = t307;

    // 0x1421505ba: mov rax, r15
    rax = v6143;

    // 0x1421505bd: xor rax, rbx
    rax = t308;

    // 0x1421505c0: imul rax, rbx
    rax = t309;

    // 0x1421505c4: mov rcx, rax
    rcx = v6526;

    // 0x1421505c7: shr rcx, 0x3c
    rcx = t310;

    // 0x1421505cb: mov rdx, rax
    rdx = v6526;

    // 0x1421505ce: shr rdx, 0x20
    rdx = t311;

    // 0x1421505d2: shr rdx, cl
    rdx = t312;

    // 0x1421505d5: xor rdx, rax
    rdx = t313;

    // 0x1421505e2: mov r9, r15
    r9 = v6143;

    // 0x1421505e5: xor r9, rdi
    r9 = t314;

    // 0x1421505e8: imul r9, rdi
    r9 = t315;

    // 0x1421505ec: mov rcx, r9
    rcx = v6573;

    // 0x1421505ef: shr rcx, 0x3c
    rcx = t316;

    // 0x1421505f3: mov rsi, r9
    rsi = v6573;

    // 0x1421505f6: shr rsi, 0x20
    rsi = t317;

    // 0x1421505fa: shr rsi, cl
    rsi = t318;

    // 0x1421505fd: imul rdx, rbx
    rdx = t319;

    // 0x142150601: xor rsi, r9
    rsi = t320;

    // 0x142150604: imul rsi, rdi
    rsi = t321;

    // 0x142150608: xor rdx, rsi
    rdx = t322;

    // 0x142150615: mov rdi, r15
    rdi = v6143;

    // 0x142150618: xor rdi, rax
    rdi = t323;

    // 0x14215061b: imul rdi, rax
    rdi = t324;

    // 0x14215061f: mov rcx, rdi
    rcx = v6635;

    // 0x142150622: shr rcx, 0x3c
    rcx = t325;

    // 0x142150626: mov r9, rdi
    r9 = v6635;

    // 0x142150629: shr r9, 0x20
    r9 = t326;

    // 0x14215062d: shr r9, cl
    r9 = t327;

    // 0x14215063a: xor rcx, rdx
    rcx = t328;

    // 0x14215063d: xor r9, rdi
    r9 = t329;

    // 0x142150640: imul r9, rax
    r9 = t330;

    // 0x142150644: xor r9, rsi
    r9 = t331;

    // 0x142150651: xor rax, r9
    rax = t332;

    // 0x142150654: or rax, rcx
    rax = t333;

    // 0x142150661: mov rdi, r15
    rdi = v6143;

    // 0x142150664: xor rdi, rdx
    rdi = t334;

    // 0x142150667: imul rdi, rdx
    rdi = t335;

    // 0x14215066b: mov rcx, rdi
    rcx = v6718;

    // 0x14215066e: shr rcx, 0x3c
    rcx = t336;

    // 0x142150672: mov r9, rdi
    r9 = v6718;

    // 0x142150675: shr r9, 0x20
    r9 = t337;

    // 0x142150679: shr r9, cl
    r9 = t338;

    // 0x14215067c: xor r9, rdi
    r9 = t339;

    // 0x14215067f: imul r9, rdx
    r9 = t340;

    // 0x142150683: xor r9, rsi
    r9 = t341;

    // 0x142150690: xor rcx, r9
    rcx = t342;

    // 0x142150693: imul r14, r10
    r14 = t343;

    // 0x142150697: mov r9, qword ptr [rbp - 0x28]
    r9 = v5210;

    // 0x14215069b: mov ebx, r9d
    rbx = t344;

    // 0x14215069e: and bl, r11b
    rbx = t345;

    // 0x1421506a1: lea r11, [r8 + r14]
    r11 = t346;

    // 0x1421506af: sub rdx, r11
    rdx = t347;

    // 0x1421506b2: movzx ebx, bl
    rbx = t348;

    // 0x1421506b5: imul rdx, rbx
    rdx = t349;

    // 0x1421506bb: or rcx, rax
    rcx = t350;

    // 0x1421506be: sete dil
    rdi = t351;

    // 0x1421506cc: mov rax, r15
    rax = v6143;

    // 0x1421506cf: xor rax, r10
    rax = t352;

    // 0x1421506d2: imul rax, r10
    rax = t353;

    // 0x1421506d6: mov rcx, rax
    rcx = v6837;

    // 0x1421506d9: shr rcx, 0x3c
    rcx = t354;

    // 0x1421506dd: mov r15, rax
    r15 = v6837;

    // 0x1421506e0: shr r15, 0x20
    r15 = t355;

    // 0x1421506e4: shr r15, cl
    r15 = t356;

    // 0x1421506e7: and edi, r9d
    rdi = t357;

    // 0x1421506ea: xor r15, rax
    r15 = t358;

    // 0x1421506ed: imul r15, r10
    r15 = t359;

    // 0x1421506f1: xor r15, rsi
    r15 = t360;

    // 0x1421506f4: sub r15, r8
    r15 = t361;

    // 0x1421506f7: sub r15, r14
    r15 = t362;

    // 0x1421506fa: sub r15, rdx
    r15 = t363;

    // 0x142150707: add rax, r15
    rax = t364;

    // 0x14215070a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5133;

    // 0x14215070e: add r11, rsi
    r11 = t365;

    // 0x142150711: add r11, rdx
    r11 = t366;

    // 0x142150714: imul rax, rdi
    rax = t367;

    // 0x142150722: add r11, rcx
    r11 = t368;

    // 0x142150725: add r11, rax
    r11 = t369;

    // 0x142150728: or rdi, rbx
    rdi = t370;

    // 0x14215072b: mov rax, qword ptr [rbp - 0x50]
    rax = v5146;

    // 0x14215072f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5599;

    // 0x142150733: sub rdx, rax
    rdx = t371;

    // 0x142150736: imul rdx, rdi
    rdx = t372;

    // 0x14215073a: add rdx, rax
    rdx = t373;

    // 0x14215073d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5050;

    // 0x14215075a: mov r10, qword ptr [rbp - 0x18]
    r10 = v5189;

    // 0x14215075e: xor rax, r10
    rax = t374;

    // 0x142150761: mov r9, qword ptr [rbp - 8]
    r9 = v6398;

    // 0x142150765: or r13, r9
    r13 = t375;

    // 0x142150768: imul rcx, r13
    rcx = t376;

    // 0x14215076c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5187;

    // 0x142150770: add rcx, rdx
    rcx = t377;

    // 0x142150773: mov r8, qword ptr [rbp - 0x68]
    r8 = v5159;

    // 0x142150777: sub rdx, r8
    rdx = t378;

    // 0x14215077a: add rdx, rax
    rdx = t379;

    // 0x142150787: add rax, rdx
    rax = t380;

    // 0x14215078a: imul rax, rdi
    rax = t381;

    // 0x14215078e: add rax, r8
    rax = t382;

    // 0x142150795: mov r14, qword ptr [rbp - 0x20]
    r14 = v5172;

    // 0x142150799: mov rax, r14
    rax = v7116;

    // 0x14215079c: mov r8, qword ptr [rbp - 0x58]
    r8 = v5320;

    // 0x1421507a0: sub rax, r8
    rax = t383;

    // 0x1421507a3: mov rdx, rdi
    rdx = v6966;

    // 0x1421507a6: or rdx, r13
    rdx = t384;

    // 0x1421507a9: imul rdx, rax
    rdx = t385;

    // 0x1421507ad: add rdx, r8
    rdx = t386;

    // 0x1421507c1: xor rax, r10
    rax = t387;

    // 0x1421507c4: mov r8, qword ptr [rbp - 0x78]
    r8 = v5212;

    // 0x1421507c8: sub rax, r8
    rax = t388;

    // 0x1421507d5: add rdx, rax
    rdx = t389;

    // 0x1421507d8: imul rdx, rdi
    rdx = t390;

    // 0x1421507dc: add rdx, r8
    rdx = t391;

    // 0x1421507f0: xor rax, r10
    rax = t392;

    // 0x1421507f3: mov r8, qword ptr [rbp - 0x60]
    r8 = v5277;

    // 0x1421507f7: sub rax, r8
    rax = v7216;

    // 0x142150804: add rdx, rax
    rdx = t393;

    // 0x142150807: imul rdx, r13
    rdx = t394;

    // 0x14215080b: mov r10, qword ptr [rbp - 0x30]
    r10 = v5446;

    // 0x14215080f: sub r10, r8
    r10 = v7247;

    // 0x142150812: sub r10, rdx
    r10 = t395;

    // 0x142150815: imul r10, rdi
    r10 = t396;

    // 0x142150819: add r10, rdx
    r10 = t397;

    // 0x14215081c: add r10, r8
    r10 = v7269;

    // 0x142150826: mov rax, r14
    rax = v7116;

    // 0x142150829: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5307;

    // 0x14215082d: sub rax, rdx
    rax = t398;

    // 0x142150830: imul rax, rdi
    rax = t399;

    // 0x142150834: add rax, rdx
    rax = t400;

    // 0x142150859: add rax, r12
    rax = t401;

    // 0x14215085c: imul rax, r9
    rax = t402;

    // 0x14215086a: add rdx, rsi
    rdx = t403;

    // 0x14215086d: add rdx, rax
    rdx = t404;

    // 0x142150877: mov r12, rbx
    r12 = v6997;

    // 0x142150884: imul r13, rax
    r13 = t405;

    // 0x142150892: add rax, r13
    rax = t406;

    // 0x142150895: imul rax, rdi
    rax = t407;

    // 0x142150899: add rcx, rax
    rcx = t408;

    // 0x1421508a6: add rax, rcx
    rax = t409;

    // 0x1421508a9: add rax, r11
    rax = t410;

    // 0x1421508b3: pop rbp
    rbp = v5106;

    // 0x1403de4bb: mov rsp, r12
    rsp = v7387;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6989;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7097;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7143;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7195;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7277;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7312;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7491;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7467;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7461;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t238;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5383;

    // 0x1401c0824: mov r8, rbx
    r8 = v7662;

    // 0x1401c0827: imul r8, rdx
    r8 = t411;

    // 0x1401c082b: mov r13, r8
    r13 = v7672;

    // 0x1401c082e: shr r13, 0x20
    r13 = t412;

    // 0x1401c0832: mov rcx, r8
    rcx = v7672;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t413;

    // 0x1401c0839: shr r13, cl
    r13 = t414;

    // 0x1401c083c: xor r13, r8
    r13 = t415;

    // 0x1401c083f: imul r13, rdx
    r13 = t416;

    // 0x1401c0843: xor r13, rbx
    r13 = t417;

    // 0x1401c0850: imul rcx, r13
    rcx = t418;

    // 0x1401c085e: xor r14, rcx
    r14 = t419;

    // 0x1401c0861: imul r14, rax
    r14 = t420;

    // 0x1401c086f: imul rax, r13
    rax = t421;

    // 0x1401c087a: neg rax
    rax = t422;

    // 0x1401c088b: imul rax, r13
    rax = t423;

    // 0x1401c0896: neg rax
    rax = t424;

    // 0x1401c08a7: imul rax, r13
    rax = t425;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t426;

    // 0x1401c08b8: xor rbp, rax
    rbp = t427;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7754;

    // 0x1401c08c5: imul r12, r13
    r12 = t428;

    // 0x1401c08d0: sub rax, r12
    rax = t429;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7789;

    // 0x14014ff78: mov rsi, r8
    rsi = v7826;

    // 0x14014ff7b: mov rax, rcx
    rax = v7805;

    // 0x14014ff88: mov r10, rsi
    r10 = v7896;

    // 0x14014ff8b: imul r10, r8
    r10 = t430;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7904;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t431;

    // 0x14014ff96: mov rcx, r10
    rcx = v7904;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t432;

    // 0x14014ff9d: shr rbx, cl
    rbx = t433;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7772;

    // 0x14014ffa3: xor rbx, r10
    rbx = t434;

    // 0x14014ffa6: imul rbx, r8
    rbx = t435;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t436;

    // 0x14014ffb1: or rax, r9
    rax = v7798;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t437;

    // 0x14014ffc9: neg rcx
    rcx = t438;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t439;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t440;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t441;

    // 0x14014fff8: imul rdx, rbx
    rdx = t442;

    // 0x140150003: sub r9, rdx
    r9 = t443;

    // 0x140150006: mov rdx, rax
    rdx = v7960;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v8023;

    // 0x140097d94: mov rax, rcx
    rax = v8000;

    // 0x140097da1: mov r10, rcx
    r10 = v8000;

    // 0x140097da4: imul r10, rdx
    r10 = t444;

    // 0x140097da8: mov rsi, r10
    rsi = v8081;

    // 0x140097dab: shr rsi, 0x20
    rsi = t445;

    // 0x140097daf: mov rcx, r10
    rcx = v8081;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t446;

    // 0x140097db6: shr rsi, cl
    rsi = t447;

    // 0x140097db9: xor rsi, r10
    rsi = t448;

    // 0x140097dbc: imul rsi, rdx
    rsi = t449;

    // 0x140097dc0: xor rsi, rax
    rsi = t450;

    // 0x140097dcd: imul rax, rsi
    rax = t451;

    // 0x140097ddb: xor rcx, rax
    rcx = t452;

    // 0x140097de8: imul rax, rsi
    rax = t453;

    // 0x140097df6: xor r11, rax
    r11 = t454;

    // 0x140097e03: imul rax, rsi
    rax = t455;

    // 0x140097e11: xor rsi, rax
    rsi = t456;

    // 0x140097e14: mov r10, rcx
    r10 = v8136;

    // 0x140097e1c: mov rax, r10
    rax = v8173;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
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
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t471;
    *(uint8_t*)0x7fff001fee96 = t472;
    *(uint8_t*)0x7fff001fee95 = t473;
    *(uint8_t*)0x7fff001fee94 = t474;
    *(uint8_t*)0x7fff001fee93 = t475;
    *(uint8_t*)0x7fff001fee92 = t476;
    *(uint8_t*)0x7fff001fee91 = t477;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t478;
    *(uint8_t*)0x7fff001feece = t479;
    *(uint8_t*)0x7fff001feecd = t480;
    *(uint8_t*)0x7fff001feecc = t481;
    *(uint8_t*)0x7fff001feecb = t482;
    *(uint8_t*)0x7fff001feeca = t483;
    *(uint8_t*)0x7fff001feec9 = t484;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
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
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t499;
    *(uint8_t*)0x7fff001fef3e = t500;
    *(uint8_t*)0x7fff001fef3d = t501;
    *(uint8_t*)0x7fff001fef3c = t502;
    *(uint8_t*)0x7fff001fef3b = t503;
    *(uint8_t*)0x7fff001fef3a = t504;
    *(uint8_t*)0x7fff001fef39 = t505;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t506;
    *(uint8_t*)0x7fff001fef46 = t507;
    *(uint8_t*)0x7fff001fef45 = t508;
    *(uint8_t*)0x7fff001fef44 = t509;
    *(uint8_t*)0x7fff001fef43 = t510;
    *(uint8_t*)0x7fff001fef42 = t511;
    *(uint8_t*)0x7fff001fef41 = t512;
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
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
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
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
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
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ec07a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414655cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414655d9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1414655ee: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1421500e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421500ef: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1421500f8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t541;
    *(uint8_t*)0x7fff001fede6 = t542;
    *(uint8_t*)0x7fff001fede5 = t543;
    *(uint8_t*)0x7fff001fede4 = t544;
    *(uint8_t*)0x7fff001fede3 = t545;
    *(uint8_t*)0x7fff001fede2 = t546;
    *(uint8_t*)0x7fff001fede1 = t547;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x142150101: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t548;
    *(uint8_t*)0x7fff001fedce = t549;
    *(uint8_t*)0x7fff001fedcd = t550;
    *(uint8_t*)0x7fff001fedcc = t551;
    *(uint8_t*)0x7fff001fedcb = t552;
    *(uint8_t*)0x7fff001fedca = t553;
    *(uint8_t*)0x7fff001fedc9 = t554;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x14215010d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t555;
    *(uint8_t*)0x7fff001fee16 = t556;
    *(uint8_t*)0x7fff001fee15 = t557;
    *(uint8_t*)0x7fff001fee14 = t558;
    *(uint8_t*)0x7fff001fee13 = t559;
    *(uint8_t*)0x7fff001fee12 = t560;
    *(uint8_t*)0x7fff001fee11 = t561;
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x142150135: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xff009452b4ad2548;

    // 0x142150146: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t562;
    *(uint8_t*)0x7fff001fedbe = t563;
    *(uint8_t*)0x7fff001fedbd = t564;
    *(uint8_t*)0x7fff001fedbc = t565;
    *(uint8_t*)0x7fff001fedbb = t566;
    *(uint8_t*)0x7fff001fedba = t567;
    *(uint8_t*)0x7fff001fedb9 = t568;
    *(uint64_t*)0x7fff001fedb8 = v2884;

    // 0x142150161: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2859;

    // 0x142150180: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2949;

    // 0x142150188: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2882;

    // 0x14215019c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t569;
    *(uint8_t*)0x7fff001fedc6 = t570;
    *(uint8_t*)0x7fff001fedc5 = t571;
    *(uint8_t*)0x7fff001fedc4 = t572;
    *(uint8_t*)0x7fff001fedc3 = t573;
    *(uint8_t*)0x7fff001fedc2 = t574;
    *(uint8_t*)0x7fff001fedc1 = t575;
    *(uint64_t*)0x7fff001fedc0 = v2979;

    // 0x1421501a8: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2992;

    // 0x1421501ee: mov qword ptr [rdx + r8], rsi
    *(uint64_t*)0x7fff001fedb0 = v3055;

    // 0x14215022c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3118;

    // 0x142150297: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2861;

    // 0x1421502ab: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3250;

    // 0x142150360: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t576;
    *(uint8_t*)0x7fff001fedfe = t577;
    *(uint8_t*)0x7fff001fedfd = t578;
    *(uint8_t*)0x7fff001fedfc = t579;
    *(uint8_t*)0x7fff001fedfb = t580;
    *(uint8_t*)0x7fff001fedfa = t581;
    *(uint8_t*)0x7fff001fedf9 = t582;
    *(uint64_t*)0x7fff001fedf8 = v3271;

    // 0x1421503b8: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3564;

    // 0x1421503c9: mov qword ptr [r9 + r8], rax
    *(uint64_t*)0x7fff001fedb0 = v3593;

    // 0x1421503f5: mov qword ptr [r15 + r8], rax
    *(uint64_t*)0x7fff001fedb0 = v3593;

    // 0x1421503f9: mov dword ptr [r10 + r8], r13d
    *(uint32_t*)0x7fff001fedb0 = 0xddd1106e;

    // 0x142150416: cmp r11, rcx
    *(bytes<0>*)<sym> = t583;

    // 0x14215041c: and eax, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x142150433: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x11cccb168d0b8cb2;

    // 0x14215046b: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xf8;
    *(uint8_t*)0x7fff001fedb6 = 0x11;
    *(uint8_t*)0x7fff001fedb5 = 0xae;
    *(uint8_t*)0x7fff001fedb4 = 0xd7;
    *(uint8_t*)0x7fff001fedb3 = 0xde;
    *(uint8_t*)0x7fff001fedb2 = 0x50;
    *(uint8_t*)0x7fff001fedb1 = 0x57;
    *(uint64_t*)0x7fff001fedb0 = v3782;

    // 0x14215055d: and ecx, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x142150563: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t586;
    *(uint8_t*)0x7fff001fee2e = t587;
    *(uint8_t*)0x7fff001fee2d = t588;
    *(uint8_t*)0x7fff001fee2c = t589;
    *(uint8_t*)0x7fff001fee2b = t590;
    *(uint8_t*)0x7fff001fee2a = t591;
    *(uint8_t*)0x7fff001fee29 = t592;
    *(uint64_t*)0x7fff001fee28 = v4065;

    // 0x142150582: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x142150741: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v4621;

    // 0x142150744: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v4652;

    // 0x142150791: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v4760;

    // 0x1421507b0: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t614;
    *(uint8_t*)0x7fff001feece = t615;
    *(uint8_t*)0x7fff001feecd = t616;
    *(uint8_t*)0x7fff001feecc = t617;
    *(uint8_t*)0x7fff001feecb = t618;
    *(uint8_t*)0x7fff001feeca = t619;
    *(uint8_t*)0x7fff001feec9 = t620;
    *(uint64_t*)0x7fff001feec8 = v4806;

    // 0x1421507df: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v4858;

    // 0x14215081f: mov qword ptr [rbx + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v4940;

    // 0x142150837: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v4975;

    // 0x142150848: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4994;

    // 0x142150870: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t635;
    *(uint8_t*)0x7fff001fefe6 = t636;
    *(uint8_t*)0x7fff001fefe5 = t637;
    *(uint8_t*)0x7fff001fefe4 = t638;
    *(uint8_t*)0x7fff001fefe3 = t639;
    *(uint8_t*)0x7fff001fefe2 = t640;
    *(uint8_t*)0x7fff001fefe1 = t641;
    *(uint64_t*)0x7fff001fefe0 = v5031;

    // 0x1421500e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t642;
    *(uint8_t*)0x7fff001fee36 = t643;
    *(uint8_t*)0x7fff001fee35 = t644;
    *(uint8_t*)0x7fff001fee34 = t645;
    *(uint8_t*)0x7fff001fee33 = t646;
    *(uint8_t*)0x7fff001fee32 = t647;
    *(uint8_t*)0x7fff001fee31 = t648;
    *(uint64_t*)0x7fff001fee30 = v5106;

    // 0x1421500ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t649;
    *(uint8_t*)0x7fff001fedee = t650;
    *(uint8_t*)0x7fff001feded = t651;
    *(uint8_t*)0x7fff001fedec = t652;
    *(uint8_t*)0x7fff001fedeb = t653;
    *(uint8_t*)0x7fff001fedea = t654;
    *(uint8_t*)0x7fff001fede9 = t655;
    *(uint64_t*)0x7fff001fede8 = v5133;

    // 0x1421500f8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t656;
    *(uint8_t*)0x7fff001fede6 = t657;
    *(uint8_t*)0x7fff001fede5 = t658;
    *(uint8_t*)0x7fff001fede4 = t659;
    *(uint8_t*)0x7fff001fede3 = t660;
    *(uint8_t*)0x7fff001fede2 = t661;
    *(uint8_t*)0x7fff001fede1 = t662;
    *(uint64_t*)0x7fff001fede0 = v5146;

    // 0x142150101: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t663;
    *(uint8_t*)0x7fff001fedce = t664;
    *(uint8_t*)0x7fff001fedcd = t665;
    *(uint8_t*)0x7fff001fedcc = t666;
    *(uint8_t*)0x7fff001fedcb = t667;
    *(uint8_t*)0x7fff001fedca = t668;
    *(uint8_t*)0x7fff001fedc9 = t669;
    *(uint64_t*)0x7fff001fedc8 = v5159;

    // 0x14215010d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t670;
    *(uint8_t*)0x7fff001fee16 = t671;
    *(uint8_t*)0x7fff001fee15 = t672;
    *(uint8_t*)0x7fff001fee14 = t673;
    *(uint8_t*)0x7fff001fee13 = t674;
    *(uint8_t*)0x7fff001fee12 = t675;
    *(uint8_t*)0x7fff001fee11 = t676;
    *(uint64_t*)0x7fff001fee10 = v5172;

    // 0x142150135: cmp rdi, rax
    *(bytes<0>*)<sym> = t677;

    // 0x142150146: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t678;
    *(uint8_t*)0x7fff001fedbe = t679;
    *(uint8_t*)0x7fff001fedbd = t680;
    *(uint8_t*)0x7fff001fedbc = t681;
    *(uint8_t*)0x7fff001fedbb = t682;
    *(uint8_t*)0x7fff001fedba = t683;
    *(uint8_t*)0x7fff001fedb9 = t684;
    *(uint64_t*)0x7fff001fedb8 = v5212;

    // 0x142150161: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v5187;

    // 0x142150180: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5277;

    // 0x142150188: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5210;

    // 0x14215019c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t685;
    *(uint8_t*)0x7fff001fedc6 = t686;
    *(uint8_t*)0x7fff001fedc5 = t687;
    *(uint8_t*)0x7fff001fedc4 = t688;
    *(uint8_t*)0x7fff001fedc3 = t689;
    *(uint8_t*)0x7fff001fedc2 = t690;
    *(uint8_t*)0x7fff001fedc1 = t691;
    *(uint64_t*)0x7fff001fedc0 = v5307;

    // 0x1421501a8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xde;
    *(uint8_t*)0x7fff001fedde = 0xb8;
    *(uint8_t*)0x7fff001feddd = 0xce;
    *(uint8_t*)0x7fff001feddc = 0xf;
    *(uint8_t*)0x7fff001feddb = 0xfe;
    *(uint8_t*)0x7fff001fedda = 0x54;
    *(uint8_t*)0x7fff001fedd9 = 0xe4;
    *(uint64_t*)0x7fff001fedd8 = v5320;

    // 0x1421501ac: mov byte ptr [rax + r8], sil
    *(uint8_t*)0x140331f80 = 0x0;

    // 0x1421501ee: mov qword ptr [rdx + r8], rsi
    *(uint8_t*)0x7fff001ff03f = t692;
    *(uint8_t*)0x7fff001ff03e = t693;
    *(uint8_t*)0x7fff001ff03d = t694;
    *(uint8_t*)0x7fff001ff03c = t695;
    *(uint8_t*)0x7fff001ff03b = t696;
    *(uint8_t*)0x7fff001ff03a = t697;
    *(uint8_t*)0x7fff001ff039 = t698;
    *(uint64_t*)0x7fff001ff038 = v5383;

    // 0x14215022c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t699;
    *(uint8_t*)0x7fff001fee06 = t700;
    *(uint8_t*)0x7fff001fee05 = t701;
    *(uint8_t*)0x7fff001fee04 = t702;
    *(uint8_t*)0x7fff001fee03 = t703;
    *(uint8_t*)0x7fff001fee02 = t704;
    *(uint8_t*)0x7fff001fee01 = t705;
    *(uint64_t*)0x7fff001fee00 = v5446;

    // 0x142150297: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t706;
    *(uint8_t*)0x7fff001fee1e = t707;
    *(uint8_t*)0x7fff001fee1d = t708;
    *(uint8_t*)0x7fff001fee1c = t709;
    *(uint8_t*)0x7fff001fee1b = t710;
    *(uint8_t*)0x7fff001fee1a = t711;
    *(uint8_t*)0x7fff001fee19 = t712;
    *(uint64_t*)0x7fff001fee18 = v5189;

    // 0x1421502ab: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t713;
    *(uint8_t*)0x7fff001fee26 = t714;
    *(uint8_t*)0x7fff001fee25 = t715;
    *(uint8_t*)0x7fff001fee24 = t716;
    *(uint8_t*)0x7fff001fee23 = t717;
    *(uint8_t*)0x7fff001fee22 = t718;
    *(uint8_t*)0x7fff001fee21 = t719;
    *(uint64_t*)0x7fff001fee20 = v5578;

    // 0x142150360: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t720;
    *(uint8_t*)0x7fff001fedfe = t721;
    *(uint8_t*)0x7fff001fedfd = t722;
    *(uint8_t*)0x7fff001fedfc = t723;
    *(uint8_t*)0x7fff001fedfb = t724;
    *(uint8_t*)0x7fff001fedfa = t725;
    *(uint8_t*)0x7fff001fedf9 = t726;
    *(uint64_t*)0x7fff001fedf8 = v5599;

    // 0x1421503a3: mov r13d, r8d
    *(bytes<0>*)<sym> = t727;

    // 0x1421503a6: xor r13d, 0x57638e48
    *(bytes<0>*)<sym> = t728;

    // 0x1421503ad: add r13d, 0x35a5f4b7
    *(bytes<0>*)<sym> = t729;

    // 0x1421503b8: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t730;
    *(uint8_t*)0x7fff001fee2e = t731;
    *(uint8_t*)0x7fff001fee2d = t732;
    *(uint8_t*)0x7fff001fee2c = t733;
    *(uint8_t*)0x7fff001fee2b = t734;
    *(uint8_t*)0x7fff001fee2a = t735;
    *(uint8_t*)0x7fff001fee29 = t736;
    *(uint64_t*)0x7fff001fee28 = v5895;

    // 0x1421503c9: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001ff02f = t737;
    *(uint8_t*)0x7fff001ff02e = t738;
    *(uint8_t*)0x7fff001ff02d = t739;
    *(uint8_t*)0x7fff001ff02c = t740;
    *(uint8_t*)0x7fff001ff02b = t741;
    *(uint8_t*)0x7fff001ff02a = t742;
    *(uint8_t*)0x7fff001ff029 = t743;
    *(uint64_t*)0x7fff001ff028 = v5924;

    // 0x1421503f5: mov qword ptr [r15 + r8], rax
    *(uint8_t*)0x7fff001ff037 = t737;
    *(uint8_t*)0x7fff001ff036 = t738;
    *(uint8_t*)0x7fff001ff035 = t739;
    *(uint8_t*)0x7fff001ff034 = t740;
    *(uint8_t*)0x7fff001ff033 = t741;
    *(uint8_t*)0x7fff001ff032 = t742;
    *(uint8_t*)0x7fff001ff031 = t743;
    *(uint64_t*)0x7fff001ff030 = v5924;

    // 0x1421503f9: mov dword ptr [r10 + r8], r13d
    *(uint8_t*)0x7fff001ff023 = t744;
    *(uint8_t*)0x7fff001ff022 = t745;
    *(uint8_t*)0x7fff001ff021 = t746;
    *(uint8_t*)0x7fff001ff020 = t747;
    *(uint32_t*)0x7fff001ff020 = v5886;

    // 0x142150416: cmp r11, rcx
    *(bytes<0>*)<sym> = t748;

    // 0x14215041c: and eax, ebx
    *(bytes<0>*)<sym> = t749;

    // 0x142150433: cmp rbx, rcx
    *(bytes<0>*)<sym> = t750;

    // 0x14215046b: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = t751;
    *(uint8_t*)0x7fff001ff00e = t752;
    *(uint8_t*)0x7fff001ff00d = t753;
    *(uint8_t*)0x7fff001ff00c = t754;
    *(uint8_t*)0x7fff001ff00b = t755;
    *(uint8_t*)0x7fff001ff00a = t756;
    *(uint8_t*)0x7fff001ff009 = t757;
    *(uint64_t*)0x7fff001ff008 = v6113;

    // 0x142150530: mov r13d, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x142150536: and r13d, r10d
    *(bytes<0>*)<sym> = t759;

    // 0x14215055d: and ecx, r10d
    *(bytes<0>*)<sym> = t760;

    // 0x142150563: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t761;
    *(uint8_t*)0x7fff001fee2e = t762;
    *(uint8_t*)0x7fff001fee2d = t763;
    *(uint8_t*)0x7fff001fee2c = t764;
    *(uint8_t*)0x7fff001fee2b = t765;
    *(uint8_t*)0x7fff001fee2a = t766;
    *(uint8_t*)0x7fff001fee29 = t767;
    *(uint64_t*)0x7fff001fee28 = v6398;

    // 0x142150582: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v5050;

    // 0x14215069b: mov ebx, r9d
    *(bytes<0>*)<sym> = t768;

    // 0x1421506b2: movzx ebx, bl
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x1421506e7: and edi, r9d
    *(bytes<0>*)<sym> = t771;

    // 0x142150741: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001fee47 = t772;
    *(uint8_t*)0x7fff001fee46 = t773;
    *(uint8_t*)0x7fff001fee45 = t774;
    *(uint8_t*)0x7fff001fee44 = t775;
    *(uint8_t*)0x7fff001fee43 = t776;
    *(uint8_t*)0x7fff001fee42 = t777;
    *(uint8_t*)0x7fff001fee41 = t778;
    *(uint64_t*)0x7fff001fee40 = v6958;

    // 0x142150744: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t779;
    *(uint8_t*)0x7fff001fee4e = t780;
    *(uint8_t*)0x7fff001fee4d = t781;
    *(uint8_t*)0x7fff001fee4c = t782;
    *(uint8_t*)0x7fff001fee4b = t783;
    *(uint8_t*)0x7fff001fee4a = t784;
    *(uint8_t*)0x7fff001fee49 = t785;
    *(uint64_t*)0x7fff001fee48 = v6989;

    // 0x142150791: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t786;
    *(uint8_t*)0x7fff001fee76 = t787;
    *(uint8_t*)0x7fff001fee75 = t788;
    *(uint8_t*)0x7fff001fee74 = t789;
    *(uint8_t*)0x7fff001fee73 = t790;
    *(uint8_t*)0x7fff001fee72 = t791;
    *(uint8_t*)0x7fff001fee71 = t792;
    *(uint64_t*)0x7fff001fee70 = v7097;

    // 0x1421507b0: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t793;
    *(uint8_t*)0x7fff001feece = t794;
    *(uint8_t*)0x7fff001feecd = t795;
    *(uint8_t*)0x7fff001feecc = t796;
    *(uint8_t*)0x7fff001feecb = t797;
    *(uint8_t*)0x7fff001feeca = t798;
    *(uint8_t*)0x7fff001feec9 = t799;
    *(uint64_t*)0x7fff001feec8 = v7143;

    // 0x1421507df: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t800;
    *(uint8_t*)0x7fff001fef2e = t801;
    *(uint8_t*)0x7fff001fef2d = t802;
    *(uint8_t*)0x7fff001fef2c = t803;
    *(uint8_t*)0x7fff001fef2b = t804;
    *(uint8_t*)0x7fff001fef2a = t805;
    *(uint8_t*)0x7fff001fef29 = t806;
    *(uint64_t*)0x7fff001fef28 = v7195;

    // 0x14215081f: mov qword ptr [rbx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t807;
    *(uint8_t*)0x7fff001fef36 = t808;
    *(uint8_t*)0x7fff001fef35 = t809;
    *(uint8_t*)0x7fff001fef34 = t810;
    *(uint8_t*)0x7fff001fef33 = t811;
    *(uint8_t*)0x7fff001fef32 = t812;
    *(uint8_t*)0x7fff001fef31 = t813;
    *(uint64_t*)0x7fff001fef30 = v7277;

    // 0x142150837: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t814;
    *(uint8_t*)0x7fff001fefb6 = t815;
    *(uint8_t*)0x7fff001fefb5 = t816;
    *(uint8_t*)0x7fff001fefb4 = t817;
    *(uint8_t*)0x7fff001fefb3 = t818;
    *(uint8_t*)0x7fff001fefb2 = t819;
    *(uint8_t*)0x7fff001fefb1 = t820;
    *(uint64_t*)0x7fff001fefb0 = v7312;

    // 0x142150848: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7331;

    // 0x142150870: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t821;
    *(uint8_t*)0x7fff001fefe6 = t822;
    *(uint8_t*)0x7fff001fefe5 = t823;
    *(uint8_t*)0x7fff001fefe4 = t824;
    *(uint8_t*)0x7fff001fefe3 = t825;
    *(uint8_t*)0x7fff001fefe2 = t826;
    *(uint8_t*)0x7fff001fefe1 = t827;
    *(uint64_t*)0x7fff001fefe0 = v7368;

    // 0x1403de4be: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1403de4c3;

    // 0x1403de4cb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x1403de4cf;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t828;
    *(uint8_t*)0x7fff001feff6 = t829;
    *(uint8_t*)0x7fff001feff5 = t830;
    *(uint8_t*)0x7fff001feff4 = t831;
    *(uint8_t*)0x7fff001feff3 = t832;
    *(uint8_t*)0x7fff001feff2 = t833;
    *(uint8_t*)0x7fff001feff1 = t834;
    *(uint64_t*)0x7fff001feff0 = v7497;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t835;
    *(uint8_t*)0x7fff001fefee = t836;
    *(uint8_t*)0x7fff001fefed = t837;
    *(uint8_t*)0x7fff001fefec = t838;
    *(uint8_t*)0x7fff001fefeb = t839;
    *(uint8_t*)0x7fff001fefea = t840;
    *(uint8_t*)0x7fff001fefe9 = t841;
    *(uint64_t*)0x7fff001fefe8 = v7473;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t842;
    *(uint8_t*)0x7fff001fefe6 = t843;
    *(uint8_t*)0x7fff001fefe5 = t844;
    *(uint8_t*)0x7fff001fefe4 = t845;
    *(uint8_t*)0x7fff001fefe3 = t846;
    *(uint8_t*)0x7fff001fefe2 = t847;
    *(uint8_t*)0x7fff001fefe1 = t848;
    *(uint64_t*)0x7fff001fefe0 = v7495;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7471;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t849;
    *(uint8_t*)0x7fff001fefd6 = t850;
    *(uint8_t*)0x7fff001fefd5 = t851;
    *(uint8_t*)0x7fff001fefd4 = t852;
    *(uint8_t*)0x7fff001fefd3 = t853;
    *(uint8_t*)0x7fff001fefd2 = t854;
    *(uint8_t*)0x7fff001fefd1 = t855;
    *(uint64_t*)0x7fff001fefd0 = v7481;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t856;
    *(uint8_t*)0x7fff001fefce = t857;
    *(uint8_t*)0x7fff001fefcd = t858;
    *(uint8_t*)0x7fff001fefcc = t859;
    *(uint8_t*)0x7fff001fefcb = t860;
    *(uint8_t*)0x7fff001fefca = t861;
    *(uint8_t*)0x7fff001fefc9 = t862;
    *(uint64_t*)0x7fff001fefc8 = v7513;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t863;
    *(uint8_t*)0x7fff001fefc6 = t864;
    *(uint8_t*)0x7fff001fefc5 = t865;
    *(uint8_t*)0x7fff001fefc4 = t866;
    *(uint8_t*)0x7fff001fefc3 = t867;
    *(uint8_t*)0x7fff001fefc2 = t868;
    *(uint8_t*)0x7fff001fefc1 = t869;
    *(uint64_t*)0x7fff001fefc0 = v7503;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t870;
    *(uint8_t*)0x7fff001fefbe = t871;
    *(uint8_t*)0x7fff001fefbd = t872;
    *(uint8_t*)0x7fff001fefbc = t873;
    *(uint8_t*)0x7fff001fefbb = t874;
    *(uint8_t*)0x7fff001fefba = t875;
    *(uint8_t*)0x7fff001fefb9 = t876;
    *(uint64_t*)0x7fff001fefb8 = v7511;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t877;
    *(uint8_t*)0x7fff001fef16 = t878;
    *(uint8_t*)0x7fff001fef15 = t879;
    *(uint8_t*)0x7fff001fef14 = t880;
    *(uint8_t*)0x7fff001fef13 = t881;
    *(uint8_t*)0x7fff001fef12 = t882;
    *(uint8_t*)0x7fff001fef11 = t883;
    *(uint64_t*)0x7fff001fef10 = v7517;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = t884;
    *(uint8_t*)0x7fff001feed6 = t885;
    *(uint8_t*)0x7fff001feed5 = t886;
    *(uint8_t*)0x7fff001feed4 = t887;
    *(uint8_t*)0x7fff001feed3 = t888;
    *(uint8_t*)0x7fff001feed2 = t889;
    *(uint8_t*)0x7fff001feed1 = t890;
    *(uint64_t*)0x7fff001feed0 = v7734;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t891;
    *(uint8_t*)0x7fff001feece = t892;
    *(uint8_t*)0x7fff001feecd = t893;
    *(uint8_t*)0x7fff001feecc = t894;
    *(uint8_t*)0x7fff001feecb = t895;
    *(uint8_t*)0x7fff001feeca = t896;
    *(uint8_t*)0x7fff001feec9 = t897;
    *(uint64_t*)0x7fff001feec8 = v7645;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t898;
    *(uint8_t*)0x7fff001feec6 = t899;
    *(uint8_t*)0x7fff001feec5 = t900;
    *(uint8_t*)0x7fff001feec4 = t901;
    *(uint8_t*)0x7fff001feec3 = t902;
    *(uint8_t*)0x7fff001feec2 = t903;
    *(uint8_t*)0x7fff001feec1 = t904;
    *(uint64_t*)0x7fff001feec0 = v7643;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = t905;
    *(uint8_t*)0x7fff001feebe = t906;
    *(uint8_t*)0x7fff001feebd = t907;
    *(uint8_t*)0x7fff001feebc = t908;
    *(uint8_t*)0x7fff001feebb = t909;
    *(uint8_t*)0x7fff001feeba = t910;
    *(uint8_t*)0x7fff001feeb9 = t911;
    *(uint64_t*)0x7fff001feeb8 = v7662;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = t912;
    *(uint8_t*)0x7fff001fee86 = t913;
    *(uint8_t*)0x7fff001fee85 = t914;
    *(uint8_t*)0x7fff001fee84 = t915;
    *(uint8_t*)0x7fff001fee83 = t916;
    *(uint8_t*)0x7fff001fee82 = t917;
    *(uint8_t*)0x7fff001fee81 = t918;
    *(uint64_t*)0x7fff001fee80 = v7896;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7933;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = t919;
    *(uint8_t*)0x7fff001fee76 = t920;
    *(uint8_t*)0x7fff001fee75 = t921;
    *(uint8_t*)0x7fff001fee74 = t922;
    *(uint8_t*)0x7fff001fee73 = t923;
    *(uint8_t*)0x7fff001fee72 = t924;
    *(uint8_t*)0x7fff001fee71 = t925;
    *(uint64_t*)0x7fff001fee70 = v7946;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t926;
```
