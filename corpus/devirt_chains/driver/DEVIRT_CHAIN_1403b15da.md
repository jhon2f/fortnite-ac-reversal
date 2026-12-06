# Devirtualized pseudocode — chain driver_1403b15da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b15da` |
| seed | `0x8f6b31c55dcbcbac` |
| insns_emulated | `3957` |
| expected_insns | `1503` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25878` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1459 |
| raw mem_writes | 6096 |
| stmts after lifting | 2925 |
| constant-only writes before fold | 1206 |
| constant-only writes after fold  | 1206 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 774 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.85 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2587a
```

## CSE common sub-expressions

```
    t1 = (v2890 + v2871)
    t2 = (v3792 ^ v3790)
    t3 = (v3794 * v3790)
    t4 = (v3805 >> 0x3c)
    t5 = (v3814 >> 0x20)
    t6 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
    t7 = (v3832 ^ v3830)
    t8 = (v3834 * v3830)
    t9 = (v3845 >> 0x3c)
   t10 = (v3854 >> 0x20)
   t11 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
   t12 = (v3823 ^ v3801)
   t13 = (v3870 * v3790)
   t14 = (v3863 ^ v3841)
   t15 = (v3881 * v3830)
   t16 = (v3894 ^ v3892)
   t17 = (v3896 * v3892)
   t18 = (v3907 >> 0x3c)
   t19 = (v3916 >> 0x20)
   t20 = (v3918 >> (zext<64>(extract<7:0>(v3909)) & 0x3f))
   t21 = (v3925 ^ v3903)
   t22 = (v3932 * v3892)
   t23 = (v3939 ^ v3877)
   t24 = (v3952 ^ v3950)
   t25 = (v3954 * v3950)
   t26 = (v3965 >> 0x3c)
   t27 = (v3974 >> 0x20)
   t28 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t29 = (v3990 ^ v3943)
   t30 = (v3983 ^ v3961)
   t31 = (v3999 * v3950)
   t32 = (v4006 ^ v3877)
   t33 = (v4017 ^ v4010)
   t34 = (v3888 ^ v3877)
   t35 = (v4044 + v4026)
   t36 = (v4019 | v3992)
   t37 = concat(0x0, ((v4066 == 1) ? 0x1 : 0x0))
   t38 = (v3100 ^ v4070)
   t39 = (v4072 * v4070)
   t40 = (v4083 >> 0x3c)
   t41 = (v4092 >> 0x20)
   t42 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t43 = (v4101 ^ v4079)
   t44 = (v4108 * v4070)
   t45 = (v4115 ^ v3877)
   t46 = concat(0x0, ((v4134 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4140)
   t48 = (v4165 ^ v4161)
   t49 = (v4167 * v4161)
   t50 = (v4178 >> 0x3c)
   t51 = (v4187 >> 0x20)
   t52 = (v4189 >> (zext<64>(extract<7:0>(v4180)) & 0x3f))
   t53 = (v4196 ^ v4174)
   t54 = (v4212 ^ v4210)
   t55 = (v4214 * v4210)
   t56 = (v4225 >> 0x3c)
   t57 = (v4234 >> 0x20)
   t58 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t59 = (v4203 * v4161)
   t60 = (v4243 ^ v4221)
   t61 = (v4254 * v4210)
   t62 = (v4261 ^ v4250)
   t63 = (v4274 ^ v4272)
   t64 = (v4276 * v4272)
   t65 = (v4287 >> 0x3c)
   t66 = (v4296 >> 0x20)
   t67 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t68 = (v4312 ^ v4265)
   t69 = (v4305 ^ v4283)
   t70 = (v4321 * v4272)
   t71 = (v4328 ^ v4250)
   t72 = (v4339 ^ v4332)
   t73 = (v4046 * v4148)
   t74 = (v4374 - v4348)
   t75 = (v4341 | v4314)
   t76 = concat(0x0, ((v4393 == 1) ? 0x1 : 0x0))
   t77 = (v4399 ^ v4397)
   t78 = (v4401 * v4397)
   t79 = (v4412 >> 0x3c)
   t80 = (v4421 >> 0x20)
   t81 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t82 = (v4430 ^ v4408)
   t83 = (v4450 * v4397)
   t84 = concat(0x0, (0x1 & ((v4393 == 1) ? 0x1 : 0x0)))
   t85 = (v4457 ^ v4250)
   t86 = concat(0x0, ((v4485 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4492)
   t88 = zext<?>(v4495)
   t89 = (v4518 ^ v4516)
   t90 = (v4520 * v4516)
   t91 = (v4531 >> 0x3c)
   t92 = (v4540 >> 0x20)
   t93 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t94 = (v4549 ^ v4527)
   t95 = (v4556 * v4516)
   t96 = (v4563 ^ v4250)
   t97 = (v4384 + v4348)
   t98 = (v4567 - v4574)
   t99 = (v4590 + v4582)
  t100 = (v4592 * v4503)
  t101 = (v4600 + v4574)
  t102 = (v4812 - v4604)
  t103 = (v5007 - v4604)
  t104 = (v5014 - v4835)
  t105 = (v5072 + v5022)
  t106 = (v5316 + v4604)
  t107 = (v5326 - v5318)
  t108 = (v5422 - v4604)
  t109 = (v5429 - v4835)
  t110 = (v5461 + v5453)
  t111 = (v5318 + v3061)
  t112 = (v5512 & v4163)
  t113 = (v5514 + v5514)
  t114 = (v5529 + v4163)
  t115 = (v5531 - v5521)
  t116 = (v5533 & v5543)
  t117 = (v5552 >> 0x2a)
  t118 = (v5561 >> 0x29)
  t119 = zext<?>(v5572)
  t120 = zext<?>(v5588)
  t121 = (v5535 & v5543)
  t122 = zext<?>(v5612)
  t123 = zext<?>(v5621)
  t124 = (v5622 << 0x2a)
  t125 = (v5630 | v5597)
  t126 = (v5644 - v5637)
  t127 = (v5654 * v5658)
  t128 = (v5666 | v5668)
  t129 = (v5688 + v5563)
  t130 = (v5698 - v5637)
  t131 = (v5724 | v5658)
  t132 = (v5726 | v5710)
  t133 = (v5742 | v5733)
  t134 = (v5749 * v5700)
  t135 = (v5700 - v5660)
  t136 = (v5760 * v5670)
  t137 = (v5768 + v5660)
  t138 = (v5656 - v5772)
  t139 = -(v5772)
  t140 = (v5772 + v5637)
  t141 = (v5824 + v5826)
  t142 = (v5816 - v5637)
  t143 = (v5838 - v5826)
  t144 = (v5504 + v5866)
  t145 = (v5868 + 0xa5d2a)
  t146 = (v5922 - v5915)
  t147 = (v5932 - v5915)
  t148 = (v5950 | v5664)
  t149 = (v5924 * v5952)
  t150 = (v5934 - v5961)
  t151 = (v5942 + v5961)
  t152 = (v5981 + v5973)
  t153 = (v5756 + v5637)
  t154 = (v6048 & v6058)
  t155 = (v6037 >> 0x27)
  t156 = zext<?>(v6092)
  t157 = zext<?>(v6108)
  t158 = zext<?>(v6132)
  t159 = (v6133 << 0x27)
  t160 = -(v6148)
  t161 = (v6150 + v6141)
  t162 = (v6218 * v6220)
  t163 = (v6191 + v6222)
  t164 = (v6234 - v6226)
  t165 = (v6236 + v6208)
  t166 = (v6244 * v5670)
  t167 = (v6210 - v6222)
  t168 = (v6256 - v6252)
  t169 = (v6252 + v6226)
  t170 = (v6291 + v6283)
  t171 = (v6293 + v6279)
  t172 = (v6322 - v6320)
  t173 = (v6324 * v5952)
  t174 = (v6320 + v6332)
  t175 = (v6338 - v6332)
  t176 = (v6385 - v6387)
  t177 = (v6387 + v3061)
  t178 = (v6407 + v6405)
  t179 = (v6409 + v6419)
  t180 = (v6442 * v6220)
  t181 = (v6448 * v6220)
  t182 = (v6454 + v6450)
  t183 = (v6450 - v6464)
  t184 = (v6476 + v6468)
  t185 = (v6478 * v5959)
  t186 = (v6468 - v6486)
  t187 = (v5866 + v6490)
  t188 = (v6490 - v6506)
  t189 = (v6510 + v6518)
  t190 = (v6534 + v6526)
  t191 = (v6548 + v6518)
  t192 = (v6444 + v2815)
  t193 = (v6568 + v6464)
  t194 = (v6576 + v6486)
  t195 = (v6584 + v6506)
  t196 = (v6624 + v6616)
  t197 = (v6626 + v5870)
  t198 = concat(0x0, (((~(v6692) & ~(v6696)) == 1) ? 0x1 : 0x0))
  t199 = (v6713 ^ v6679)
  t200 = (v6715 + v6724)
  t201 = (v6740 + v6732)
  t202 = (v6742 * v6698)
  t203 = (v6775 + v6756)
  t204 = (v6796 ^ v6679)
  t205 = (v6798 + v6724)
  t206 = (v6813 + v6805)
  t207 = (v6815 * v6698)
  t208 = (v6827 ^ v6679)
  t209 = concat(0x0, (((~(v6847) & ~(v6851)) == 1) ? 0x1 : 0x0))
  t210 = (v6866 ^ v6679)
  t211 = (v6868 - v6829)
  t212 = (v6883 + v6875)
  t213 = (v6885 * v6853)
  t214 = concat(0x0, (((~(v6908) & ~(v6912)) == 1) ? 0x1 : 0x0))
  t215 = (v6893 + v6829)
  t216 = (v6722 - v6938)
  t217 = (v7067 - v6677)
  t218 = (v7094 + v7086)
  t219 = (v7096 * v6925)
  t220 = (v7108 ^ v6679)
  t221 = (v7110 - v6938)
  t222 = (v7117 - v7104)
  t223 = (v7133 + v7125)
  t224 = (v6938 + v6677)
  t225 = (v7143 + v7104)
  t226 = (v7135 * v6698)
  t227 = (v7151 + v7159)
  t228 = (v7186 & v7182)
  t229 = (v7206 >> 0x1a)
  t230 = (v7219 & v7182)
  t231 = (v7188 * 0x120cd1d)
  t232 = (v7237 << 0x1a)
  t233 = (v7226 * 0xb8fe1d)
  t234 = (v7250 << 0x1a)
  t235 = (v7188 * 0xb8fe1d)
  t236 = (v7252 + v7259)
  t237 = (v7263 + v7239)
  t238 = (v7271 & v7281)
  t239 = (v7281 & v7273)
  t240 = (v7297 & v7273)
  t241 = (v7299 + v7299)
  t242 = (v7273 + v7314)
  t243 = (v7316 - v7306)
  t244 = zext<?>(v7334)
  t245 = zext<?>(v7339)
  t246 = zext<?>(v7344)
  t247 = (v7246 >> 0x1a)
  t248 = zext<?>(v7360)
  t249 = (v7233 >> 0x1a)
  t250 = (v7184 >> 0x34)
  t251 = zext<?>(v7383)
  t252 = zext<?>(v7388)
  t253 = zext<?>(v7397)
  t254 = (v7406 ^ v7408)
  t255 = (v7324 & v7417)
  t256 = (v7426 >> 0x26)
  t257 = concat(0x0, (((~(v7444) & ~(v7448)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v7460)
  t259 = (v7290 >> 0x25)
  t260 = zext<?>(v7478)
  t261 = zext<?>(v7486)
  t262 = zext<?>(v7494)
  t263 = zext<?>(v7502)
  t264 = zext<?>(v7520)
  t265 = (v7326 & v7417)
  t266 = zext<?>(v7544)
  t267 = zext<?>(v7553)
  t268 = (v7554 << 0x26)
  t269 = (v7562 | v7529)
  t270 = (v7587 + v7410)
  t271 = (v7597 - v7589)
  t272 = (v7607 + v7599)
  t273 = (v7617 ^ v7408)
  t274 = (v7619 - v7410)
  t275 = (v7609 * v7636)
  t276 = (v7628 - v7638)
  t277 = (v7650 + v7642)
  t278 = (v7638 + v7589)
  t279 = (v7668 + v7660)
  t280 = (v7652 * v6698)
  t281 = (v7670 + v7678)
  t282 = (v7692 ^ v7690)
  t283 = (v7694 * v7690)
  t284 = (v7705 >> 0x3c)
  t285 = (v7714 >> 0x20)
  t286 = (v7716 >> (zext<64>(extract<7:0>(v7707)) & 0x3f))
  t287 = (v7732 ^ v7730)
  t288 = (v7734 * v7730)
  t289 = (v7745 >> 0x3c)
  t290 = (v7754 >> 0x20)
  t291 = (v7756 >> (zext<64>(extract<7:0>(v7747)) & 0x3f))
  t292 = (v7723 ^ v7701)
  t293 = (v7770 * v7690)
  t294 = (v7763 ^ v7741)
  t295 = (v7781 * v7730)
  t296 = (v7794 ^ v7792)
  t297 = (v7796 * v7792)
  t298 = (v7807 >> 0x3c)
  t299 = (v7816 >> 0x20)
  t300 = (v7818 >> (zext<64>(extract<7:0>(v7809)) & 0x3f))
  t301 = (v7825 ^ v7803)
  t302 = (v7832 * v7792)
  t303 = (v7839 ^ v7777)
  t304 = (v7852 ^ v7850)
  t305 = (v7854 * v7850)
  t306 = (v7865 >> 0x3c)
  t307 = (v7874 >> 0x20)
  t308 = (v7876 >> (zext<64>(extract<7:0>(v7867)) & 0x3f))
  t309 = (v7890 ^ v7843)
  t310 = (v7883 ^ v7861)
  t311 = (v7899 * v7850)
  t312 = (v7906 ^ v7777)
  t313 = (v7917 ^ v7910)
  t314 = (v7788 ^ v7777)
  t315 = (v7944 + v7926)
  t316 = (v7919 | v7892)
  t317 = concat(0x0, ((v7966 == 1) ? 0x1 : 0x0))
  t318 = (v6985 ^ v7970)
  t319 = (v7972 * v7970)
  t320 = (v7983 >> 0x3c)
  t321 = (v7992 >> 0x20)
  t322 = (v7994 >> (zext<64>(extract<7:0>(v7985)) & 0x3f))
  t323 = (v8001 ^ v7979)
  t324 = (v8008 * v7970)
  t325 = (v8015 ^ v7777)
  t326 = concat(0x0, ((v8034 == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v8040)
  t328 = (v8065 ^ v8061)
  t329 = (v8067 * v8061)
  t330 = (v8078 >> 0x3c)
  t331 = (v8087 >> 0x20)
  t332 = (v8089 >> (zext<64>(extract<7:0>(v8080)) & 0x3f))
  t333 = (v8096 ^ v8074)
  t334 = (v8112 ^ v8110)
  t335 = (v8114 * v8110)
  t336 = (v8125 >> 0x3c)
  t337 = (v8134 >> 0x20)
  t338 = (v8136 >> (zext<64>(extract<7:0>(v8127)) & 0x3f))
  t339 = (v8103 * v8061)
  t340 = (v8143 ^ v8121)
  t341 = (v8154 * v8110)
  t342 = (v8161 ^ v8150)
  t343 = (v8174 ^ v8172)
  t344 = (v8176 * v8172)
  t345 = (v8187 >> 0x3c)
  t346 = (v8196 >> 0x20)
  t347 = (v8198 >> (zext<64>(extract<7:0>(v8189)) & 0x3f))
  t348 = (v8212 ^ v8165)
  t349 = (v8205 ^ v8183)
  t350 = (v8221 * v8172)
  t351 = (v8228 ^ v8150)
  t352 = (v8239 ^ v8232)
  t353 = (v7946 * v8048)
  t354 = zext<?>(v8252)
  t355 = zext<?>(v8257)
  t356 = (v8276 - v8248)
  t357 = (v8278 * v8258)
  t358 = (v8241 | v8214)
  t359 = concat(0x0, ((v8295 == 1) ? 0x1 : 0x0))
  t360 = (v8301 ^ v8299)
  t361 = (v8303 * v8299)
  t362 = (v8314 >> 0x3c)
  t363 = (v8323 >> 0x20)
  t364 = (v8325 >> (zext<64>(extract<7:0>(v8316)) & 0x3f))
  t365 = (v8332 ^ v8310)
  t366 = (v8352 * v8299)
  t367 = concat(0x0, ((((~(v6847) & ~(v6851)) == 1) ? 0x1 : 0x0) & ((v8295 == 1) ? 0x1 : 0x0)))
  t368 = (v8359 ^ v8150)
  t369 = concat(0x0, ((v8387 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v8394)
  t371 = zext<?>(v8397)
  t372 = (v8420 ^ v8418)
  t373 = (v8422 * v8418)
  t374 = (v8433 >> 0x3c)
  t375 = (v8442 >> 0x20)
  t376 = (v8444 >> (zext<64>(extract<7:0>(v8435)) & 0x3f))
  t377 = (v8451 ^ v8429)
  t378 = (v8458 * v8418)
  t379 = (v8465 ^ v8150)
  t380 = (v8286 + v8248)
  t381 = (v8469 - v8476)
  t382 = (v8492 + v8484)
  t383 = (v8494 * v8405)
  t384 = (v8502 + v8476)
  t385 = (v8518 ^ v8514)
  t386 = (v8520 * v8514)
  t387 = (v8531 >> 0x3c)
  t388 = (v8540 >> 0x20)
  t389 = (v8542 >> (zext<64>(extract<7:0>(v8533)) & 0x3f))
  t390 = (v8558 ^ v8556)
  t391 = (v8562 * v8556)
  t392 = (v8573 >> 0x3c)
  t393 = (v8582 >> 0x20)
  t394 = (v8584 >> (zext<64>(extract<7:0>(v8575)) & 0x3f))
  t395 = (v8549 ^ v8527)
  t396 = (v8598 * v8514)
  t397 = (v8591 ^ v8569)
  t398 = (v8609 * v8556)
  t399 = (v8616 ^ v8605)
  t400 = (v8627 ^ v8620)
  t401 = (v8638 ^ v8636)
  t402 = (v8640 * v8636)
  t403 = (v8651 >> 0x3c)
  t404 = (v8660 >> 0x20)
  t405 = (v8662 >> (zext<64>(extract<7:0>(v8653)) & 0x3f))
  t406 = (v8669 ^ v8647)
  t407 = (v8676 * v8636)
  t408 = (v8683 ^ v8605)
  t409 = (v8694 ^ v8687)
  t410 = zext<?>(v8703)
  t411 = concat(extract<63:8>(v8704), (extract<7:0>(v7626) & (((~(v6908) & ~(v6912)) == 1) ? 0x1 : 0x0)))
  t412 = (v8715 - v8506)
  t413 = zext<?>(v8726)
  t414 = (v8717 * v8727)
  t415 = (v8696 | v8629)
  t416 = concat(extract<63:8>(v8727), ((v8749 == 1) ? 0x1 : 0x0))
  t417 = (v8755 ^ v8753)
  t418 = (v8757 * v8753)
  t419 = (v8768 >> 0x3c)
  t420 = (v8777 >> 0x20)
  t421 = (v8779 >> (zext<64>(extract<7:0>(v8770)) & 0x3f))
  t422 = concat(extract<63:8>(v8727), (((v8749 == 1) ? 0x1 : 0x0) & (((~(v6908) & ~(v6912)) == 1) ? 0x1 : 0x0)))
  t423 = (v8786 ^ v8764)
  t424 = (v8800 * v8753)
  t425 = (v8807 ^ v8605)
  t426 = concat(0x0, ((v8833 == 1) ? 0x1 : 0x0))
  t427 = (v8841 ^ v8839)
  t428 = (v8843 * v8839)
  t429 = (v8854 >> 0x3c)
  t430 = (v8863 >> 0x20)
  t431 = (v8865 >> (zext<64>(extract<7:0>(v8856)) & 0x3f))
  t432 = zext<?>(v8880)
  t433 = zext<?>(v8883)
  t434 = (v8872 ^ v8850)
  t435 = (v8904 * v8839)
  t436 = (v8911 ^ v8605)
  t437 = (v8915 - v8506)
  t438 = (v8922 - v8740)
  t439 = (v8980 + v8930)
  t440 = (v8982 * v8891)
  t441 = zext<?>(v9215)
  t442 = concat(extract<63:8>(v9216), ((((~(v6692) & ~(v6696)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7626)))
  t443 = (v8740 + v9209)
  t444 = (v9225 + v8506)
  t445 = (v9235 - v9227)
  t446 = zext<?>(v9246)
  t447 = (v9237 * v9247)
  t448 = (v9333 - v8506)
  t449 = (v9340 - v8740)
  t450 = (v9348 - v9209)
  t451 = (v9356 - v9260)
  t452 = (v9372 + v9364)
  t453 = (v9227 + v6946)
  t454 = (v9382 + v9260)
  t455 = (v9423 & v8063)
  t456 = (v9425 + v9425)
  t457 = (v9440 + v8063)
  t458 = (v9442 - v9432)
  t459 = (v9444 & v9454)
  t460 = (v9463 >> 0x2a)
  t461 = (v9472 >> 0x29)
  t462 = zext<?>(v9483)
  t463 = zext<?>(v9499)
  t464 = (v9446 & v9454)
  t465 = zext<?>(v9523)
  t466 = zext<?>(v9532)
  t467 = (v9533 << 0x2a)
  t468 = (v9541 | v9508)
  t469 = (v9555 - v9548)
  t470 = (v9565 * v9569)
  t471 = (v9577 | v9579)
  t472 = (v9599 + v9474)
  t473 = (v9609 - v9548)
  t474 = (v9619 | v8727)
  t475 = (v9635 | v9569)
  t476 = (v9637 | v9621)
  t477 = (v9651 | v9575)
  t478 = (v9653 | v9644)
  t479 = (v9660 * v9611)
  t480 = (v9611 - v9571)
  t481 = (v9671 * v9581)
  t482 = (v9679 + v9571)
  t483 = zext<?>(v9693)
  t484 = concat(extract<63:8>(v9694), (extract<7:0>(v9691) ^ 0x32))
  t485 = concat(extract<63:8>(v9694), ((extract<7:0>(v9691) ^ 0x32) + 0x33))
  t486 = (v9567 - v9683)
  t487 = -(v9683)
  t488 = (v9683 + v9548)
  t489 = (v9720 * v9621)
  t490 = (v9736 + v9738)
  t491 = (v9728 - v9548)
  t492 = (v9750 - v9738)
  t493 = (v9758 * v9628)
  t494 = (v9766 + v9742)
  t495 = (v9415 + v9778)
  t496 = (v9780 + 0xa5d2a)
  t497 = (v9825 ^ v9691)
  t498 = (v9834 - v9827)
  t499 = (v9844 - v9827)
  t500 = (v9827 + v6677)
  t501 = (v9862 | v9575)
  t502 = (v9836 * v9864)
  t503 = (v9846 - v9873)
  t504 = (v9854 + v9873)
  t505 = (v9893 + v9885)
  t506 = (v9877 * v9628)
  t507 = (v9895 + v9903)
  t508 = (v9667 + v9548)
  t509 = (v9960 & v9970)
  t510 = (v9949 >> 0x27)
  t511 = zext<?>(v10004)
  t512 = zext<?>(v10020)
  t513 = zext<?>(v10044)
  t514 = (v10045 << 0x27)
  t515 = -(v10060)
  t516 = (v10062 + v10053)
  t517 = (v10070 * v9628)
  t518 = (v10078 + v10060)
  t519 = (v10101 ^ v9691)
  t520 = (v10110 - v10103)
  t521 = (v10112 + v10120)
  t522 = (v10130 * v10132)
  t523 = (v10103 + v10134)
  t524 = (v10146 - v10138)
  t525 = (v10148 + v10120)
  t526 = (v10156 * v9581)
  t527 = (v10122 - v10134)
  t528 = (v9621 | v9628)
  t529 = (v10168 - v10164)
  t530 = (v10183 * v10176)
  t531 = (v10164 + v10138)
  t532 = (v10203 + v10195)
  t533 = (v10205 + v10191)
  t534 = (v10234 - v10232)
  t535 = (v10236 * v9864)
  t536 = (v10232 + v10244)
  t537 = (v10250 - v10244)
  t538 = (v10266 * v9628)
  t539 = (v10274 + v10258)
  t540 = (v10297 - v10299)
  t541 = (v10299 + v6946)
  t542 = (v10319 + v10317)
  t543 = (v10301 * v10329)
  t544 = (v10321 + v10331)
  t545 = (v10354 * v10132)
  t546 = (v10360 * v10132)
  t547 = (v10366 + v10362)
  t548 = (v10368 * v8258)
  t549 = (v10362 - v10376)
  t550 = (v10388 + v10380)
  t551 = (v10390 * v9871)
  t552 = (v10380 - v10398)
  t553 = (v9778 + v10402)
  t554 = (v10410 * v10329)
  t555 = (v10402 - v10418)
  t556 = (v10422 + v10430)
  t557 = (v10432 * v8884)
  t558 = (v10422 - v10434)
  t559 = (v10446 + v10438)
  t560 = (v10448 * v9247)
  t561 = (v10438 - v10456)
  t562 = (v10460 + v10430)
  t563 = (v10356 + v6700)
  t564 = (v10480 + v10376)
  t565 = (v10488 + v10398)
  t566 = (v10496 + v10418)
  t567 = (v10504 + v10434)
  t568 = (v10512 + v10456)
  t569 = (v10536 + v10528)
  t570 = (v10538 + v9782)
  t571 = (v10720 * v10718)
  t572 = (v10726 >> 0x20)
  t573 = (v10735 >> 0x3c)
  t574 = (v10728 >> (zext<64>(extract<7:0>(v10737)) & 0x3f))
  t575 = (v10744 ^ v10722)
  t576 = (v10753 * v10718)
  t577 = (v10760 ^ v10714)
  t578 = (v10716 << 0x30)
  t579 = (v10771 | v10610)
  t580 = (v10785 * v10764)
  t581 = -(v10787)
  t582 = (v10803 * v10764)
  t583 = (v10809 ^ v10714)
  t584 = (v10811 ^ v10805)
  t585 = (v10825 * v10764)
  t586 = (v10831 - v10827)
  t587 = extract<63:56>(v2048)
  t588 = extract<55:48>(v2048)
  t589 = extract<47:40>(v2048)
  t590 = extract<39:32>(v2048)
  t591 = extract<31:24>(v2048)
  t592 = extract<23:16>(v2048)
  t593 = extract<15:8>(v2048)
  t594 = extract<63:56>(v2050)
  t595 = extract<55:48>(v2050)
  t596 = extract<47:40>(v2050)
  t597 = extract<39:32>(v2050)
  t598 = extract<31:24>(v2050)
  t599 = extract<23:16>(v2050)
  t600 = extract<15:8>(v2050)
  t601 = extract<63:56>(v2054)
  t602 = extract<55:48>(v2054)
  t603 = extract<47:40>(v2054)
  t604 = extract<39:32>(v2054)
  t605 = extract<31:24>(v2054)
  t606 = extract<23:16>(v2054)
  t607 = extract<15:8>(v2054)
  t608 = extract<63:56>(v2058)
  t609 = extract<55:48>(v2058)
  t610 = extract<47:40>(v2058)
  t611 = extract<39:32>(v2058)
  t612 = extract<31:24>(v2058)
  t613 = extract<23:16>(v2058)
  t614 = extract<15:8>(v2058)
  t615 = extract<63:56>(v2056)
  t616 = extract<55:48>(v2056)
  t617 = extract<47:40>(v2056)
  t618 = extract<39:32>(v2056)
  t619 = extract<31:24>(v2056)
  t620 = extract<23:16>(v2056)
  t621 = extract<15:8>(v2056)
  t622 = extract<63:56>(v2051)
  t623 = extract<55:48>(v2051)
  t624 = extract<47:40>(v2051)
  t625 = extract<39:32>(v2051)
  t626 = extract<31:24>(v2051)
  t627 = extract<23:16>(v2051)
  t628 = extract<15:8>(v2051)
  t629 = extract<63:56>(v2053)
  t630 = extract<55:48>(v2053)
  t631 = extract<47:40>(v2053)
  t632 = extract<39:32>(v2053)
  t633 = extract<31:24>(v2053)
  t634 = extract<23:16>(v2053)
  t635 = extract<15:8>(v2053)
  t636 = extract<63:56>(v2055)
  t637 = extract<55:48>(v2055)
  t638 = extract<47:40>(v2055)
  t639 = extract<39:32>(v2055)
  t640 = extract<31:24>(v2055)
  t641 = extract<23:16>(v2055)
  t642 = extract<15:8>(v2055)
  t643 = extract<63:56>(v2057)
  t644 = extract<55:48>(v2057)
  t645 = extract<47:40>(v2057)
  t646 = extract<39:32>(v2057)
  t647 = extract<31:24>(v2057)
  t648 = extract<23:16>(v2057)
  t649 = extract<15:8>(v2057)
  t650 = extract<63:56>(v2403)
  t651 = extract<55:48>(v2403)
  t652 = extract<47:40>(v2403)
  t653 = extract<39:32>(v2403)
  t654 = extract<31:24>(v2403)
  t655 = extract<23:16>(v2403)
  t656 = extract<15:8>(v2403)
  t657 = extract<63:56>(v2059)
  t658 = extract<55:48>(v2059)
  t659 = extract<47:40>(v2059)
  t660 = extract<39:32>(v2059)
  t661 = extract<31:24>(v2059)
  t662 = extract<23:16>(v2059)
  t663 = extract<15:8>(v2059)
  t664 = extract<63:56>(v2049)
  t665 = extract<55:48>(v2049)
  t666 = extract<47:40>(v2049)
  t667 = extract<39:32>(v2049)
  t668 = extract<31:24>(v2049)
  t669 = extract<23:16>(v2049)
  t670 = extract<15:8>(v2049)
  t671 = extract<63:56>(v2892)
  t672 = extract<55:48>(v2892)
  t673 = extract<47:40>(v2892)
  t674 = extract<39:32>(v2892)
  t675 = extract<31:24>(v2892)
  t676 = extract<23:16>(v2892)
  t677 = extract<15:8>(v2892)
  t678 = extract<63:56>(v3074)
  t679 = extract<55:48>(v3074)
  t680 = extract<47:40>(v3074)
  t681 = extract<39:32>(v3074)
  t682 = extract<31:24>(v3074)
  t683 = extract<23:16>(v3074)
  t684 = extract<15:8>(v3074)
  t685 = extract<63:56>(v3102)
  t686 = extract<55:48>(v3102)
  t687 = extract<47:40>(v3102)
  t688 = extract<39:32>(v3102)
  t689 = extract<31:24>(v3102)
  t690 = extract<23:16>(v3102)
  t691 = extract<15:8>(v3102)
  t692 = extract<63:56>(v3115)
  t693 = extract<55:48>(v3115)
  t694 = extract<47:40>(v3115)
  t695 = extract<39:32>(v3115)
  t696 = extract<31:24>(v3115)
  t697 = extract<23:16>(v3115)
  t698 = extract<15:8>(v3115)
  t699 = extract<63:56>(v3130)
  t700 = extract<55:48>(v3130)
  t701 = extract<47:40>(v3130)
  t702 = extract<39:32>(v3130)
  t703 = extract<31:24>(v3130)
  t704 = extract<23:16>(v3130)
  t705 = extract<15:8>(v3130)
  t706 = extract<63:56>(v3143)
  t707 = extract<55:48>(v3143)
  t708 = extract<47:40>(v3143)
  t709 = extract<39:32>(v3143)
  t710 = extract<31:24>(v3143)
  t711 = extract<23:16>(v3143)
  t712 = extract<15:8>(v3143)
  t713 = extract<63:56>(v4026)
  t714 = extract<55:48>(v4026)
  t715 = extract<47:40>(v4026)
  t716 = extract<39:32>(v4026)
  t717 = extract<31:24>(v4026)
  t718 = extract<23:16>(v4026)
  t719 = extract<15:8>(v4026)
  t720 = (v4119 - v4126)
  t721 = (extract<31:0>(v4138) & extract<31:0>(v4068))
  t722 = extract<63:56>(v4141)
  t723 = extract<55:48>(v4141)
  t724 = extract<47:40>(v4141)
  t725 = extract<39:32>(v4141)
  t726 = extract<31:24>(v4140)
  t727 = extract<23:16>(v4140)
  t728 = extract<15:8>(v4140)
  t729 = (v4470 - v4477)
  t730 = (0x1 & ((v4393 == 1) ? 0x1 : 0x0))
  t731 = zext<?>(v4491)
  t732 = (extract<31:0>(v4489) & v4492)
  t733 = extract<63:56>(v4496)
  t734 = extract<55:48>(v4496)
  t735 = extract<47:40>(v4496)
  t736 = extract<39:32>(v4496)
  t737 = extract<31:24>(v4495)
  t738 = extract<23:16>(v4495)
  t739 = extract<15:8>(v4495)
  t740 = (extract<31:0>(v5565) & 0xf5857)
  t741 = (v5545 - v5529)
  t742 = (extract<31:0>(v5554) + zext<?>(v5582))
  t743 = (v5545 - v5597)
  t744 = (v5588 - (v5572 + zext<?>(v5606)))
  t745 = (v5612 + 0x27ac2b)
  t746 = extract<63:56>(v5670)
  t747 = extract<55:48>(v5670)
  t748 = extract<47:40>(v5670)
  t749 = extract<39:32>(v5670)
  t750 = extract<31:24>(v5670)
  t751 = extract<23:16>(v5670)
  t752 = extract<15:8>(v5670)
  t753 = extract<63:56>(v5870)
  t754 = extract<55:48>(v5870)
  t755 = extract<47:40>(v5870)
  t756 = extract<39:32>(v5870)
  t757 = extract<31:24>(v5870)
  t758 = extract<23:16>(v5870)
  t759 = extract<15:8>(v5870)
  t760 = extract<63:56>(v5858)
  t761 = extract<55:48>(v5858)
  t762 = extract<47:40>(v5858)
  t763 = extract<39:32>(v5858)
  t764 = extract<31:24>(v5858)
  t765 = extract<23:16>(v5858)
  t766 = extract<15:8>(v5858)
  t767 = extract<63:56>(v5995)
  t768 = extract<55:48>(v5995)
  t769 = extract<47:40>(v5995)
  t770 = extract<39:32>(v5995)
  t771 = extract<31:24>(v5995)
  t772 = extract<23:16>(v5995)
  t773 = extract<15:8>(v5995)
  t774 = extract<63:56>(v6014)
  t775 = extract<55:48>(v6014)
  t776 = extract<47:40>(v6014)
  t777 = extract<39:32>(v6014)
  t778 = extract<31:24>(v6014)
  t779 = extract<23:16>(v6014)
  t780 = extract<15:8>(v6014)
  t781 = extract<31:0>(v6076)
  t782 = (extract<31:0>(v6076) + zext<?>(v6102))
  t783 = (v6108 - (v6092 + zext<?>(v6126)))
  t784 = extract<63:56>(v6170)
  t785 = extract<55:48>(v6170)
  t786 = extract<47:40>(v6170)
  t787 = extract<39:32>(v6170)
  t788 = extract<31:24>(v6170)
  t789 = extract<23:16>(v6170)
  t790 = extract<15:8>(v6170)
  t791 = extract<63:56>(v6301)
  t792 = extract<55:48>(v6301)
  t793 = extract<47:40>(v6301)
  t794 = extract<39:32>(v6301)
  t795 = extract<31:24>(v6301)
  t796 = extract<23:16>(v6301)
  t797 = extract<15:8>(v6301)
  t798 = extract<63:56>(v6366)
  t799 = extract<55:48>(v6366)
  t800 = extract<47:40>(v6366)
  t801 = extract<39:32>(v6366)
  t802 = extract<31:24>(v6366)
  t803 = extract<23:16>(v6366)
  t804 = extract<15:8>(v6366)
  t805 = extract<63:56>(v6423)
  t806 = extract<55:48>(v6423)
  t807 = extract<47:40>(v6423)
  t808 = extract<39:32>(v6423)
  t809 = extract<31:24>(v6423)
  t810 = extract<23:16>(v6423)
  t811 = extract<15:8>(v6423)
  t812 = extract<63:56>(v6650)
  t813 = extract<55:48>(v6650)
  t814 = extract<47:40>(v6650)
  t815 = extract<39:32>(v6650)
  t816 = extract<31:24>(v6650)
  t817 = extract<23:16>(v6650)
  t818 = extract<15:8>(v6650)
  t819 = (v6679 - v6681)
  t820 = extract<63:56>(v6777)
  t821 = extract<55:48>(v6777)
  t822 = extract<47:40>(v6777)
  t823 = extract<39:32>(v6777)
  t824 = extract<31:24>(v6777)
  t825 = extract<23:16>(v6777)
  t826 = extract<15:8>(v6777)
  t827 = (v6679 - v6836)
  t828 = (v6679 - v6897)
  t829 = extract<63:56>(v6679)
  t830 = extract<55:48>(v6679)
  t831 = extract<47:40>(v6679)
  t832 = extract<39:32>(v6679)
  t833 = extract<31:24>(v6679)
  t834 = extract<23:16>(v6679)
  t835 = extract<15:8>(v6679)
  t836 = extract<63:56>(v6946)
  t837 = extract<55:48>(v6946)
  t838 = extract<47:40>(v6946)
  t839 = extract<39:32>(v6946)
  t840 = extract<31:24>(v6946)
  t841 = extract<23:16>(v6946)
  t842 = extract<15:8>(v6946)
  t843 = extract<63:56>(v6959)
  t844 = extract<55:48>(v6959)
  t845 = extract<47:40>(v6959)
  t846 = extract<39:32>(v6959)
  t847 = extract<31:24>(v6959)
  t848 = extract<23:16>(v6959)
  t849 = extract<15:8>(v6959)
  t850 = extract<63:56>(v6987)
  t851 = extract<55:48>(v6987)
  t852 = extract<47:40>(v6987)
  t853 = extract<39:32>(v6987)
  t854 = extract<31:24>(v6987)
  t855 = extract<23:16>(v6987)
  t856 = extract<15:8>(v6987)
  t857 = extract<63:56>(v7000)
  t858 = extract<55:48>(v7000)
  t859 = extract<47:40>(v7000)
  t860 = extract<39:32>(v7000)
  t861 = extract<31:24>(v7000)
  t862 = extract<23:16>(v7000)
  t863 = extract<15:8>(v7000)
  t864 = extract<63:56>(v7015)
  t865 = extract<55:48>(v7015)
  t866 = extract<47:40>(v7015)
  t867 = extract<39:32>(v7015)
  t868 = extract<31:24>(v7015)
  t869 = extract<23:16>(v7015)
  t870 = extract<15:8>(v7015)
  t871 = extract<63:56>(v7028)
  t872 = extract<55:48>(v7028)
  t873 = extract<47:40>(v7028)
  t874 = extract<39:32>(v7028)
  t875 = extract<31:24>(v7028)
  t876 = extract<23:16>(v7028)
  t877 = extract<15:8>(v7028)
  t878 = extract<63:56>(v7013)
  t879 = extract<55:48>(v7013)
  t880 = extract<47:40>(v7013)
  t881 = extract<39:32>(v7013)
  t882 = extract<31:24>(v7013)
  t883 = extract<23:16>(v7013)
  t884 = extract<15:8>(v7013)
  t885 = (extract<31:0>(v7188) * 0x29c)
  t886 = (extract<31:0>(v7226) * 0x120cd1d)
  t887 = (v7339 + v7334)
  t888 = (extract<31:0>(v7353) + v7344)
  t889 = (extract<31:0>(v7376) * 0xb8fe1d)
  t890 = (v7383 + extract<31:0>(v7369))
  t891 = (v7388 + v7360)
  t892 = (v7259 - v7283)
  t893 = (v7290 - v7283)
  t894 = ((extract<31:0>(v7450) + v7397) + zext<?>(v7454))
  t895 = (v7460 << 0xf)
  t896 = (extract<31:0>(v7469) | v7478)
  t897 = (v7460 << 0xe)
  t898 = (v7486 & 0x24a164f)
  t899 = (v7419 - v7510)
  t900 = ((extract<31:0>(v7428) + v7494) + zext<?>(v7514))
  t901 = (v7419 - v7529)
  t902 = (v7520 - (v7502 + zext<?>(v7538)))
  t903 = (v7544 + 0x1250b27)
  t904 = extract<63:56>(v7569)
  t905 = extract<55:48>(v7569)
  t906 = extract<47:40>(v7569)
  t907 = extract<39:32>(v7569)
  t908 = extract<31:24>(v7569)
  t909 = extract<23:16>(v7569)
  t910 = extract<15:8>(v7569)
  t911 = extract<63:56>(v7926)
  t912 = extract<55:48>(v7926)
  t913 = extract<47:40>(v7926)
  t914 = extract<39:32>(v7926)
  t915 = extract<31:24>(v7926)
  t916 = extract<23:16>(v7926)
  t917 = extract<15:8>(v7926)
  t918 = (v8019 - v8026)
  t919 = (extract<31:0>(v8038) & extract<31:0>(v7968))
  t920 = extract<63:56>(v8041)
  t921 = extract<55:48>(v8041)
  t922 = extract<47:40>(v8041)
  t923 = extract<39:32>(v8041)
  t924 = extract<31:24>(v8040)
  t925 = extract<23:16>(v8040)
  t926 = extract<15:8>(v8040)
  t927 = extract<31:0>(v7626)
  t928 = (v8252 & extract<31:0>(v8255))
  t929 = extract<63:56>(v8258)
  t930 = extract<55:48>(v8258)
  t931 = extract<47:40>(v8258)
  t932 = extract<39:32>(v8258)
  t933 = extract<31:24>(v8257)
  t934 = extract<23:16>(v8257)
  t935 = extract<15:8>(v8257)
  t936 = extract<63:56>(v7682)
  t937 = extract<55:48>(v7682)
  t938 = extract<47:40>(v7682)
  t939 = extract<39:32>(v7682)
  t940 = extract<31:24>(v7682)
  t941 = extract<23:16>(v7682)
  t942 = extract<15:8>(v7682)
  t943 = (v8372 - v8379)
  t944 = ((((~(v6847) & ~(v6851)) == 1) ? 0x1 : 0x0) & ((v8295 == 1) ? 0x1 : 0x0))
  t945 = zext<?>(v8393)
  t946 = (extract<31:0>(v8391) & v8394)
  t947 = extract<63:56>(v8398)
  t948 = extract<55:48>(v8398)
  t949 = extract<47:40>(v8398)
  t950 = extract<39:32>(v8398)
  t951 = extract<31:24>(v8397)
  t952 = extract<23:16>(v8397)
  t953 = extract<15:8>(v8397)
  t954 = (extract<7:0>(v7626) & (((~(v6908) & ~(v6912)) == 1) ? 0x1 : 0x0))
  t955 = zext<?>(v8725)
  t956 = extract<63:56>(v8727)
  t957 = extract<55:48>(v8727)
  t958 = extract<47:40>(v8727)
  t959 = extract<39:32>(v8727)
  t960 = extract<31:24>(v8726)
  t961 = extract<23:16>(v8726)
  t962 = extract<15:8>(v8726)
  t963 = (v8811 - v8818)
  t964 = (((v8749 == 1) ? 0x1 : 0x0) & (((~(v6908) & ~(v6912)) == 1) ? 0x1 : 0x0))
  t965 = zext<?>(v8879)
  t966 = (extract<31:0>(v8837) & v8880)
  t967 = extract<63:56>(v8884)
  t968 = extract<55:48>(v8884)
  t969 = extract<47:40>(v8884)
  t970 = extract<39:32>(v8884)
  t971 = extract<31:24>(v8883)
  t972 = extract<23:16>(v8883)
  t973 = extract<15:8>(v8883)
  t974 = extract<31:0>(v9213)
  t975 = ((((~(v6692) & ~(v6696)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7626))
  t976 = zext<?>(v9245)
  t977 = extract<63:56>(v9247)
  t978 = extract<55:48>(v9247)
  t979 = extract<47:40>(v9247)
  t980 = extract<39:32>(v9247)
  t981 = extract<31:24>(v9246)
  t982 = extract<23:16>(v9246)
  t983 = extract<15:8>(v9246)
  t984 = (extract<31:0>(v9476) & 0xf5857)
  t985 = (v9456 - v9440)
  t986 = (extract<31:0>(v9465) + zext<?>(v9493))
  t987 = (v9456 - v9508)
  t988 = (v9499 - (v9483 + zext<?>(v9517)))
  t989 = (v9523 + 0x27ac2b)
  t990 = extract<63:56>(v9581)
  t991 = extract<55:48>(v9581)
  t992 = extract<47:40>(v9581)
  t993 = extract<39:32>(v9581)
  t994 = extract<31:24>(v9581)
  t995 = extract<23:16>(v9581)
  t996 = extract<15:8>(v9581)
  t997 = extract<31:0>(v9691)
  t998 = extract<63:56>(v9782)
  t999 = extract<55:48>(v9782)
  t1000 = extract<47:40>(v9782)
  t1001 = extract<39:32>(v9782)
  t1002 = extract<31:24>(v9782)
  t1003 = extract<23:16>(v9782)
  t1004 = extract<15:8>(v9782)
  t1005 = extract<63:56>(v9770)
  t1006 = extract<55:48>(v9770)
  t1007 = extract<47:40>(v9770)
  t1008 = extract<39:32>(v9770)
  t1009 = extract<31:24>(v9770)
  t1010 = extract<23:16>(v9770)
  t1011 = extract<15:8>(v9770)
  t1012 = extract<63:56>(v9907)
  t1013 = extract<55:48>(v9907)
  t1014 = extract<47:40>(v9907)
  t1015 = extract<39:32>(v9907)
  t1016 = extract<31:24>(v9907)
  t1017 = extract<23:16>(v9907)
  t1018 = extract<15:8>(v9907)
  t1019 = extract<63:56>(v9926)
  t1020 = extract<55:48>(v9926)
  t1021 = extract<47:40>(v9926)
  t1022 = extract<39:32>(v9926)
  t1023 = extract<31:24>(v9926)
  t1024 = extract<23:16>(v9926)
  t1025 = extract<15:8>(v9926)
  t1026 = extract<31:0>(v9988)
  t1027 = (extract<31:0>(v9988) + zext<?>(v10014))
  t1028 = (v10020 - (v10004 + zext<?>(v10038)))
  t1029 = extract<63:56>(v10082)
  t1030 = extract<55:48>(v10082)
  t1031 = extract<47:40>(v10082)
  t1032 = extract<39:32>(v10082)
  t1033 = extract<31:24>(v10082)
  t1034 = extract<23:16>(v10082)
  t1035 = extract<15:8>(v10082)
  t1036 = extract<63:56>(v10213)
  t1037 = extract<55:48>(v10213)
  t1038 = extract<47:40>(v10213)
  t1039 = extract<39:32>(v10213)
  t1040 = extract<31:24>(v10213)
  t1041 = extract<23:16>(v10213)
  t1042 = extract<15:8>(v10213)
  t1043 = extract<63:56>(v10278)
  t1044 = extract<55:48>(v10278)
  t1045 = extract<47:40>(v10278)
  t1046 = extract<39:32>(v10278)
  t1047 = extract<31:24>(v10278)
  t1048 = extract<23:16>(v10278)
  t1049 = extract<15:8>(v10278)
  t1050 = extract<63:56>(v10335)
  t1051 = extract<55:48>(v10335)
  t1052 = extract<47:40>(v10335)
  t1053 = extract<39:32>(v10335)
  t1054 = extract<31:24>(v10335)
  t1055 = extract<23:16>(v10335)
  t1056 = extract<15:8>(v10335)
  t1057 = extract<63:56>(v10592)
  t1058 = extract<55:48>(v10592)
  t1059 = extract<47:40>(v10592)
  t1060 = extract<39:32>(v10592)
  t1061 = extract<31:24>(v10592)
  t1062 = extract<23:16>(v10592)
  t1063 = extract<15:8>(v10592)
  t1064 = extract<63:56>(v10600)
  t1065 = extract<55:48>(v10600)
  t1066 = extract<47:40>(v10600)
  t1067 = extract<39:32>(v10600)
  t1068 = extract<31:24>(v10600)
  t1069 = extract<23:16>(v10600)
  t1070 = extract<15:8>(v10600)
  t1071 = extract<63:56>(v10632)
  t1072 = extract<55:48>(v10632)
  t1073 = extract<47:40>(v10632)
  t1074 = extract<39:32>(v10632)
  t1075 = extract<31:24>(v10632)
  t1076 = extract<23:16>(v10632)
  t1077 = extract<15:8>(v10632)
  t1078 = extract<63:56>(v10630)
  t1079 = extract<55:48>(v10630)
  t1080 = extract<47:40>(v10630)
  t1081 = extract<39:32>(v10630)
  t1082 = extract<31:24>(v10630)
  t1083 = extract<23:16>(v10630)
  t1084 = extract<15:8>(v10630)
  t1085 = extract<7:0>(v10778)
  t1086 = (0x2 * extract<7:0>(v10778))
  t1087 = (0x3 * extract<7:0>(v10778))
  t1088 = (0x4 * extract<7:0>(v10778))
  t1089 = (0x5 * extract<7:0>(v10778))
  t1090 = (0x6 * extract<7:0>(v10778))
  t1091 = (0x7 * extract<7:0>(v10778))
  t1092 = (0x8 * extract<7:0>(v10778))
  t1093 = (0x9 * extract<7:0>(v10778))
  t1094 = (0xa * extract<7:0>(v10778))
  t1095 = (0xb * extract<7:0>(v10778))
  t1096 = (0xc * extract<7:0>(v10778))
  t1097 = (0xd * extract<7:0>(v10778))
  t1098 = (0xe * extract<7:0>(v10778))
  t1099 = (0xf * extract<7:0>(v10778))
  t1100 = (0x10 * extract<7:0>(v10778))
  t1101 = (0x11 * extract<7:0>(v10778))
  t1102 = (0x12 * extract<7:0>(v10778))
  t1103 = (0x13 * extract<7:0>(v10778))
  t1104 = (0x14 * extract<7:0>(v10778))
  t1105 = (0x15 * extract<7:0>(v10778))
  t1106 = (0x16 * extract<7:0>(v10778))
  t1107 = (0x17 * extract<7:0>(v10778))
  t1108 = (0x18 * extract<7:0>(v10778))
  t1109 = (0x19 * extract<7:0>(v10778))
  t1110 = (0x1a * extract<7:0>(v10778))
  t1111 = (0x1b * extract<7:0>(v10778))
  t1112 = (0x1c * extract<7:0>(v10778))
  t1113 = (0x1d * extract<7:0>(v10778))
  t1114 = (0x1e * extract<7:0>(v10778))
  t1115 = (0x1f * extract<7:0>(v10778))
  t1116 = (0x20 * extract<7:0>(v10778))
  t1117 = (0x21 * extract<7:0>(v10778))
  t1118 = (0x22 * extract<7:0>(v10778))
  t1119 = (0x23 * extract<7:0>(v10778))
  t1120 = (0x24 * extract<7:0>(v10778))
  t1121 = (0x25 * extract<7:0>(v10778))
  t1122 = (0x26 * extract<7:0>(v10778))
  t1123 = (0x27 * extract<7:0>(v10778))
  t1124 = (0x28 * extract<7:0>(v10778))
  t1125 = (0x29 * extract<7:0>(v10778))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14203e754: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400e47f5: mov rbp, rsp
    rbp = v2770;

    // 0x1400e47ff: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1400e4807: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1400e4823: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1400e486b: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1400e4870: add rdi, rdx
    rdi = t1;

    // 0x1400e48dd: imul r15, r10
    r15 = v3000;

    // 0x1400e48fe: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1400e4906: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1400e4918: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1400e491d: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1400e4929: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1400e4938: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1400e4940: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400e494f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1400e498b: imul rcx, rbx
    rcx = v3211;

    // 0x1400e49bd: add r15, rdx
    r15 = v3266;

    // 0x1400e49c5: mov r8, rdi
    r8 = v3128;

    // 0x1400e49c8: mov r10, rdi
    r10 = v3128;

    // 0x1400e49d5: mov r12, rdi
    r12 = v3128;

    // 0x1400e49ea: mov rcx, rsi
    rcx = v3348;

    // 0x1400e49f8: mov rax, rdx
    rax = v3361;

    // 0x1400e4a06: add rax, rbx
    rax = v3374;

    // 0x1400e4a09: mov r14, rax
    r14 = v3378;

    // 0x1400e4a0c: add rax, rcx
    rax = v3354;

    // 0x1400e4a2c: add rcx, rcx
    rcx = v3414;

    // 0x1400e4a39: add rax, rdi
    rax = v3429;

    // 0x1400e4a3c: mov rdi, rax
    rdi = v3431;

    // 0x1400e4a3f: sub rax, rcx
    rax = v3431;

    // 0x1400e4a77: mov r8, qword ptr [rbp - 0x30]
    r8 = v2794;

    // 0x1400e4a8b: mov r12, r9
    r12 = v3405;

    // 0x1400e4ae4: mov rax, qword ptr [rbp - 0x70]
    rax = v2815;

    // 0x1400e4aeb: mov rcx, r12
    rcx = v3669;

    // 0x1400e4b0b: mov r12, r8
    r12 = v3516;

    // 0x1400e4b11: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2968;

    // 0x1400e4b15: imul rsi, rbx
    rsi = v3709;

    // 0x1400e4b3d: add rax, rdx
    rax = v3770;

    // 0x1400e4b4a: mov rsi, r11
    rsi = v3100;

    // 0x1400e4b4d: xor rsi, rdx
    rsi = t2;

    // 0x1400e4b50: imul rsi, rdx
    rsi = t3;

    // 0x1400e4b54: mov rcx, rsi
    rcx = v3801;

    // 0x1400e4b57: shr rcx, 0x3c
    rcx = t4;

    // 0x1400e4b5b: mov r14, rsi
    r14 = v3801;

    // 0x1400e4b5e: shr r14, 0x20
    r14 = t5;

    // 0x1400e4b62: shr r14, cl
    r14 = t6;

    // 0x1400e4b6f: mov r9, r11
    r9 = v3100;

    // 0x1400e4b72: xor r9, rdi
    r9 = t7;

    // 0x1400e4b75: imul r9, rdi
    r9 = t8;

    // 0x1400e4b79: mov rcx, r9
    rcx = v3841;

    // 0x1400e4b7c: shr rcx, 0x3c
    rcx = t9;

    // 0x1400e4b80: mov r10, r9
    r10 = v3841;

    // 0x1400e4b83: shr r10, 0x20
    r10 = t10;

    // 0x1400e4b87: shr r10, cl
    r10 = t11;

    // 0x1400e4b8a: xor r14, rsi
    r14 = t12;

    // 0x1400e4b8d: imul r14, rdx
    r14 = t13;

    // 0x1400e4b91: xor r10, r9
    r10 = t14;

    // 0x1400e4b94: imul r10, rdi
    r10 = t15;

    // 0x1400e4ba2: mov rdi, r11
    rdi = v3100;

    // 0x1400e4ba5: xor rdi, rsi
    rdi = t16;

    // 0x1400e4ba8: imul rdi, rsi
    rdi = t17;

    // 0x1400e4bac: mov rcx, rdi
    rcx = v3903;

    // 0x1400e4baf: shr rcx, 0x3c
    rcx = t18;

    // 0x1400e4bb3: mov rdx, rdi
    rdx = v3903;

    // 0x1400e4bb6: shr rdx, 0x20
    rdx = t19;

    // 0x1400e4bba: shr rdx, cl
    rdx = t20;

    // 0x1400e4bbd: xor rdx, rdi
    rdx = t21;

    // 0x1400e4bc0: imul rdx, rsi
    rdx = t22;

    // 0x1400e4bc4: xor rdx, r14
    rdx = t23;

    // 0x1400e4bd1: mov rdi, r11
    rdi = v3100;

    // 0x1400e4bd4: xor rdi, rsi
    rdi = t24;

    // 0x1400e4bd7: imul rdi, rsi
    rdi = t25;

    // 0x1400e4bdb: mov rcx, rdi
    rcx = v3961;

    // 0x1400e4bde: shr rcx, 0x3c
    rcx = t26;

    // 0x1400e4be2: mov r9, rdi
    r9 = v3961;

    // 0x1400e4be5: shr r9, 0x20
    r9 = t27;

    // 0x1400e4be9: shr r9, cl
    r9 = t28;

    // 0x1400e4bf6: xor rcx, rdx
    rcx = t29;

    // 0x1400e4bf9: xor r9, rdi
    r9 = t30;

    // 0x1400e4bfc: imul r9, rsi
    r9 = t31;

    // 0x1400e4c00: xor r9, r14
    r9 = t32;

    // 0x1400e4c0d: xor rdi, r9
    rdi = t33;

    // 0x1400e4c10: xor r10, r14
    r10 = t34;

    // 0x1400e4c24: add rdx, r10
    rdx = t35;

    // 0x1400e4c29: or rdi, rcx
    rdi = t36;

    // 0x1400e4c2c: sete sil
    rsi = t37;

    // 0x1400e4c3a: xor r11, rdi
    r11 = t38;

    // 0x1400e4c3d: imul r11, rdi
    r11 = t39;

    // 0x1400e4c41: mov rcx, r11
    rcx = v4079;

    // 0x1400e4c44: shr rcx, 0x3c
    rcx = t40;

    // 0x1400e4c48: mov r9, r11
    r9 = v4079;

    // 0x1400e4c4b: shr r9, 0x20
    r9 = t41;

    // 0x1400e4c4f: shr r9, cl
    r9 = t42;

    // 0x1400e4c52: xor r9, r11
    r9 = t43;

    // 0x1400e4c55: imul r9, rdi
    r9 = t44;

    // 0x1400e4c59: xor r9, r14
    r9 = t45;

    // 0x1400e4c6e: sete cl
    rcx = t46;

    // 0x1400e4c71: and ecx, esi
    rcx = t47;

    // 0x1400e4c73: mov r11, rcx
    r11 = v4141;

    // 0x1400e4c84: mov r13, qword ptr [rbp - 0x78]
    r13 = v3102;

    // 0x1400e4c88: mov r8, r13
    r8 = v4163;

    // 0x1400e4c8b: xor r8, rdi
    r8 = t48;

    // 0x1400e4c8e: imul r8, rdi
    r8 = t49;

    // 0x1400e4c92: mov rcx, r8
    rcx = v4174;

    // 0x1400e4c95: shr rcx, 0x3c
    rcx = t50;

    // 0x1400e4c99: mov rsi, r8
    rsi = v4174;

    // 0x1400e4c9c: shr rsi, 0x20
    rsi = t51;

    // 0x1400e4ca0: shr rsi, cl
    rsi = t52;

    // 0x1400e4ca3: xor rsi, r8
    rsi = t53;

    // 0x1400e4cb0: mov r9, r13
    r9 = v4163;

    // 0x1400e4cb3: xor r9, r8
    r9 = t54;

    // 0x1400e4cb6: imul r9, r8
    r9 = t55;

    // 0x1400e4cba: mov rcx, r9
    rcx = v4221;

    // 0x1400e4cbd: shr rcx, 0x3c
    rcx = t56;

    // 0x1400e4cc1: mov r10, r9
    r10 = v4221;

    // 0x1400e4cc4: shr r10, 0x20
    r10 = t57;

    // 0x1400e4cc8: shr r10, cl
    r10 = t58;

    // 0x1400e4ccb: imul rsi, rdi
    rsi = t59;

    // 0x1400e4ccf: xor r10, r9
    r10 = t60;

    // 0x1400e4cd2: imul r10, r8
    r10 = t61;

    // 0x1400e4cd6: xor r10, rsi
    r10 = t62;

    // 0x1400e4ce3: mov r8, r13
    r8 = v4163;

    // 0x1400e4ce6: xor r8, rdi
    r8 = t63;

    // 0x1400e4ce9: imul r8, rdi
    r8 = t64;

    // 0x1400e4ced: mov rcx, r8
    rcx = v4283;

    // 0x1400e4cf0: shr rcx, 0x3c
    rcx = t65;

    // 0x1400e4cf4: mov r9, r8
    r9 = v4283;

    // 0x1400e4cf7: shr r9, 0x20
    r9 = t66;

    // 0x1400e4cfb: shr r9, cl
    r9 = t67;

    // 0x1400e4d08: xor rcx, r10
    rcx = t68;

    // 0x1400e4d0b: xor r9, r8
    r9 = t69;

    // 0x1400e4d0e: imul r9, rdi
    r9 = t70;

    // 0x1400e4d12: xor r9, rsi
    r9 = t71;

    // 0x1400e4d1f: xor rdi, r9
    rdi = t72;

    // 0x1400e4d22: imul rdx, r11
    rdx = t73;

    // 0x1400e4d29: mov r10, rbx
    r10 = v3736;

    // 0x1400e4d3d: sub r11, rdx
    r11 = t74;

    // 0x1400e4d40: imul r11, r8
    r11 = v4376;

    // 0x1400e4d44: or rdi, rcx
    rdi = t75;

    // 0x1400e4d47: sete bl
    rbx = t76;

    // 0x1400e4d54: mov r8, r13
    r8 = v4163;

    // 0x1400e4d57: xor r8, rdi
    r8 = t77;

    // 0x1400e4d5a: imul r8, rdi
    r8 = t78;

    // 0x1400e4d5e: mov rcx, r8
    rcx = v4408;

    // 0x1400e4d61: shr rcx, 0x3c
    rcx = t79;

    // 0x1400e4d65: mov r9, r8
    r9 = v4408;

    // 0x1400e4d68: shr r9, 0x20
    r9 = t80;

    // 0x1400e4d6c: shr r9, cl
    r9 = t81;

    // 0x1400e4d7d: xor r9, r8
    r9 = t82;

    // 0x1400e4d80: imul r9, rdi
    r9 = t83;

    // 0x1400e4d84: mov rdi, r10
    rdi = v4354;

    // 0x1400e4d87: and dil, bl
    rdi = t84;

    // 0x1400e4d8a: xor r9, rsi
    r9 = t85;

    // 0x1400e4d9f: sete cl
    rcx = t86;

    // 0x1400e4da2: movzx eax, dil
    rax = t87;

    // 0x1400e4da6: and ecx, eax
    rcx = t88;

    // 0x1400e4da8: mov r9, rcx
    r9 = v4496;

    // 0x1400e4db9: mov rdi, r13
    rdi = v4163;

    // 0x1400e4dbc: xor rdi, rax
    rdi = t89;

    // 0x1400e4dbf: imul rdi, rax
    rdi = t90;

    // 0x1400e4dc3: mov rcx, rdi
    rcx = v4527;

    // 0x1400e4dc6: shr rcx, 0x3c
    rcx = t91;

    // 0x1400e4dca: mov r8, rdi
    r8 = v4527;

    // 0x1400e4dcd: shr r8, 0x20
    r8 = t92;

    // 0x1400e4dd1: shr r8, cl
    r8 = t93;

    // 0x1400e4dd4: xor r8, rdi
    r8 = t94;

    // 0x1400e4dd7: imul r8, rax
    r8 = t95;

    // 0x1400e4ddb: xor r8, rsi
    r8 = t96;

    // 0x1400e4dde: add r11, rdx
    r11 = t97;

    // 0x1400e4de1: sub r8, r11
    r8 = t98;

    // 0x1400e4dee: add r14, r8
    r14 = t99;

    // 0x1400e4df1: imul r14, r9
    r14 = t100;

    // 0x1400e4df5: add r14, r11
    r14 = t101;

    // 0x1400e4e02: mov r10, qword ptr [rbp - 0x40]
    r10 = v3128;

    // 0x1400e4e06: mov rdi, r10
    rdi = v4614;

    // 0x1400e4e09: xor rdi, rsi
    rdi = v4612;

    // 0x1400e4e10: mov rcx, rdi
    rcx = v4625;

    // 0x1400e4e17: mov rdx, rdi
    rdx = v4625;

    // 0x1400e4e2b: mov r9, r10
    r9 = v4614;

    // 0x1400e4e2e: mov r15, r10
    r15 = v4614;

    // 0x1400e4e31: xor r9, r8
    r9 = v4654;

    // 0x1400e4e38: mov rcx, r9
    rcx = v4667;

    // 0x1400e4e3f: mov r10, r9
    r10 = v4667;

    // 0x1400e4e71: mov r8, r15
    r8 = v4658;

    // 0x1400e4e74: xor r8, rdi
    r8 = v4734;

    // 0x1400e4e7b: mov rcx, r8
    rcx = v4745;

    // 0x1400e4e82: mov r9, r8
    r9 = v4745;

    // 0x1400e4ea6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3040;

    // 0x1400e4eb7: sub rdi, r14
    rdi = t102;

    // 0x1400e4ec2: imul rdi, r8
    rdi = v4814;

    // 0x1400e4ed7: mov r9, r15
    r9 = v4658;

    // 0x1400e4eda: xor r9, rsi
    r9 = v4848;

    // 0x1400e4ee1: mov rcx, r9
    rcx = v4859;

    // 0x1400e4ee8: mov r10, r9
    r10 = v4859;

    // 0x1400e4f12: mov r11, rsi
    r11 = v4930;

    // 0x1400e4f1f: mov r10, r15
    r10 = v4658;

    // 0x1400e4f22: xor r10, r9
    r10 = v4934;

    // 0x1400e4f29: mov rcx, r10
    rcx = v4945;

    // 0x1400e4f30: mov rsi, r10
    rsi = v4945;

    // 0x1400e4f41: mov rbx, r11
    rbx = v4976;

    // 0x1400e4f52: sub rsi, r14
    rsi = t103;

    // 0x1400e4f55: sub rsi, rdi
    rsi = t104;

    // 0x1400e4f62: mov rax, qword ptr [rbp - 0x58]
    rax = v3087;

    // 0x1400e4f66: mov r9, rax
    r9 = v5032;

    // 0x1400e4f70: mov rcx, r9
    rcx = v5043;

    // 0x1400e4f77: mov r15, r9
    r15 = v5043;

    // 0x1400e4f8b: add r8, rsi
    r8 = t105;

    // 0x1400e4f9f: mov rsi, rax
    rsi = v5032;

    // 0x1400e4fa9: mov rcx, rsi
    rcx = v5104;

    // 0x1400e4fb0: mov r9, rsi
    r9 = v5104;

    // 0x1400e4fb7: shr r9, cl
    r9 = v5119;

    // 0x1400e4fdb: mov r10, rax
    r10 = v5032;

    // 0x1400e4fe5: mov rcx, r10
    rcx = v5171;

    // 0x1400e4fec: mov rsi, r10
    rsi = v5171;

    // 0x1400e500a: mov r10, rax
    r10 = v5032;

    // 0x1400e5014: mov rcx, r10
    rcx = v5229;

    // 0x1400e501b: mov r11, r10
    r11 = v5229;

    // 0x1400e5050: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2813;

    // 0x1400e5059: lea r12, [rdi + r8]
    r12 = v4835;

    // 0x1400e505d: add r12, r14
    r12 = t106;

    // 0x1400e506a: sub rdx, r12
    rdx = t107;

    // 0x1400e5086: mov rsi, rcx
    rsi = v5364;

    // 0x1400e509a: mov rcx, rax
    rcx = v5382;

    // 0x1400e50a1: mov r11, rax
    r11 = v5382;

    // 0x1400e50a8: shr r11, cl
    r11 = v5397;

    // 0x1400e50b5: sub r11, r14
    r11 = t108;

    // 0x1400e50b8: sub r11, rdi
    r11 = t109;

    // 0x1400e50bb: sub r11, r8
    r11 = v5437;

    // 0x1400e50be: sub r11, rdx
    r11 = v5445;

    // 0x1400e50cb: add rax, r11
    rax = t110;

    // 0x1400e50ce: add r12, qword ptr [rbp - 0x68]
    r12 = t111;

    // 0x1400e50d2: add r12, rdx
    r12 = v5471;

    // 0x1400e50d9: mov r11, rsi
    r11 = v5371;

    // 0x1400e50e0: add r12, rax
    r12 = v5479;

    // 0x1400e50ed: and rax, r13
    rax = t112;

    // 0x1400e50f0: add rax, rax
    rax = t113;

    // 0x1400e50fd: lea rcx, [rdx + r13]
    rcx = t114;

    // 0x1400e5101: mov rdi, rcx
    rdi = v5531;

    // 0x1400e5104: sub rcx, rax
    rcx = t115;

    // 0x1400e5111: and rdi, r8
    rdi = t116;

    // 0x1400e5114: mov rsi, r13
    rsi = v4163;

    // 0x1400e5117: shr rsi, 0x2a
    rsi = t117;

    // 0x1400e511b: mov r9, r13
    r9 = v4163;

    // 0x1400e511e: mov rax, r13
    rax = v4163;

    // 0x1400e5121: shr r9, 0x29
    r9 = t118;

    // 0x1400e5125: and r9d, 0xf5857
    r9 = t119;

    // 0x1400e512f: adc esi, 0
    rsi = t120;

    // 0x1400e5132: and rcx, r8
    rcx = t121;

    // 0x1400e5138: sbb esi, r9d
    rsi = t122;

    // 0x1400e513b: add esi, 0x27ac2b
    rsi = t123;

    // 0x1400e5141: shl rsi, 0x2a
    rsi = t124;

    // 0x1400e5145: or rsi, rcx
    rsi = t125;

    // 0x1400e5148: mov rdx, qword ptr [rbp - 8]
    rdx = v3074;

    // 0x1400e514c: sub rdx, rsi
    rdx = t126;

    // 0x1400e514f: mov rcx, rdx
    rcx = v5646;

    // 0x1400e5152: mov r13, rdx
    r13 = v5646;

    // 0x1400e5155: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4141;

    // 0x1400e5159: imul rcx, rdi
    rcx = t127;

    // 0x1400e515d: mov r10, qword ptr [rbp - 0x80]
    r10 = v4496;

    // 0x1400e5161: mov rdx, r10
    rdx = v5664;

    // 0x1400e5164: mov r9, qword ptr [rbp - 0x48]
    r9 = v4356;

    // 0x1400e5168: or rdx, r9
    rdx = t128;

    // 0x1400e516f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2871;

    // 0x1400e5173: add r14, rax
    r14 = t129;

    // 0x1400e5176: mov r8, rax
    r8 = v5563;

    // 0x1400e5179: sub r8, rsi
    r8 = t130;

    // 0x1400e517c: mov r15, qword ptr [rbp - 0x38]
    r15 = v4976;

    // 0x1400e5180: or r15, qword ptr [rbp - 0x18]
    r15 = v4822;

    // 0x1400e5184: or r11, qword ptr [rbp - 0x10]
    r11 = v5336;

    // 0x1400e5188: mov rdx, r9
    rdx = v5668;

    // 0x1400e518b: or rdx, rdi
    rdx = t131;

    // 0x1400e518e: or rdx, r15
    rdx = t132;

    // 0x1400e5191: mov rdi, r11
    rdi = v5717;

    // 0x1400e5194: or rdi, r10
    rdi = v5664;

    // 0x1400e5197: or rdi, rdx
    rdi = t133;

    // 0x1400e519a: imul rdi, r8
    rdi = t134;

    // 0x1400e519e: sub r8, rcx
    r8 = t135;

    // 0x1400e51a1: imul r8, qword ptr [rbp - 8]
    r8 = t136;

    // 0x1400e51a6: add r8, rcx
    r8 = t137;

    // 0x1400e51a9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x1400e51b5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3156;

    // 0x1400e51bc: sub r13, r8
    r13 = t138;

    // 0x1400e51bf: sub r9, r8
    r9 = t139;

    // 0x1400e51c2: lea rcx, [r8 + rsi]
    rcx = t140;

    // 0x1400e51c6: imul r13, r15
    r13 = v5808;

    // 0x1400e51ca: add rcx, r13
    rcx = t141;

    // 0x1400e51cd: sub r9, rsi
    r9 = t142;

    // 0x1400e51d0: sub r9, r13
    r9 = t143;

    // 0x1400e51d7: add r9, rcx
    r9 = v5830;

    // 0x1400e51e4: lea rax, [r12 + r13]
    rax = t144;

    // 0x1400e51e8: add rax, 0xa5d2a
    rax = t145;

    // 0x1400e51f2: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x1400e520f: mov rax, qword ptr [rbp - 0xb0]
    rax = v2892;

    // 0x1400e5216: sub rax, r9
    rax = t146;

    // 0x1400e5219: mov rcx, r14
    rcx = v5690;

    // 0x1400e521c: sub rcx, r9
    rcx = t147;

    // 0x1400e5226: mov r8, rdx
    r8 = v5733;

    // 0x1400e5229: or r8, r10
    r8 = t148;

    // 0x1400e522c: mov r14, r10
    r14 = v5664;

    // 0x1400e522f: imul rax, r8
    rax = t149;

    // 0x1400e5233: sub rcx, rax
    rcx = t150;

    // 0x1400e5236: add r9, rax
    r9 = t151;

    // 0x1400e5243: add rdx, r9
    rdx = t152;

    // 0x1400e524a: add rdx, rcx
    rdx = v5983;

    // 0x1400e5252: add rdi, rsi
    rdi = t153;

    // 0x1400e525d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3156;

    // 0x1400e5261: mov rdx, rsi
    rdx = v6033;

    // 0x1400e5264: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3130;

    // 0x1400e526b: or rdx, r10
    rdx = v6037;

    // 0x1400e526e: lea rax, [rsi + r10]
    rax = v6037;

    // 0x1400e5272: mov rdi, rax
    rdi = v6046;

    // 0x1400e5282: mov r9, rsi
    r9 = v6033;

    // 0x1400e5288: and rdi, rdx
    rdi = t154;

    // 0x1400e528b: shr r10, 0x27
    r10 = t155;

    // 0x1400e5295: or ecx, r10d
    rcx = t156;

    // 0x1400e529b: adc esi, r10d
    rsi = t157;

    // 0x1400e52a4: sbb esi, ecx
    rsi = t158;

    // 0x1400e52a6: shl rsi, 0x27
    rsi = t159;

    // 0x1400e52aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3115;

    // 0x1400e52b1: sub rax, rcx
    rax = t160;

    // 0x1400e52b4: add rax, rsi
    rax = t161;

    // 0x1400e52bb: add rax, rcx
    rax = v6148;

    // 0x1400e52d3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3128;

    // 0x1400e52e7: mov rdx, rdi
    rdx = v6210;

    // 0x1400e52ea: mov r9, qword ptr [rbp - 0x50]
    r9 = v4141;

    // 0x1400e52ee: imul rdx, r9
    rdx = t162;

    // 0x1400e52f2: add rax, rdx
    rax = t163;

    // 0x1400e52f5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3669;

    // 0x1400e52fc: sub rsi, rax
    rsi = t164;

    // 0x1400e52ff: add rsi, rcx
    rsi = t165;

    // 0x1400e5302: imul rsi, qword ptr [rbp - 8]
    rsi = t166;

    // 0x1400e5307: sub rdi, rdx
    rdi = t167;

    // 0x1400e530a: or r15, r11
    r15 = v5710;

    // 0x1400e530d: sub rdi, rsi
    rdi = t168;

    // 0x1400e5310: imul rdi, r15
    rdi = v6271;

    // 0x1400e5314: add rsi, rax
    rsi = t169;

    // 0x1400e5321: add rax, rsi
    rax = t170;

    // 0x1400e5324: add rax, rdi
    rax = t171;

    // 0x1400e532f: mov rax, qword ptr [rbp - 0x58]
    rax = v3087;

    // 0x1400e5333: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3143;

    // 0x1400e533a: sub rdx, rax
    rdx = t172;

    // 0x1400e533d: imul rdx, r8
    rdx = t173;

    // 0x1400e5341: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3169;

    // 0x1400e534b: add rax, rdx
    rax = t174;

    // 0x1400e534e: sub rcx, rdx
    rcx = t175;

    // 0x1400e5355: add rcx, rax
    rcx = v6346;

    // 0x1400e536a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4026;

    // 0x1400e5371: sub rax, rcx
    rax = t176;

    // 0x1400e5374: add rcx, qword ptr [rbp - 0x68]
    rcx = t177;

    // 0x1400e5378: mov rdx, rcx
    rdx = v6397;

    // 0x1400e5385: add rcx, rdx
    rcx = t178;

    // 0x1400e5388: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4822;

    // 0x1400e538c: imul rax, rsi
    rax = v6389;

    // 0x1400e5390: add rcx, rax
    rcx = t179;

    // 0x1400e53a5: imul rax, r9
    rax = t180;

    // 0x1400e53b3: imul rcx, r9
    rcx = t181;

    // 0x1400e53c1: add rdx, rcx
    rdx = t182;

    // 0x1400e53c4: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6456;

    // 0x1400e53c9: sub rcx, rdx
    rcx = t183;

    // 0x1400e53d6: add rdi, rcx
    rdi = t184;

    // 0x1400e53d9: imul rdi, r14
    rdi = t185;

    // 0x1400e53dd: sub rcx, rdi
    rcx = t186;

    // 0x1400e53e0: add r13, rcx
    r13 = t187;

    // 0x1400e53e3: imul r13, rsi
    r13 = v6498;

    // 0x1400e53e7: sub rcx, r13
    rcx = t188;

    // 0x1400e53f4: lea r9, [rcx + rsi]
    r9 = t189;

    // 0x1400e53fd: sub rcx, r9
    rcx = v6510;

    // 0x1400e540a: add r10, rcx
    r10 = t190;

    // 0x1400e5412: sub rcx, r10
    rcx = v6526;

    // 0x1400e5415: add rcx, rsi
    rcx = t191;

    // 0x1400e541d: add rax, qword ptr [rbp - 0x70]
    rax = t192;

    // 0x1400e5421: add rax, rdx
    rax = t193;

    // 0x1400e5424: add rax, rdi
    rax = t194;

    // 0x1400e5427: add rax, r13
    rax = t195;

    // 0x1400e542a: add rax, r9
    rax = v6592;

    // 0x1400e542d: add rax, r10
    rax = v6600;

    // 0x1400e5430: add rax, rcx
    rax = v6608;

    // 0x1400e543d: add rcx, rax
    rcx = t196;

    // 0x1400e5440: add rcx, qword ptr [rbp - 0x28]
    rcx = t197;

    // 0x1400e544b: pop rbp
    rbp = v2057;

    // 0x1400e47f5: mov rbp, rsp
    rbp = v6655;

    // 0x1400e47ff: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1400e4807: mov r8, qword ptr [r12 + 0x198]
    r8 = v6423;

    // 0x1400e481f: seta r13b
    r13 = t198;

    // 0x1400e4823: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1400e4839: xor rdx, r8
    rdx = t199;

    // 0x1400e4846: add rdx, rsi
    rdx = t200;

    // 0x1400e4853: add rcx, rdx
    rcx = t201;

    // 0x1400e4856: imul rcx, r13
    rcx = t202;

    // 0x1400e486b: mov rdi, qword ptr [r12 + 0x30]
    rdi = v5995;

    // 0x1400e4870: add rdi, rdx
    rdi = t203;

    // 0x1400e4884: xor rdi, r8
    rdi = t204;

    // 0x1400e4887: add rdi, rsi
    rdi = t205;

    // 0x1400e4894: add rdx, rdi
    rdx = t206;

    // 0x1400e4897: imul rdx, r13
    rdx = t207;

    // 0x1400e48a5: xor rsi, r8
    rsi = t208;

    // 0x1400e48b8: seta r10b
    r10 = t209;

    // 0x1400e48ca: xor rdi, r8
    rdi = t210;

    // 0x1400e48cd: sub rdi, rsi
    rdi = t211;

    // 0x1400e48da: add r15, rdi
    r15 = t212;

    // 0x1400e48dd: imul r15, r10
    r15 = t213;

    // 0x1400e48f4: seta bl
    rbx = t214;

    // 0x1400e48fb: add r15, rsi
    r15 = t215;

    // 0x1400e48fe: mov rsi, qword ptr [r12]
    rsi = v5870;

    // 0x1400e4906: mov rsi, qword ptr [r12 + 8]
    rsi = v5858;

    // 0x1400e4918: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1400e491d: mov rsi, qword ptr [r12 + 0x88]
    rsi = v6014;

    // 0x1400e4929: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v6170;

    // 0x1400e4938: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v6301;

    // 0x1400e4940: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400e494f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6366;

    // 0x1400e4971: sub rax, r15
    rax = t216;

    // 0x1400e497b: sub rax, r9
    rax = t217;

    // 0x1400e4988: add rcx, rax
    rcx = t218;

    // 0x1400e498b: imul rcx, rbx
    rcx = t219;

    // 0x1400e4999: xor rax, r8
    rax = t220;

    // 0x1400e499c: sub rax, r15
    rax = t221;

    // 0x1400e499f: sub rax, rcx
    rax = t222;

    // 0x1400e49ac: add rdx, rax
    rdx = t223;

    // 0x1400e49af: add r15, r9
    r15 = t224;

    // 0x1400e49b2: add r15, rcx
    r15 = t225;

    // 0x1400e49b5: imul rdx, r13
    rdx = t226;

    // 0x1400e49bd: add r15, rdx
    r15 = t227;

    // 0x1400e49c5: mov r8, rdi
    r8 = v7013;

    // 0x1400e49c8: mov r10, rdi
    r10 = v7013;

    // 0x1400e49cb: and r10, rax
    r10 = t228;

    // 0x1400e49d5: mov r12, rdi
    r12 = v7013;

    // 0x1400e49dc: shr r12, 0x1a
    r12 = t229;

    // 0x1400e49e0: and r12, rax
    r12 = t230;

    // 0x1400e49e3: imul rsi, r10, 0x120cd1d
    rsi = t231;

    // 0x1400e49ea: mov rcx, rsi
    rcx = v7233;

    // 0x1400e49ed: shl rcx, 0x1a
    rcx = t232;

    // 0x1400e49f1: imul rdx, r12, 0xb8fe1d
    rdx = t233;

    // 0x1400e49f8: mov rax, rdx
    rax = v7246;

    // 0x1400e49fb: shl rax, 0x1a
    rax = t234;

    // 0x1400e49ff: imul rbx, r10, 0xb8fe1d
    rbx = t235;

    // 0x1400e4a06: add rax, rbx
    rax = t236;

    // 0x1400e4a09: mov r14, rax
    r14 = v7263;

    // 0x1400e4a0c: add rax, rcx
    rax = t237;

    // 0x1400e4a19: and r14, r9
    r14 = t238;

    // 0x1400e4a1c: and r9, rax
    r9 = t239;

    // 0x1400e4a29: and rcx, rax
    rcx = t240;

    // 0x1400e4a2c: add rcx, rcx
    rcx = t241;

    // 0x1400e4a39: add rax, rdi
    rax = t242;

    // 0x1400e4a3c: mov rdi, rax
    rdi = v7316;

    // 0x1400e4a3f: sub rax, rcx
    rax = t243;

    // 0x1400e4a42: imul ecx, r10d, 0x29c
    rcx = t244;

    // 0x1400e4a49: imul r10d, r12d, 0x120cd1d
    r10 = t245;

    // 0x1400e4a50: add r10d, ecx
    r10 = t246;

    // 0x1400e4a53: shr rdx, 0x1a
    rdx = t247;

    // 0x1400e4a57: add edx, r10d
    rdx = t248;

    // 0x1400e4a5a: shr rsi, 0x1a
    rsi = t249;

    // 0x1400e4a5e: shr r8, 0x34
    r8 = t250;

    // 0x1400e4a62: imul ecx, r8d, 0xb8fe1d
    rcx = t251;

    // 0x1400e4a69: add ecx, esi
    rcx = t252;

    // 0x1400e4a6b: add ecx, edx
    rcx = t253;

    // 0x1400e4a77: mov r8, qword ptr [rbp - 0x30]
    r8 = v6679;

    // 0x1400e4a7b: xor rdx, r8
    rdx = t254;

    // 0x1400e4a88: and rdi, r10
    rdi = t255;

    // 0x1400e4a8b: mov r12, r9
    r12 = v7290;

    // 0x1400e4a8e: shr r12, 0x26
    r12 = t256;

    // 0x1400e4a97: seta sil
    rsi = t257;

    // 0x1400e4a9e: adc esi, ecx
    rsi = t258;

    // 0x1400e4aa0: shr r9, 0x25
    r9 = t259;

    // 0x1400e4aa4: mov ecx, esi
    rcx = t258;

    // 0x1400e4aa6: shl esi, 0xf
    rsi = t260;

    // 0x1400e4aa9: or r9d, esi
    r9 = t261;

    // 0x1400e4aac: shl ecx, 0xe
    rcx = t262;

    // 0x1400e4aaf: and r9d, 0x24a164f
    r9 = t263;

    // 0x1400e4ac3: adc r12d, ecx
    r12 = t264;

    // 0x1400e4ac6: and rax, r10
    rax = t265;

    // 0x1400e4acc: sbb r12d, r9d
    r12 = t266;

    // 0x1400e4acf: add r12d, 0x1250b27
    r12 = t267;

    // 0x1400e4ad6: shl r12, 0x26
    r12 = t268;

    // 0x1400e4ada: or r12, rax
    r12 = t269;

    // 0x1400e4ae4: mov rax, qword ptr [rbp - 0x70]
    rax = v6700;

    // 0x1400e4ae8: add rax, rdx
    rax = t270;

    // 0x1400e4aeb: mov rcx, r12
    rcx = v7569;

    // 0x1400e4aee: sub rcx, rax
    rcx = t271;

    // 0x1400e4afb: add rsi, rcx
    rsi = t272;

    // 0x1400e4b08: xor rcx, r8
    rcx = t273;

    // 0x1400e4b0b: mov r12, r8
    r12 = v7408;

    // 0x1400e4b0e: sub rcx, rdx
    rcx = t274;

    // 0x1400e4b11: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6853;

    // 0x1400e4b15: imul rsi, rbx
    rsi = t275;

    // 0x1400e4b19: sub rcx, rsi
    rcx = t276;

    // 0x1400e4b26: add rdx, rcx
    rdx = t277;

    // 0x1400e4b29: add rsi, rax
    rsi = t278;

    // 0x1400e4b36: add rax, rsi
    rax = t279;

    // 0x1400e4b39: imul rdx, r13
    rdx = t280;

    // 0x1400e4b3d: add rax, rdx
    rax = t281;

    // 0x1400e4b4a: mov rsi, r11
    rsi = v6985;

    // 0x1400e4b4d: xor rsi, rdx
    rsi = t282;

    // 0x1400e4b50: imul rsi, rdx
    rsi = t283;

    // 0x1400e4b54: mov rcx, rsi
    rcx = v7701;

    // 0x1400e4b57: shr rcx, 0x3c
    rcx = t284;

    // 0x1400e4b5b: mov r14, rsi
    r14 = v7701;

    // 0x1400e4b5e: shr r14, 0x20
    r14 = t285;

    // 0x1400e4b62: shr r14, cl
    r14 = t286;

    // 0x1400e4b6f: mov r9, r11
    r9 = v6985;

    // 0x1400e4b72: xor r9, rdi
    r9 = t287;

    // 0x1400e4b75: imul r9, rdi
    r9 = t288;

    // 0x1400e4b79: mov rcx, r9
    rcx = v7741;

    // 0x1400e4b7c: shr rcx, 0x3c
    rcx = t289;

    // 0x1400e4b80: mov r10, r9
    r10 = v7741;

    // 0x1400e4b83: shr r10, 0x20
    r10 = t290;

    // 0x1400e4b87: shr r10, cl
    r10 = t291;

    // 0x1400e4b8a: xor r14, rsi
    r14 = t292;

    // 0x1400e4b8d: imul r14, rdx
    r14 = t293;

    // 0x1400e4b91: xor r10, r9
    r10 = t294;

    // 0x1400e4b94: imul r10, rdi
    r10 = t295;

    // 0x1400e4ba2: mov rdi, r11
    rdi = v6985;

    // 0x1400e4ba5: xor rdi, rsi
    rdi = t296;

    // 0x1400e4ba8: imul rdi, rsi
    rdi = t297;

    // 0x1400e4bac: mov rcx, rdi
    rcx = v7803;

    // 0x1400e4baf: shr rcx, 0x3c
    rcx = t298;

    // 0x1400e4bb3: mov rdx, rdi
    rdx = v7803;

    // 0x1400e4bb6: shr rdx, 0x20
    rdx = t299;

    // 0x1400e4bba: shr rdx, cl
    rdx = t300;

    // 0x1400e4bbd: xor rdx, rdi
    rdx = t301;

    // 0x1400e4bc0: imul rdx, rsi
    rdx = t302;

    // 0x1400e4bc4: xor rdx, r14
    rdx = t303;

    // 0x1400e4bd1: mov rdi, r11
    rdi = v6985;

    // 0x1400e4bd4: xor rdi, rsi
    rdi = t304;

    // 0x1400e4bd7: imul rdi, rsi
    rdi = t305;

    // 0x1400e4bdb: mov rcx, rdi
    rcx = v7861;

    // 0x1400e4bde: shr rcx, 0x3c
    rcx = t306;

    // 0x1400e4be2: mov r9, rdi
    r9 = v7861;

    // 0x1400e4be5: shr r9, 0x20
    r9 = t307;

    // 0x1400e4be9: shr r9, cl
    r9 = t308;

    // 0x1400e4bf6: xor rcx, rdx
    rcx = t309;

    // 0x1400e4bf9: xor r9, rdi
    r9 = t310;

    // 0x1400e4bfc: imul r9, rsi
    r9 = t311;

    // 0x1400e4c00: xor r9, r14
    r9 = t312;

    // 0x1400e4c0d: xor rdi, r9
    rdi = t313;

    // 0x1400e4c10: xor r10, r14
    r10 = t314;

    // 0x1400e4c24: add rdx, r10
    rdx = t315;

    // 0x1400e4c29: or rdi, rcx
    rdi = t316;

    // 0x1400e4c2c: sete sil
    rsi = t317;

    // 0x1400e4c3a: xor r11, rdi
    r11 = t318;

    // 0x1400e4c3d: imul r11, rdi
    r11 = t319;

    // 0x1400e4c41: mov rcx, r11
    rcx = v7979;

    // 0x1400e4c44: shr rcx, 0x3c
    rcx = t320;

    // 0x1400e4c48: mov r9, r11
    r9 = v7979;

    // 0x1400e4c4b: shr r9, 0x20
    r9 = t321;

    // 0x1400e4c4f: shr r9, cl
    r9 = t322;

    // 0x1400e4c52: xor r9, r11
    r9 = t323;

    // 0x1400e4c55: imul r9, rdi
    r9 = t324;

    // 0x1400e4c59: xor r9, r14
    r9 = t325;

    // 0x1400e4c6e: sete cl
    rcx = t326;

    // 0x1400e4c71: and ecx, esi
    rcx = t327;

    // 0x1400e4c73: mov r11, rcx
    r11 = v8041;

    // 0x1400e4c84: mov r13, qword ptr [rbp - 0x78]
    r13 = v6987;

    // 0x1400e4c88: mov r8, r13
    r8 = v8063;

    // 0x1400e4c8b: xor r8, rdi
    r8 = t328;

    // 0x1400e4c8e: imul r8, rdi
    r8 = t329;

    // 0x1400e4c92: mov rcx, r8
    rcx = v8074;

    // 0x1400e4c95: shr rcx, 0x3c
    rcx = t330;

    // 0x1400e4c99: mov rsi, r8
    rsi = v8074;

    // 0x1400e4c9c: shr rsi, 0x20
    rsi = t331;

    // 0x1400e4ca0: shr rsi, cl
    rsi = t332;

    // 0x1400e4ca3: xor rsi, r8
    rsi = t333;

    // 0x1400e4cb0: mov r9, r13
    r9 = v8063;

    // 0x1400e4cb3: xor r9, r8
    r9 = t334;

    // 0x1400e4cb6: imul r9, r8
    r9 = t335;

    // 0x1400e4cba: mov rcx, r9
    rcx = v8121;

    // 0x1400e4cbd: shr rcx, 0x3c
    rcx = t336;

    // 0x1400e4cc1: mov r10, r9
    r10 = v8121;

    // 0x1400e4cc4: shr r10, 0x20
    r10 = t337;

    // 0x1400e4cc8: shr r10, cl
    r10 = t338;

    // 0x1400e4ccb: imul rsi, rdi
    rsi = t339;

    // 0x1400e4ccf: xor r10, r9
    r10 = t340;

    // 0x1400e4cd2: imul r10, r8
    r10 = t341;

    // 0x1400e4cd6: xor r10, rsi
    r10 = t342;

    // 0x1400e4ce3: mov r8, r13
    r8 = v8063;

    // 0x1400e4ce6: xor r8, rdi
    r8 = t343;

    // 0x1400e4ce9: imul r8, rdi
    r8 = t344;

    // 0x1400e4ced: mov rcx, r8
    rcx = v8183;

    // 0x1400e4cf0: shr rcx, 0x3c
    rcx = t345;

    // 0x1400e4cf4: mov r9, r8
    r9 = v8183;

    // 0x1400e4cf7: shr r9, 0x20
    r9 = t346;

    // 0x1400e4cfb: shr r9, cl
    r9 = t347;

    // 0x1400e4d08: xor rcx, r10
    rcx = t348;

    // 0x1400e4d0b: xor r9, r8
    r9 = t349;

    // 0x1400e4d0e: imul r9, rdi
    r9 = t350;

    // 0x1400e4d12: xor r9, rsi
    r9 = t351;

    // 0x1400e4d1f: xor rdi, r9
    rdi = t352;

    // 0x1400e4d22: imul rdx, r11
    rdx = t353;

    // 0x1400e4d26: mov r8d, r12d
    r8 = t354;

    // 0x1400e4d29: mov r10, rbx
    r10 = v7636;

    // 0x1400e4d2c: and r8d, r10d
    r8 = t355;

    // 0x1400e4d3d: sub r11, rdx
    r11 = t356;

    // 0x1400e4d40: imul r11, r8
    r11 = t357;

    // 0x1400e4d44: or rdi, rcx
    rdi = t358;

    // 0x1400e4d47: sete bl
    rbx = t359;

    // 0x1400e4d54: mov r8, r13
    r8 = v8063;

    // 0x1400e4d57: xor r8, rdi
    r8 = t360;

    // 0x1400e4d5a: imul r8, rdi
    r8 = t361;

    // 0x1400e4d5e: mov rcx, r8
    rcx = v8310;

    // 0x1400e4d61: shr rcx, 0x3c
    rcx = t362;

    // 0x1400e4d65: mov r9, r8
    r9 = v8310;

    // 0x1400e4d68: shr r9, 0x20
    r9 = t363;

    // 0x1400e4d6c: shr r9, cl
    r9 = t364;

    // 0x1400e4d7d: xor r9, r8
    r9 = t365;

    // 0x1400e4d80: imul r9, rdi
    r9 = t366;

    // 0x1400e4d84: mov rdi, r10
    rdi = v8255;

    // 0x1400e4d87: and dil, bl
    rdi = t367;

    // 0x1400e4d8a: xor r9, rsi
    r9 = t368;

    // 0x1400e4d9f: sete cl
    rcx = t369;

    // 0x1400e4da2: movzx eax, dil
    rax = t370;

    // 0x1400e4da6: and ecx, eax
    rcx = t371;

    // 0x1400e4da8: mov r9, rcx
    r9 = v8398;

    // 0x1400e4db9: mov rdi, r13
    rdi = v8063;

    // 0x1400e4dbc: xor rdi, rax
    rdi = t372;

    // 0x1400e4dbf: imul rdi, rax
    rdi = t373;

    // 0x1400e4dc3: mov rcx, rdi
    rcx = v8429;

    // 0x1400e4dc6: shr rcx, 0x3c
    rcx = t374;

    // 0x1400e4dca: mov r8, rdi
    r8 = v8429;

    // 0x1400e4dcd: shr r8, 0x20
    r8 = t375;

    // 0x1400e4dd1: shr r8, cl
    r8 = t376;

    // 0x1400e4dd4: xor r8, rdi
    r8 = t377;

    // 0x1400e4dd7: imul r8, rax
    r8 = t378;

    // 0x1400e4ddb: xor r8, rsi
    r8 = t379;

    // 0x1400e4dde: add r11, rdx
    r11 = t380;

    // 0x1400e4de1: sub r8, r11
    r8 = t381;

    // 0x1400e4dee: add r14, r8
    r14 = t382;

    // 0x1400e4df1: imul r14, r9
    r14 = t383;

    // 0x1400e4df5: add r14, r11
    r14 = t384;

    // 0x1400e4e02: mov r10, qword ptr [rbp - 0x40]
    r10 = v7013;

    // 0x1400e4e06: mov rdi, r10
    rdi = v8516;

    // 0x1400e4e09: xor rdi, rsi
    rdi = t385;

    // 0x1400e4e0c: imul rdi, rsi
    rdi = t386;

    // 0x1400e4e10: mov rcx, rdi
    rcx = v8527;

    // 0x1400e4e13: shr rcx, 0x3c
    rcx = t387;

    // 0x1400e4e17: mov rdx, rdi
    rdx = v8527;

    // 0x1400e4e1a: shr rdx, 0x20
    rdx = t388;

    // 0x1400e4e1e: shr rdx, cl
    rdx = t389;

    // 0x1400e4e2b: mov r9, r10
    r9 = v8516;

    // 0x1400e4e2e: mov r15, r10
    r15 = v8516;

    // 0x1400e4e31: xor r9, r8
    r9 = t390;

    // 0x1400e4e34: imul r9, r8
    r9 = t391;

    // 0x1400e4e38: mov rcx, r9
    rcx = v8569;

    // 0x1400e4e3b: shr rcx, 0x3c
    rcx = t392;

    // 0x1400e4e3f: mov r10, r9
    r10 = v8569;

    // 0x1400e4e42: shr r10, 0x20
    r10 = t393;

    // 0x1400e4e46: shr r10, cl
    r10 = t394;

    // 0x1400e4e49: xor rdx, rdi
    rdx = t395;

    // 0x1400e4e4c: imul rdx, rsi
    rdx = t396;

    // 0x1400e4e50: xor r10, r9
    r10 = t397;

    // 0x1400e4e53: imul r10, r8
    r10 = t398;

    // 0x1400e4e57: xor r10, rdx
    r10 = t399;

    // 0x1400e4e64: xor rsi, r10
    rsi = t400;

    // 0x1400e4e71: mov r8, r15
    r8 = v8560;

    // 0x1400e4e74: xor r8, rdi
    r8 = t401;

    // 0x1400e4e77: imul r8, rdi
    r8 = t402;

    // 0x1400e4e7b: mov rcx, r8
    rcx = v8647;

    // 0x1400e4e7e: shr rcx, 0x3c
    rcx = t403;

    // 0x1400e4e82: mov r9, r8
    r9 = v8647;

    // 0x1400e4e85: shr r9, 0x20
    r9 = t404;

    // 0x1400e4e89: shr r9, cl
    r9 = t405;

    // 0x1400e4e8c: xor r9, r8
    r9 = t406;

    // 0x1400e4e8f: imul r9, rdi
    r9 = t407;

    // 0x1400e4e93: xor r9, rdx
    r9 = t408;

    // 0x1400e4ea0: xor rcx, r9
    rcx = t409;

    // 0x1400e4ea3: mov ebx, r12d
    rbx = t410;

    // 0x1400e4ea6: mov r11, qword ptr [rbp - 0x10]
    r11 = v6925;

    // 0x1400e4eaa: and bl, r11b
    rbx = t411;

    // 0x1400e4eb7: sub rdi, r14
    rdi = t412;

    // 0x1400e4eba: movzx r8d, bl
    r8 = t413;

    // 0x1400e4ec2: imul rdi, r8
    rdi = t414;

    // 0x1400e4ec6: or rcx, rsi
    rcx = t415;

    // 0x1400e4ec9: sete r8b
    r8 = t416;

    // 0x1400e4ed7: mov r9, r15
    r9 = v8560;

    // 0x1400e4eda: xor r9, rsi
    r9 = t417;

    // 0x1400e4edd: imul r9, rsi
    r9 = t418;

    // 0x1400e4ee1: mov rcx, r9
    rcx = v8764;

    // 0x1400e4ee4: shr rcx, 0x3c
    rcx = t419;

    // 0x1400e4ee8: mov r10, r9
    r10 = v8764;

    // 0x1400e4eeb: shr r10, 0x20
    r10 = t420;

    // 0x1400e4eef: shr r10, cl
    r10 = t421;

    // 0x1400e4ef2: and r8b, r11b
    r8 = t422;

    // 0x1400e4ef5: xor r10, r9
    r10 = t423;

    // 0x1400e4ef8: imul r10, rsi
    r10 = t424;

    // 0x1400e4efc: xor r10, rdx
    r10 = t425;

    // 0x1400e4f0e: sete sil
    rsi = t426;

    // 0x1400e4f12: mov r11, rsi
    r11 = v8835;

    // 0x1400e4f1f: mov r10, r15
    r10 = v8560;

    // 0x1400e4f22: xor r10, r9
    r10 = t427;

    // 0x1400e4f25: imul r10, r9
    r10 = t428;

    // 0x1400e4f29: mov rcx, r10
    rcx = v8850;

    // 0x1400e4f2c: shr rcx, 0x3c
    rcx = t429;

    // 0x1400e4f30: mov rsi, r10
    rsi = v8850;

    // 0x1400e4f33: shr rsi, 0x20
    rsi = t430;

    // 0x1400e4f37: shr rsi, cl
    rsi = t431;

    // 0x1400e4f3a: movzx ecx, r8b
    rcx = t432;

    // 0x1400e4f3e: and r11d, ecx
    r11 = t433;

    // 0x1400e4f41: mov rbx, r11
    rbx = v8884;

    // 0x1400e4f48: xor rsi, r10
    rsi = t434;

    // 0x1400e4f4b: imul rsi, r9
    rsi = t435;

    // 0x1400e4f4f: xor rsi, rdx
    rsi = t436;

    // 0x1400e4f52: sub rsi, r14
    rsi = t437;

    // 0x1400e4f55: sub rsi, rdi
    rsi = t438;

    // 0x1400e4f62: mov rax, qword ptr [rbp - 0x58]
    rax = v6972;

    // 0x1400e4f66: mov r9, rax
    r9 = v8940;

    // 0x1400e4f70: mov rcx, r9
    rcx = v8951;

    // 0x1400e4f77: mov r15, r9
    r15 = v8951;

    // 0x1400e4f8b: add r8, rsi
    r8 = t439;

    // 0x1400e4f9f: mov rsi, rax
    rsi = v8940;

    // 0x1400e4fa9: mov rcx, rsi
    rcx = v9012;

    // 0x1400e4fb0: mov r9, rsi
    r9 = v9012;

    // 0x1400e4fb7: shr r9, cl
    r9 = v9027;

    // 0x1400e4fdb: mov r10, rax
    r10 = v8940;

    // 0x1400e4fe5: mov rcx, r10
    rcx = v9079;

    // 0x1400e4fec: mov rsi, r10
    rsi = v9079;

    // 0x1400e500a: mov r10, rax
    r10 = v8940;

    // 0x1400e5014: mov rcx, r10
    rcx = v9137;

    // 0x1400e501b: mov r11, r10
    r11 = v9137;

    // 0x1400e504c: imul r8, rbx
    r8 = t440;

    // 0x1400e5050: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6698;

    // 0x1400e5054: mov ebx, esi
    rbx = t441;

    // 0x1400e5056: and bl, r12b
    rbx = t442;

    // 0x1400e5059: lea r12, [rdi + r8]
    r12 = t443;

    // 0x1400e505d: add r12, r14
    r12 = t444;

    // 0x1400e506a: sub rdx, r12
    rdx = t445;

    // 0x1400e506d: movzx r10d, bl
    r10 = t446;

    // 0x1400e5075: imul rdx, r10
    rdx = t447;

    // 0x1400e5086: mov rsi, rcx
    rsi = v9275;

    // 0x1400e509a: mov rcx, rax
    rcx = v9293;

    // 0x1400e50a1: mov r11, rax
    r11 = v9293;

    // 0x1400e50a8: shr r11, cl
    r11 = v9308;

    // 0x1400e50b5: sub r11, r14
    r11 = t448;

    // 0x1400e50b8: sub r11, rdi
    r11 = t449;

    // 0x1400e50bb: sub r11, r8
    r11 = t450;

    // 0x1400e50be: sub r11, rdx
    r11 = t451;

    // 0x1400e50cb: add rax, r11
    rax = t452;

    // 0x1400e50ce: add r12, qword ptr [rbp - 0x68]
    r12 = t453;

    // 0x1400e50d2: add r12, rdx
    r12 = t454;

    // 0x1400e50d9: mov r11, rsi
    r11 = v9282;

    // 0x1400e50e0: add r12, rax
    r12 = v9390;

    // 0x1400e50ed: and rax, r13
    rax = t455;

    // 0x1400e50f0: add rax, rax
    rax = t456;

    // 0x1400e50fd: lea rcx, [rdx + r13]
    rcx = t457;

    // 0x1400e5101: mov rdi, rcx
    rdi = v9442;

    // 0x1400e5104: sub rcx, rax
    rcx = t458;

    // 0x1400e5111: and rdi, r8
    rdi = t459;

    // 0x1400e5114: mov rsi, r13
    rsi = v8063;

    // 0x1400e5117: shr rsi, 0x2a
    rsi = t460;

    // 0x1400e511b: mov r9, r13
    r9 = v8063;

    // 0x1400e511e: mov rax, r13
    rax = v8063;

    // 0x1400e5121: shr r9, 0x29
    r9 = t461;

    // 0x1400e5125: and r9d, 0xf5857
    r9 = t462;

    // 0x1400e512f: adc esi, 0
    rsi = t463;

    // 0x1400e5132: and rcx, r8
    rcx = t464;

    // 0x1400e5138: sbb esi, r9d
    rsi = t465;

    // 0x1400e513b: add esi, 0x27ac2b
    rsi = t466;

    // 0x1400e5141: shl rsi, 0x2a
    rsi = t467;

    // 0x1400e5145: or rsi, rcx
    rsi = t468;

    // 0x1400e5148: mov rdx, qword ptr [rbp - 8]
    rdx = v6959;

    // 0x1400e514c: sub rdx, rsi
    rdx = t469;

    // 0x1400e514f: mov rcx, rdx
    rcx = v9557;

    // 0x1400e5152: mov r13, rdx
    r13 = v9557;

    // 0x1400e5155: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8041;

    // 0x1400e5159: imul rcx, rdi
    rcx = t470;

    // 0x1400e515d: mov r10, qword ptr [rbp - 0x80]
    r10 = v8398;

    // 0x1400e5161: mov rdx, r10
    rdx = v9575;

    // 0x1400e5164: mov r9, qword ptr [rbp - 0x48]
    r9 = v8258;

    // 0x1400e5168: or rdx, r9
    rdx = t471;

    // 0x1400e516f: mov r14, qword ptr [rbp - 0x28]
    r14 = v6756;

    // 0x1400e5173: add r14, rax
    r14 = t472;

    // 0x1400e5176: mov r8, rax
    r8 = v9474;

    // 0x1400e5179: sub r8, rsi
    r8 = t473;

    // 0x1400e517c: mov r15, qword ptr [rbp - 0x38]
    r15 = v8884;

    // 0x1400e5180: or r15, qword ptr [rbp - 0x18]
    r15 = t474;

    // 0x1400e5184: or r11, qword ptr [rbp - 0x10]
    r11 = v9247;

    // 0x1400e5188: mov rdx, r9
    rdx = v9579;

    // 0x1400e518b: or rdx, rdi
    rdx = t475;

    // 0x1400e518e: or rdx, r15
    rdx = t476;

    // 0x1400e5191: mov rdi, r11
    rdi = v9628;

    // 0x1400e5194: or rdi, r10
    rdi = t477;

    // 0x1400e5197: or rdi, rdx
    rdi = t478;

    // 0x1400e519a: imul rdi, r8
    rdi = t479;

    // 0x1400e519e: sub r8, rcx
    r8 = t480;

    // 0x1400e51a1: imul r8, qword ptr [rbp - 8]
    r8 = t481;

    // 0x1400e51a6: add r8, rcx
    r8 = t482;

    // 0x1400e51a9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6679;

    // 0x1400e51ad: mov ecx, ebx
    rcx = t483;

    // 0x1400e51af: xor cl, 0x32
    rcx = t484;

    // 0x1400e51b2: add cl, 0x33
    rcx = t485;

    // 0x1400e51b5: mov r9, qword ptr [rbp - 0x60]
    r9 = v7041;

    // 0x1400e51bc: sub r13, r8
    r13 = t486;

    // 0x1400e51bf: sub r9, r8
    r9 = t487;

    // 0x1400e51c2: lea rcx, [r8 + rsi]
    rcx = t488;

    // 0x1400e51c6: imul r13, r15
    r13 = t489;

    // 0x1400e51ca: add rcx, r13
    rcx = t490;

    // 0x1400e51cd: sub r9, rsi
    r9 = t491;

    // 0x1400e51d0: sub r9, r13
    r9 = t492;

    // 0x1400e51d3: imul r9, r11
    r9 = t493;

    // 0x1400e51d7: add r9, rcx
    r9 = t494;

    // 0x1400e51e4: lea rax, [r12 + r13]
    rax = t495;

    // 0x1400e51e8: add rax, 0xa5d2a
    rax = t496;

    // 0x1400e51f2: mov r12, qword ptr [rbp - 0x98]
    r12 = v5889;

    // 0x1400e520c: xor r9, rbx
    r9 = t497;

    // 0x1400e520f: mov rax, qword ptr [rbp - 0xb0]
    rax = v6777;

    // 0x1400e5216: sub rax, r9
    rax = t498;

    // 0x1400e5219: mov rcx, r14
    rcx = v9601;

    // 0x1400e521c: sub rcx, r9
    rcx = t499;

    // 0x1400e521f: add r9, qword ptr [rbp - 0xa0]
    r9 = t500;

    // 0x1400e5226: mov r8, rdx
    r8 = v9644;

    // 0x1400e5229: or r8, r10
    r8 = t501;

    // 0x1400e522c: mov r14, r10
    r14 = v9575;

    // 0x1400e522f: imul rax, r8
    rax = t502;

    // 0x1400e5233: sub rcx, rax
    rcx = t503;

    // 0x1400e5236: add r9, rax
    r9 = t504;

    // 0x1400e5243: add rdx, r9
    rdx = t505;

    // 0x1400e5246: imul rcx, r11
    rcx = t506;

    // 0x1400e524a: add rdx, rcx
    rdx = t507;

    // 0x1400e5252: add rdi, rsi
    rdi = t508;

    // 0x1400e525d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7041;

    // 0x1400e5261: mov rdx, rsi
    rdx = v9945;

    // 0x1400e5264: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7015;

    // 0x1400e526b: or rdx, r10
    rdx = v9949;

    // 0x1400e526e: lea rax, [rsi + r10]
    rax = v9949;

    // 0x1400e5272: mov rdi, rax
    rdi = v9958;

    // 0x1400e5282: mov r9, rsi
    r9 = v9945;

    // 0x1400e5288: and rdi, rdx
    rdi = t509;

    // 0x1400e528b: shr r10, 0x27
    r10 = t510;

    // 0x1400e5295: or ecx, r10d
    rcx = t511;

    // 0x1400e529b: adc esi, r10d
    rsi = t512;

    // 0x1400e52a4: sbb esi, ecx
    rsi = t513;

    // 0x1400e52a6: shl rsi, 0x27
    rsi = t514;

    // 0x1400e52aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7000;

    // 0x1400e52b1: sub rax, rcx
    rax = t515;

    // 0x1400e52b4: add rax, rsi
    rax = t516;

    // 0x1400e52b7: imul rax, r11
    rax = t517;

    // 0x1400e52bb: add rax, rcx
    rax = t518;

    // 0x1400e52d0: xor rax, rbx
    rax = t519;

    // 0x1400e52d3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7013;

    // 0x1400e52d7: sub rdi, rax
    rdi = t520;

    // 0x1400e52e4: add rdi, rcx
    rdi = t521;

    // 0x1400e52e7: mov rdx, rdi
    rdx = v10122;

    // 0x1400e52ea: mov r9, qword ptr [rbp - 0x50]
    r9 = v8041;

    // 0x1400e52ee: imul rdx, r9
    rdx = t522;

    // 0x1400e52f2: add rax, rdx
    rax = t523;

    // 0x1400e52f5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7569;

    // 0x1400e52fc: sub rsi, rax
    rsi = t524;

    // 0x1400e52ff: add rsi, rcx
    rsi = t525;

    // 0x1400e5302: imul rsi, qword ptr [rbp - 8]
    rsi = t526;

    // 0x1400e5307: sub rdi, rdx
    rdi = t527;

    // 0x1400e530a: or r15, r11
    r15 = t528;

    // 0x1400e530d: sub rdi, rsi
    rdi = t529;

    // 0x1400e5310: imul rdi, r15
    rdi = t530;

    // 0x1400e5314: add rsi, rax
    rsi = t531;

    // 0x1400e5321: add rax, rsi
    rax = t532;

    // 0x1400e5324: add rax, rdi
    rax = t533;

    // 0x1400e532f: mov rax, qword ptr [rbp - 0x58]
    rax = v6972;

    // 0x1400e5333: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7028;

    // 0x1400e533a: sub rdx, rax
    rdx = t534;

    // 0x1400e533d: imul rdx, r8
    rdx = t535;

    // 0x1400e5341: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7054;

    // 0x1400e534b: add rax, rdx
    rax = t536;

    // 0x1400e534e: sub rcx, rdx
    rcx = t537;

    // 0x1400e5351: imul rcx, r11
    rcx = t538;

    // 0x1400e5355: add rcx, rax
    rcx = t539;

    // 0x1400e536a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7926;

    // 0x1400e5371: sub rax, rcx
    rax = t540;

    // 0x1400e5374: add rcx, qword ptr [rbp - 0x68]
    rcx = t541;

    // 0x1400e5378: mov rdx, rcx
    rdx = v10309;

    // 0x1400e5385: add rcx, rdx
    rcx = t542;

    // 0x1400e5388: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8727;

    // 0x1400e538c: imul rax, rsi
    rax = t543;

    // 0x1400e5390: add rcx, rax
    rcx = t544;

    // 0x1400e53a5: imul rax, r9
    rax = t545;

    // 0x1400e53b3: imul rcx, r9
    rcx = t546;

    // 0x1400e53c1: add rdx, rcx
    rdx = t547;

    // 0x1400e53c4: imul rdx, qword ptr [rbp - 0x48]
    rdx = t548;

    // 0x1400e53c9: sub rcx, rdx
    rcx = t549;

    // 0x1400e53d6: add rdi, rcx
    rdi = t550;

    // 0x1400e53d9: imul rdi, r14
    rdi = t551;

    // 0x1400e53dd: sub rcx, rdi
    rcx = t552;

    // 0x1400e53e0: add r13, rcx
    r13 = t553;

    // 0x1400e53e3: imul r13, rsi
    r13 = t554;

    // 0x1400e53e7: sub rcx, r13
    rcx = t555;

    // 0x1400e53f4: lea r9, [rcx + rsi]
    r9 = t556;

    // 0x1400e53f8: imul r9, qword ptr [rbp - 0x38]
    r9 = t557;

    // 0x1400e53fd: sub rcx, r9
    rcx = t558;

    // 0x1400e540a: add r10, rcx
    r10 = t559;

    // 0x1400e540d: imul r10, qword ptr [rbp - 0x10]
    r10 = t560;

    // 0x1400e5412: sub rcx, r10
    rcx = t561;

    // 0x1400e5415: add rcx, rsi
    rcx = t562;

    // 0x1400e541d: add rax, qword ptr [rbp - 0x70]
    rax = t563;

    // 0x1400e5421: add rax, rdx
    rax = t564;

    // 0x1400e5424: add rax, rdi
    rax = t565;

    // 0x1400e5427: add rax, r13
    rax = t566;

    // 0x1400e542a: add rax, r9
    rax = t567;

    // 0x1400e542d: add rax, r10
    rax = t568;

    // 0x1400e5430: add rax, rcx
    rax = v10520;

    // 0x1400e543d: add rcx, rax
    rcx = t569;

    // 0x1400e5440: add rcx, qword ptr [rbp - 0x28]
    rcx = t570;

    // 0x1400e544b: pop rbp
    rbp = v6650;

    // 0x14045d713: mov rsp, r12
    rsp = v9801;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9770;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9907;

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
    rsi = v9926;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10082;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10213;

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
    rdx = v10278;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10586;

    // 0x14014ff7b: mov rax, rcx
    rax = v10580;

    // 0x14014ff88: mov r10, rsi
    r10 = v10714;

    // 0x14014ff8b: imul r10, r8
    r10 = t571;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10722;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t572;

    // 0x14014ff96: mov rcx, r10
    rcx = v10722;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t573;

    // 0x14014ff9d: shr rbx, cl
    rbx = t574;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10636;

    // 0x14014ffa3: xor rbx, r10
    rbx = t575;

    // 0x14014ffa6: imul rbx, r8
    rbx = t576;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t577;

    // 0x14014ffad: shl rax, 0x30
    rax = t578;

    // 0x14014ffb1: or rax, r9
    rax = t579;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t580;

    // 0x14014ffc9: neg rcx
    rcx = t581;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t582;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t583;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t584;

    // 0x14014fff8: imul rdx, rbx
    rdx = t585;

    // 0x140150003: sub r9, rdx
    r9 = t586;

    // 0x140150006: mov rdx, rax
    rdx = v10778;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t587;
    *(uint8_t*)0x7fff001fee4e = t588;
    *(uint8_t*)0x7fff001fee4d = t589;
    *(uint8_t*)0x7fff001fee4c = t590;
    *(uint8_t*)0x7fff001fee4b = t591;
    *(uint8_t*)0x7fff001fee4a = t592;
    *(uint8_t*)0x7fff001fee49 = t593;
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
    *(uint8_t*)0x7fff001fee77 = t594;
    *(uint8_t*)0x7fff001fee76 = t595;
    *(uint8_t*)0x7fff001fee75 = t596;
    *(uint8_t*)0x7fff001fee74 = t597;
    *(uint8_t*)0x7fff001fee73 = t598;
    *(uint8_t*)0x7fff001fee72 = t599;
    *(uint8_t*)0x7fff001fee71 = t600;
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
    *(uint8_t*)0x7fff001fee97 = t601;
    *(uint8_t*)0x7fff001fee96 = t602;
    *(uint8_t*)0x7fff001fee95 = t603;
    *(uint8_t*)0x7fff001fee94 = t604;
    *(uint8_t*)0x7fff001fee93 = t605;
    *(uint8_t*)0x7fff001fee92 = t606;
    *(uint8_t*)0x7fff001fee91 = t607;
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
    *(uint8_t*)0x7fff001feecf = t608;
    *(uint8_t*)0x7fff001feece = t609;
    *(uint8_t*)0x7fff001feecd = t610;
    *(uint8_t*)0x7fff001feecc = t611;
    *(uint8_t*)0x7fff001feecb = t612;
    *(uint8_t*)0x7fff001feeca = t613;
    *(uint8_t*)0x7fff001feec9 = t614;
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
    *(uint8_t*)0x7fff001fee27 = t615;
    *(uint8_t*)0x7fff001fee26 = t616;
    *(uint8_t*)0x7fff001fee25 = t617;
    *(uint8_t*)0x7fff001fee24 = t618;
    *(uint8_t*)0x7fff001fee23 = t619;
    *(uint8_t*)0x7fff001fee22 = t620;
    *(uint8_t*)0x7fff001fee21 = t621;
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
    *(uint8_t*)0x7fff001fef2f = t622;
    *(uint8_t*)0x7fff001fef2e = t623;
    *(uint8_t*)0x7fff001fef2d = t624;
    *(uint8_t*)0x7fff001fef2c = t625;
    *(uint8_t*)0x7fff001fef2b = t626;
    *(uint8_t*)0x7fff001fef2a = t627;
    *(uint8_t*)0x7fff001fef29 = t628;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t629;
    *(uint8_t*)0x7fff001fef3e = t630;
    *(uint8_t*)0x7fff001fef3d = t631;
    *(uint8_t*)0x7fff001fef3c = t632;
    *(uint8_t*)0x7fff001fef3b = t633;
    *(uint8_t*)0x7fff001fef3a = t634;
    *(uint8_t*)0x7fff001fef39 = t635;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t636;
    *(uint8_t*)0x7fff001fef46 = t637;
    *(uint8_t*)0x7fff001fef45 = t638;
    *(uint8_t*)0x7fff001fef44 = t639;
    *(uint8_t*)0x7fff001fef43 = t640;
    *(uint8_t*)0x7fff001fef42 = t641;
    *(uint8_t*)0x7fff001fef41 = t642;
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
    *(uint8_t*)0x7fff001fef67 = t643;
    *(uint8_t*)0x7fff001fef66 = t644;
    *(uint8_t*)0x7fff001fef65 = t645;
    *(uint8_t*)0x7fff001fef64 = t646;
    *(uint8_t*)0x7fff001fef63 = t647;
    *(uint8_t*)0x7fff001fef62 = t648;
    *(uint8_t*)0x7fff001fef61 = t649;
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
    *(uint8_t*)0x7fff001fef97 = t650;
    *(uint8_t*)0x7fff001fef96 = t651;
    *(uint8_t*)0x7fff001fef95 = t652;
    *(uint8_t*)0x7fff001fef94 = t653;
    *(uint8_t*)0x7fff001fef93 = t654;
    *(uint8_t*)0x7fff001fef92 = t655;
    *(uint8_t*)0x7fff001fef91 = t656;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t657;
    *(uint8_t*)0x7fff001fef9e = t658;
    *(uint8_t*)0x7fff001fef9d = t659;
    *(uint8_t*)0x7fff001fef9c = t660;
    *(uint8_t*)0x7fff001fef9b = t661;
    *(uint8_t*)0x7fff001fef9a = t662;
    *(uint8_t*)0x7fff001fef99 = t663;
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
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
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

    // 0x1403b15f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14203e765: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14203e776: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400e47f4: push rbp
    *(uint8_t*)0x7fff001fee37 = t643;
    *(uint8_t*)0x7fff001fee36 = t644;
    *(uint8_t*)0x7fff001fee35 = t645;
    *(uint8_t*)0x7fff001fee34 = t646;
    *(uint8_t*)0x7fff001fee33 = t647;
    *(uint8_t*)0x7fff001fee32 = t648;
    *(uint8_t*)0x7fff001fee31 = t649;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400e481c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd3409d7ae0097fec;

    // 0x1400e482b: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2815;

    // 0x1400e4867: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2871;

    // 0x1400e4873: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t671;
    *(uint8_t*)0x7fff001fed86 = t672;
    *(uint8_t*)0x7fff001fed85 = t673;
    *(uint8_t*)0x7fff001fed84 = t674;
    *(uint8_t*)0x7fff001fed83 = t675;
    *(uint8_t*)0x7fff001fed82 = t676;
    *(uint8_t*)0x7fff001fed81 = t677;
    *(uint64_t*)0x7fff001fed80 = v2892;

    // 0x1400e48b5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x6bab7e4533f765d0;

    // 0x1400e48bc: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x1400e48ed: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x1575f5515c97f24;

    // 0x1400e48f0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1400e48f7: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3040;

    // 0x1400e4902: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3061;

    // 0x1400e490b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t678;
    *(uint8_t*)0x7fff001fee2e = t679;
    *(uint8_t*)0x7fff001fee2d = t680;
    *(uint8_t*)0x7fff001fee2c = t681;
    *(uint8_t*)0x7fff001fee2b = t682;
    *(uint8_t*)0x7fff001fee2a = t683;
    *(uint8_t*)0x7fff001fee29 = t684;
    *(uint64_t*)0x7fff001fee28 = v3074;

    // 0x1400e4914: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3087;

    // 0x1400e4925: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t685;
    *(uint8_t*)0x7fff001fedbe = t686;
    *(uint8_t*)0x7fff001fedbd = t687;
    *(uint8_t*)0x7fff001fedbc = t688;
    *(uint8_t*)0x7fff001fedbb = t689;
    *(uint8_t*)0x7fff001fedba = t690;
    *(uint8_t*)0x7fff001fedb9 = t691;
    *(uint64_t*)0x7fff001fedb8 = v3102;

    // 0x1400e4931: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t692;
    *(uint8_t*)0x7fff001fed7e = t693;
    *(uint8_t*)0x7fff001fed7d = t694;
    *(uint8_t*)0x7fff001fed7c = t695;
    *(uint8_t*)0x7fff001fed7b = t696;
    *(uint8_t*)0x7fff001fed7a = t697;
    *(uint8_t*)0x7fff001fed79 = t698;
    *(uint64_t*)0x7fff001fed78 = v3115;

    // 0x1400e4948: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t699;
    *(uint8_t*)0x7fff001fed8e = t700;
    *(uint8_t*)0x7fff001fed8d = t701;
    *(uint8_t*)0x7fff001fed8c = t702;
    *(uint8_t*)0x7fff001fed8b = t703;
    *(uint8_t*)0x7fff001fed8a = t704;
    *(uint8_t*)0x7fff001fed89 = t705;
    *(uint64_t*)0x7fff001fed88 = v3130;

    // 0x1400e4957: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t706;
    *(uint8_t*)0x7fff001fed76 = t707;
    *(uint8_t*)0x7fff001fed75 = t708;
    *(uint8_t*)0x7fff001fed74 = t709;
    *(uint8_t*)0x7fff001fed73 = t710;
    *(uint8_t*)0x7fff001fed72 = t711;
    *(uint8_t*)0x7fff001fed71 = t712;
    *(uint64_t*)0x7fff001fed70 = v3143;

    // 0x1400e4962: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3156;

    // 0x1400e496a: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3169;

    // 0x1400e4974: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1400e49b9: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2813;

    // 0x1400e49ce: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1400e49d8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3128;

    // 0x1400e4a94: cmp rbx, r14
    *(bytes<0>*)<sym> = v3374;

    // 0x1400e4a9b: cmp r9, r14
    *(bytes<0>*)<sym> = v3405;

    // 0x1400e4ac0: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4ac9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4add: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v3669;

    // 0x1400e4c13: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t713;
    *(uint8_t*)0x7fff001fedae = t714;
    *(uint8_t*)0x7fff001fedad = t715;
    *(uint8_t*)0x7fff001fedac = t716;
    *(uint8_t*)0x7fff001fedab = t717;
    *(uint8_t*)0x7fff001fedaa = t718;
    *(uint8_t*)0x7fff001feda9 = t719;
    *(uint64_t*)0x7fff001feda8 = v4026;

    // 0x1400e4c66: cmp r9, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x1400e4c71: and ecx, esi
    *(bytes<0>*)<sym> = t721;

    // 0x1400e4c76: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t722;
    *(uint8_t*)0x7fff001fede6 = t723;
    *(uint8_t*)0x7fff001fede5 = t724;
    *(uint8_t*)0x7fff001fede4 = t725;
    *(uint8_t*)0x7fff001fede3 = t726;
    *(uint8_t*)0x7fff001fede2 = t727;
    *(uint8_t*)0x7fff001fede1 = t728;
    *(uint64_t*)0x7fff001fede0 = v4141;

    // 0x1400e4d2f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4356;

    // 0x1400e4d79: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fed67 = 0x49;
    *(uint8_t*)0x7fff001fed66 = 0x42;
    *(uint8_t*)0x7fff001fed65 = 0xc9;
    *(uint8_t*)0x7fff001fed64 = 0xeb;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0xaf;
    *(uint8_t*)0x7fff001fed61 = 0x30;
    *(uint64_t*)0x7fff001fed60 = v3782;

    // 0x1400e4d97: cmp r9, rax
    *(bytes<0>*)<sym> = t729;

    // 0x1400e4da2: movzx eax, dil
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x1400e4da6: and ecx, eax
    *(bytes<0>*)<sym> = t732;

    // 0x1400e4dab: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t733;
    *(uint8_t*)0x7fff001fedb6 = t734;
    *(uint8_t*)0x7fff001fedb5 = t735;
    *(uint8_t*)0x7fff001fedb4 = t736;
    *(uint8_t*)0x7fff001fedb3 = t737;
    *(uint8_t*)0x7fff001fedb2 = t738;
    *(uint8_t*)0x7fff001fedb1 = t739;
    *(uint64_t*)0x7fff001fedb0 = v4496;

    // 0x1400e4ebe: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4822;

    // 0x1400e4f0b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x24ed527af693ee05;

    // 0x1400e4f44: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4976;

    // 0x1400e5071: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5336;

    // 0x1400e50dc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5371;

    // 0x1400e5125: and r9d, 0xf5857
    *(bytes<0>*)<sym> = t740;

    // 0x1400e512c: cmp rdi, rdx
    *(bytes<0>*)<sym> = t741;

    // 0x1400e512f: adc esi, 0
    *(bytes<0>*)<sym> = t742;

    // 0x1400e5135: cmp rdi, rcx
    *(bytes<0>*)<sym> = t743;

    // 0x1400e5138: sbb esi, r9d
    *(bytes<0>*)<sym> = t744;

    // 0x1400e513b: add esi, 0x27ac2b
    *(bytes<0>*)<sym> = t745;

    // 0x1400e516b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t746;
    *(uint8_t*)0x7fff001fee2e = t747;
    *(uint8_t*)0x7fff001fee2d = t748;
    *(uint8_t*)0x7fff001fee2c = t749;
    *(uint8_t*)0x7fff001fee2b = t750;
    *(uint8_t*)0x7fff001fee2a = t751;
    *(uint8_t*)0x7fff001fee29 = t752;
    *(uint64_t*)0x7fff001fee28 = v5670;

    // 0x1400e51ee: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t753;
    *(uint8_t*)0x7fff001fee0e = t754;
    *(uint8_t*)0x7fff001fee0d = t755;
    *(uint8_t*)0x7fff001fee0c = t756;
    *(uint8_t*)0x7fff001fee0b = t757;
    *(uint8_t*)0x7fff001fee0a = t758;
    *(uint8_t*)0x7fff001fee09 = t759;
    *(uint64_t*)0x7fff001fee08 = v5870;

    // 0x1400e51f9: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t753;
    *(uint8_t*)0x7fff001fee46 = t754;
    *(uint8_t*)0x7fff001fee45 = t755;
    *(uint8_t*)0x7fff001fee44 = t756;
    *(uint8_t*)0x7fff001fee43 = t757;
    *(uint8_t*)0x7fff001fee42 = t758;
    *(uint8_t*)0x7fff001fee41 = t759;
    *(uint64_t*)0x7fff001fee40 = v5870;

    // 0x1400e51fd: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t760;
    *(uint8_t*)0x7fff001fee4e = t761;
    *(uint8_t*)0x7fff001fee4d = t762;
    *(uint8_t*)0x7fff001fee4c = t763;
    *(uint8_t*)0x7fff001fee4b = t764;
    *(uint8_t*)0x7fff001fee4a = t765;
    *(uint8_t*)0x7fff001fee49 = t766;
    *(uint64_t*)0x7fff001fee48 = v5858;

    // 0x1400e524d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t767;
    *(uint8_t*)0x7fff001fee76 = t768;
    *(uint8_t*)0x7fff001fee75 = t769;
    *(uint8_t*)0x7fff001fee74 = t770;
    *(uint8_t*)0x7fff001fee73 = t771;
    *(uint8_t*)0x7fff001fee72 = t772;
    *(uint8_t*)0x7fff001fee71 = t773;
    *(uint64_t*)0x7fff001fee70 = v5995;

    // 0x1400e5255: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t774;
    *(uint8_t*)0x7fff001feece = t775;
    *(uint8_t*)0x7fff001feecd = t776;
    *(uint8_t*)0x7fff001feecc = t777;
    *(uint8_t*)0x7fff001feecb = t778;
    *(uint8_t*)0x7fff001feeca = t779;
    *(uint8_t*)0x7fff001feec9 = t780;
    *(uint64_t*)0x7fff001feec8 = v6014;

    // 0x1400e5295: or ecx, r10d
    *(bytes<0>*)<sym> = t781;

    // 0x1400e5298: cmp rdi, r9
    *(bytes<0>*)<sym> = v6069;

    // 0x1400e529b: adc esi, r10d
    *(bytes<0>*)<sym> = t782;

    // 0x1400e52a1: cmp rdi, rax
    *(bytes<0>*)<sym> = v6069;

    // 0x1400e52a4: sbb esi, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x1400e52be: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t784;
    *(uint8_t*)0x7fff001fef2e = t785;
    *(uint8_t*)0x7fff001fef2d = t786;
    *(uint8_t*)0x7fff001fef2c = t787;
    *(uint8_t*)0x7fff001fef2b = t788;
    *(uint8_t*)0x7fff001fef2a = t789;
    *(uint8_t*)0x7fff001fef29 = t790;
    *(uint64_t*)0x7fff001fef28 = v6170;

    // 0x1400e5327: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t791;
    *(uint8_t*)0x7fff001fef36 = t792;
    *(uint8_t*)0x7fff001fef35 = t793;
    *(uint8_t*)0x7fff001fef34 = t794;
    *(uint8_t*)0x7fff001fef33 = t795;
    *(uint8_t*)0x7fff001fef32 = t796;
    *(uint8_t*)0x7fff001fef31 = t797;
    *(uint64_t*)0x7fff001fef30 = v6301;

    // 0x1400e5358: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t798;
    *(uint8_t*)0x7fff001fefb6 = t799;
    *(uint8_t*)0x7fff001fefb5 = t800;
    *(uint8_t*)0x7fff001fefb4 = t801;
    *(uint8_t*)0x7fff001fefb3 = t802;
    *(uint8_t*)0x7fff001fefb2 = t803;
    *(uint8_t*)0x7fff001fefb1 = t804;
    *(uint64_t*)0x7fff001fefb0 = v6366;

    // 0x1400e5393: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t805;
    *(uint8_t*)0x7fff001fefde = t806;
    *(uint8_t*)0x7fff001fefdd = t807;
    *(uint8_t*)0x7fff001fefdc = t808;
    *(uint8_t*)0x7fff001fefdb = t809;
    *(uint8_t*)0x7fff001fefda = t810;
    *(uint8_t*)0x7fff001fefd9 = t811;
    *(uint64_t*)0x7fff001fefd8 = v6423;

    // 0x1400e47f4: push rbp
    *(uint8_t*)0x7fff001fee37 = t812;
    *(uint8_t*)0x7fff001fee36 = t813;
    *(uint8_t*)0x7fff001fee35 = t814;
    *(uint8_t*)0x7fff001fee34 = t815;
    *(uint8_t*)0x7fff001fee33 = t816;
    *(uint8_t*)0x7fff001fee32 = t817;
    *(uint8_t*)0x7fff001fee31 = t818;
    *(uint64_t*)0x7fff001fee30 = v6650;

    // 0x1400e481c: cmp r8, rax
    *(bytes<0>*)<sym> = t819;

    // 0x1400e482b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v6700;

    // 0x1400e4867: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6756;

    // 0x1400e4873: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t820;
    *(uint8_t*)0x7fff001fed86 = t821;
    *(uint8_t*)0x7fff001fed85 = t822;
    *(uint8_t*)0x7fff001fed84 = t823;
    *(uint8_t*)0x7fff001fed83 = t824;
    *(uint8_t*)0x7fff001fed82 = t825;
    *(uint8_t*)0x7fff001fed81 = t826;
    *(uint64_t*)0x7fff001fed80 = v6777;

    // 0x1400e48b5: cmp r8, rdi
    *(bytes<0>*)<sym> = t827;

    // 0x1400e48bc: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6853;

    // 0x1400e48ed: cmp r8, rdi
    *(bytes<0>*)<sym> = t828;

    // 0x1400e48f0: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t829;
    *(uint8_t*)0x7fff001fee06 = t830;
    *(uint8_t*)0x7fff001fee05 = t831;
    *(uint8_t*)0x7fff001fee04 = t832;
    *(uint8_t*)0x7fff001fee03 = t833;
    *(uint8_t*)0x7fff001fee02 = t834;
    *(uint8_t*)0x7fff001fee01 = t835;
    *(uint64_t*)0x7fff001fee00 = v6679;

    // 0x1400e48f7: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6925;

    // 0x1400e4902: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t836;
    *(uint8_t*)0x7fff001fedce = t837;
    *(uint8_t*)0x7fff001fedcd = t838;
    *(uint8_t*)0x7fff001fedcc = t839;
    *(uint8_t*)0x7fff001fedcb = t840;
    *(uint8_t*)0x7fff001fedca = t841;
    *(uint8_t*)0x7fff001fedc9 = t842;
    *(uint64_t*)0x7fff001fedc8 = v6946;

    // 0x1400e490b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t843;
    *(uint8_t*)0x7fff001fee2e = t844;
    *(uint8_t*)0x7fff001fee2d = t845;
    *(uint8_t*)0x7fff001fee2c = t846;
    *(uint8_t*)0x7fff001fee2b = t847;
    *(uint8_t*)0x7fff001fee2a = t848;
    *(uint8_t*)0x7fff001fee29 = t849;
    *(uint64_t*)0x7fff001fee28 = v6959;

    // 0x1400e4914: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v6972;

    // 0x1400e4925: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t850;
    *(uint8_t*)0x7fff001fedbe = t851;
    *(uint8_t*)0x7fff001fedbd = t852;
    *(uint8_t*)0x7fff001fedbc = t853;
    *(uint8_t*)0x7fff001fedbb = t854;
    *(uint8_t*)0x7fff001fedba = t855;
    *(uint8_t*)0x7fff001fedb9 = t856;
    *(uint64_t*)0x7fff001fedb8 = v6987;

    // 0x1400e4931: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t857;
    *(uint8_t*)0x7fff001fed7e = t858;
    *(uint8_t*)0x7fff001fed7d = t859;
    *(uint8_t*)0x7fff001fed7c = t860;
    *(uint8_t*)0x7fff001fed7b = t861;
    *(uint8_t*)0x7fff001fed7a = t862;
    *(uint8_t*)0x7fff001fed79 = t863;
    *(uint64_t*)0x7fff001fed78 = v7000;

    // 0x1400e4948: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t864;
    *(uint8_t*)0x7fff001fed8e = t865;
    *(uint8_t*)0x7fff001fed8d = t866;
    *(uint8_t*)0x7fff001fed8c = t867;
    *(uint8_t*)0x7fff001fed8b = t868;
    *(uint8_t*)0x7fff001fed8a = t869;
    *(uint8_t*)0x7fff001fed89 = t870;
    *(uint64_t*)0x7fff001fed88 = v7015;

    // 0x1400e4957: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t871;
    *(uint8_t*)0x7fff001fed76 = t872;
    *(uint8_t*)0x7fff001fed75 = t873;
    *(uint8_t*)0x7fff001fed74 = t874;
    *(uint8_t*)0x7fff001fed73 = t875;
    *(uint8_t*)0x7fff001fed72 = t876;
    *(uint8_t*)0x7fff001fed71 = t877;
    *(uint64_t*)0x7fff001fed70 = v7028;

    // 0x1400e4962: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7041;

    // 0x1400e496a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7054;

    // 0x1400e4974: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v6677;

    // 0x1400e49b9: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v6698;

    // 0x1400e49ce: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v5889;

    // 0x1400e49d8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t878;
    *(uint8_t*)0x7fff001fedf6 = t879;
    *(uint8_t*)0x7fff001fedf5 = t880;
    *(uint8_t*)0x7fff001fedf4 = t881;
    *(uint8_t*)0x7fff001fedf3 = t882;
    *(uint8_t*)0x7fff001fedf2 = t883;
    *(uint8_t*)0x7fff001fedf1 = t884;
    *(uint64_t*)0x7fff001fedf0 = v7013;

    // 0x1400e4a42: imul ecx, r10d, 0x29c
    *(bytes<0>*)<sym> = t885;

    // 0x1400e4a49: imul r10d, r12d, 0x120cd1d
    *(bytes<0>*)<sym> = t886;

    // 0x1400e4a50: add r10d, ecx
    *(bytes<0>*)<sym> = t887;

    // 0x1400e4a57: add edx, r10d
    *(bytes<0>*)<sym> = t888;

    // 0x1400e4a62: imul ecx, r8d, 0xb8fe1d
    *(bytes<0>*)<sym> = t889;

    // 0x1400e4a69: add ecx, esi
    *(bytes<0>*)<sym> = t890;

    // 0x1400e4a6b: add ecx, edx
    *(bytes<0>*)<sym> = t891;

    // 0x1400e4a94: cmp rbx, r14
    *(bytes<0>*)<sym> = t892;

    // 0x1400e4a9b: cmp r9, r14
    *(bytes<0>*)<sym> = t893;

    // 0x1400e4a9e: adc esi, ecx
    *(bytes<0>*)<sym> = t894;

    // 0x1400e4aa6: shl esi, 0xf
    *(bytes<0>*)<sym> = t895;

    // 0x1400e4aa9: or r9d, esi
    *(bytes<0>*)<sym> = t896;

    // 0x1400e4aac: shl ecx, 0xe
    *(bytes<0>*)<sym> = t897;

    // 0x1400e4aaf: and r9d, 0x24a164f
    *(bytes<0>*)<sym> = t898;

    // 0x1400e4ac0: cmp rdi, rsi
    *(bytes<0>*)<sym> = t899;

    // 0x1400e4ac3: adc r12d, ecx
    *(bytes<0>*)<sym> = t900;

    // 0x1400e4ac9: cmp rdi, rax
    *(bytes<0>*)<sym> = t901;

    // 0x1400e4acc: sbb r12d, r9d
    *(bytes<0>*)<sym> = t902;

    // 0x1400e4acf: add r12d, 0x1250b27
    *(bytes<0>*)<sym> = t903;

    // 0x1400e4add: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t904;
    *(uint8_t*)0x7fff001feda6 = t905;
    *(uint8_t*)0x7fff001feda5 = t906;
    *(uint8_t*)0x7fff001feda4 = t907;
    *(uint8_t*)0x7fff001feda3 = t908;
    *(uint8_t*)0x7fff001feda2 = t909;
    *(uint8_t*)0x7fff001feda1 = t910;
    *(uint64_t*)0x7fff001feda0 = v7569;

    // 0x1400e4c13: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t911;
    *(uint8_t*)0x7fff001fedae = t912;
    *(uint8_t*)0x7fff001fedad = t913;
    *(uint8_t*)0x7fff001fedac = t914;
    *(uint8_t*)0x7fff001fedab = t915;
    *(uint8_t*)0x7fff001fedaa = t916;
    *(uint8_t*)0x7fff001feda9 = t917;
    *(uint64_t*)0x7fff001feda8 = v7926;

    // 0x1400e4c66: cmp r9, rcx
    *(bytes<0>*)<sym> = t918;

    // 0x1400e4c71: and ecx, esi
    *(bytes<0>*)<sym> = t919;

    // 0x1400e4c76: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t920;
    *(uint8_t*)0x7fff001fede6 = t921;
    *(uint8_t*)0x7fff001fede5 = t922;
    *(uint8_t*)0x7fff001fede4 = t923;
    *(uint8_t*)0x7fff001fede3 = t924;
    *(uint8_t*)0x7fff001fede2 = t925;
    *(uint8_t*)0x7fff001fede1 = t926;
    *(uint64_t*)0x7fff001fede0 = v8041;

    // 0x1400e4d26: mov r8d, r12d
    *(bytes<0>*)<sym> = t927;

    // 0x1400e4d2c: and r8d, r10d
    *(bytes<0>*)<sym> = t928;

    // 0x1400e4d2f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t929;
    *(uint8_t*)0x7fff001fedee = t930;
    *(uint8_t*)0x7fff001feded = t931;
    *(uint8_t*)0x7fff001fedec = t932;
    *(uint8_t*)0x7fff001fedeb = t933;
    *(uint8_t*)0x7fff001fedea = t934;
    *(uint8_t*)0x7fff001fede9 = t935;
    *(uint64_t*)0x7fff001fede8 = v8258;

    // 0x1400e4d79: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = t936;
    *(uint8_t*)0x7fff001ff00e = t937;
    *(uint8_t*)0x7fff001ff00d = t938;
    *(uint8_t*)0x7fff001ff00c = t939;
    *(uint8_t*)0x7fff001ff00b = t940;
    *(uint8_t*)0x7fff001ff00a = t941;
    *(uint8_t*)0x7fff001ff009 = t942;
    *(uint64_t*)0x7fff001ff008 = v7682;

    // 0x1400e4d97: cmp r9, rax
    *(bytes<0>*)<sym> = t943;

    // 0x1400e4da2: movzx eax, dil
    *(bytes<0>*)<sym> = t944;
    *(bytes<0>*)<sym> = t945;

    // 0x1400e4da6: and ecx, eax
    *(bytes<0>*)<sym> = t946;

    // 0x1400e4dab: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t947;
    *(uint8_t*)0x7fff001fedb6 = t948;
    *(uint8_t*)0x7fff001fedb5 = t949;
    *(uint8_t*)0x7fff001fedb4 = t950;
    *(uint8_t*)0x7fff001fedb3 = t951;
    *(uint8_t*)0x7fff001fedb2 = t952;
    *(uint8_t*)0x7fff001fedb1 = t953;
    *(uint64_t*)0x7fff001fedb0 = v8398;

    // 0x1400e4ea3: mov ebx, r12d
    *(bytes<0>*)<sym> = t927;

    // 0x1400e4eba: movzx r8d, bl
    *(bytes<0>*)<sym> = t954;
    *(bytes<0>*)<sym> = t955;

    // 0x1400e4ebe: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t956;
    *(uint8_t*)0x7fff001fee1e = t957;
    *(uint8_t*)0x7fff001fee1d = t958;
    *(uint8_t*)0x7fff001fee1c = t959;
    *(uint8_t*)0x7fff001fee1b = t960;
    *(uint8_t*)0x7fff001fee1a = t961;
    *(uint8_t*)0x7fff001fee19 = t962;
    *(uint64_t*)0x7fff001fee18 = v8727;

    // 0x1400e4f0b: cmp r10, rcx
    *(bytes<0>*)<sym> = t963;

    // 0x1400e4f3a: movzx ecx, r8b
    *(bytes<0>*)<sym> = t964;
    *(bytes<0>*)<sym> = t965;

    // 0x1400e4f3e: and r11d, ecx
    *(bytes<0>*)<sym> = t966;

    // 0x1400e4f44: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t967;
    *(uint8_t*)0x7fff001fedfe = t968;
    *(uint8_t*)0x7fff001fedfd = t969;
    *(uint8_t*)0x7fff001fedfc = t970;
    *(uint8_t*)0x7fff001fedfb = t971;
    *(uint8_t*)0x7fff001fedfa = t972;
    *(uint8_t*)0x7fff001fedf9 = t973;
    *(uint64_t*)0x7fff001fedf8 = v8884;

    // 0x1400e5054: mov ebx, esi
    *(bytes<0>*)<sym> = t974;

    // 0x1400e506d: movzx r10d, bl
    *(bytes<0>*)<sym> = t975;
    *(bytes<0>*)<sym> = t976;

    // 0x1400e5071: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t977;
    *(uint8_t*)0x7fff001fee26 = t978;
    *(uint8_t*)0x7fff001fee25 = t979;
    *(uint8_t*)0x7fff001fee24 = t980;
    *(uint8_t*)0x7fff001fee23 = t981;
    *(uint8_t*)0x7fff001fee22 = t982;
    *(uint8_t*)0x7fff001fee21 = t983;
    *(uint64_t*)0x7fff001fee20 = v9247;

    // 0x1400e50dc: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9282;

    // 0x1400e5125: and r9d, 0xf5857
    *(bytes<0>*)<sym> = t984;

    // 0x1400e512c: cmp rdi, rdx
    *(bytes<0>*)<sym> = t985;

    // 0x1400e512f: adc esi, 0
    *(bytes<0>*)<sym> = t986;

    // 0x1400e5135: cmp rdi, rcx
    *(bytes<0>*)<sym> = t987;

    // 0x1400e5138: sbb esi, r9d
    *(bytes<0>*)<sym> = t988;

    // 0x1400e513b: add esi, 0x27ac2b
    *(bytes<0>*)<sym> = t989;

    // 0x1400e516b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t990;
    *(uint8_t*)0x7fff001fee2e = t991;
    *(uint8_t*)0x7fff001fee2d = t992;
    *(uint8_t*)0x7fff001fee2c = t993;
    *(uint8_t*)0x7fff001fee2b = t994;
    *(uint8_t*)0x7fff001fee2a = t995;
    *(uint8_t*)0x7fff001fee29 = t996;
    *(uint64_t*)0x7fff001fee28 = v9581;

    // 0x1400e51ad: mov ecx, ebx
    *(bytes<0>*)<sym> = t997;

    // 0x1400e51ee: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t998;
    *(uint8_t*)0x7fff001fee0e = t999;
    *(uint8_t*)0x7fff001fee0d = t1000;
    *(uint8_t*)0x7fff001fee0c = t1001;
    *(uint8_t*)0x7fff001fee0b = t1002;
    *(uint8_t*)0x7fff001fee0a = t1003;
    *(uint8_t*)0x7fff001fee09 = t1004;
    *(uint64_t*)0x7fff001fee08 = v9782;

    // 0x1400e51f9: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t998;
    *(uint8_t*)0x7fff001fee46 = t999;
    *(uint8_t*)0x7fff001fee45 = t1000;
    *(uint8_t*)0x7fff001fee44 = t1001;
    *(uint8_t*)0x7fff001fee43 = t1002;
    *(uint8_t*)0x7fff001fee42 = t1003;
    *(uint8_t*)0x7fff001fee41 = t1004;
    *(uint64_t*)0x7fff001fee40 = v9782;

    // 0x1400e51fd: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t1005;
    *(uint8_t*)0x7fff001fee4e = t1006;
    *(uint8_t*)0x7fff001fee4d = t1007;
    *(uint8_t*)0x7fff001fee4c = t1008;
    *(uint8_t*)0x7fff001fee4b = t1009;
    *(uint8_t*)0x7fff001fee4a = t1010;
    *(uint8_t*)0x7fff001fee49 = t1011;
    *(uint64_t*)0x7fff001fee48 = v9770;

    // 0x1400e524d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1012;
    *(uint8_t*)0x7fff001fee76 = t1013;
    *(uint8_t*)0x7fff001fee75 = t1014;
    *(uint8_t*)0x7fff001fee74 = t1015;
    *(uint8_t*)0x7fff001fee73 = t1016;
    *(uint8_t*)0x7fff001fee72 = t1017;
    *(uint8_t*)0x7fff001fee71 = t1018;
    *(uint64_t*)0x7fff001fee70 = v9907;

    // 0x1400e5255: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t1019;
    *(uint8_t*)0x7fff001feece = t1020;
    *(uint8_t*)0x7fff001feecd = t1021;
    *(uint8_t*)0x7fff001feecc = t1022;
    *(uint8_t*)0x7fff001feecb = t1023;
    *(uint8_t*)0x7fff001feeca = t1024;
    *(uint8_t*)0x7fff001feec9 = t1025;
    *(uint64_t*)0x7fff001feec8 = v9926;

    // 0x1400e5295: or ecx, r10d
    *(bytes<0>*)<sym> = t1026;

    // 0x1400e5298: cmp rdi, r9
    *(bytes<0>*)<sym> = v9981;

    // 0x1400e529b: adc esi, r10d
    *(bytes<0>*)<sym> = t1027;

    // 0x1400e52a1: cmp rdi, rax
    *(bytes<0>*)<sym> = v9981;

    // 0x1400e52a4: sbb esi, ecx
    *(bytes<0>*)<sym> = t1028;

    // 0x1400e52be: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1029;
    *(uint8_t*)0x7fff001fef2e = t1030;
    *(uint8_t*)0x7fff001fef2d = t1031;
    *(uint8_t*)0x7fff001fef2c = t1032;
    *(uint8_t*)0x7fff001fef2b = t1033;
    *(uint8_t*)0x7fff001fef2a = t1034;
    *(uint8_t*)0x7fff001fef29 = t1035;
    *(uint64_t*)0x7fff001fef28 = v10082;

    // 0x1400e5327: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1036;
    *(uint8_t*)0x7fff001fef36 = t1037;
    *(uint8_t*)0x7fff001fef35 = t1038;
    *(uint8_t*)0x7fff001fef34 = t1039;
    *(uint8_t*)0x7fff001fef33 = t1040;
    *(uint8_t*)0x7fff001fef32 = t1041;
    *(uint8_t*)0x7fff001fef31 = t1042;
    *(uint64_t*)0x7fff001fef30 = v10213;

    // 0x1400e5358: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1043;
    *(uint8_t*)0x7fff001fefb6 = t1044;
    *(uint8_t*)0x7fff001fefb5 = t1045;
    *(uint8_t*)0x7fff001fefb4 = t1046;
    *(uint8_t*)0x7fff001fefb3 = t1047;
    *(uint8_t*)0x7fff001fefb2 = t1048;
    *(uint8_t*)0x7fff001fefb1 = t1049;
    *(uint64_t*)0x7fff001fefb0 = v10278;

    // 0x1400e5393: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1050;
    *(uint8_t*)0x7fff001fefde = t1051;
    *(uint8_t*)0x7fff001fefdd = t1052;
    *(uint8_t*)0x7fff001fefdc = t1053;
    *(uint8_t*)0x7fff001fefdb = t1054;
    *(uint8_t*)0x7fff001fefda = t1055;
    *(uint8_t*)0x7fff001fefd9 = t1056;
    *(uint64_t*)0x7fff001fefd8 = v10335;

    // 0x14045d716: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x14045d71b;

    // 0x14045d723: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x14045d727;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1057;
    *(uint8_t*)0x7fff001feff6 = t1058;
    *(uint8_t*)0x7fff001feff5 = t1059;
    *(uint8_t*)0x7fff001feff4 = t1060;
    *(uint8_t*)0x7fff001feff3 = t1061;
    *(uint8_t*)0x7fff001feff2 = t1062;
    *(uint8_t*)0x7fff001feff1 = t1063;
    *(uint64_t*)0x7fff001feff0 = v10592;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1064;
    *(uint8_t*)0x7fff001fefee = t1065;
    *(uint8_t*)0x7fff001fefed = t1066;
    *(uint8_t*)0x7fff001fefec = t1067;
    *(uint8_t*)0x7fff001fefeb = t1068;
    *(uint8_t*)0x7fff001fefea = t1069;
    *(uint8_t*)0x7fff001fefe9 = t1070;
    *(uint64_t*)0x7fff001fefe8 = v10600;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1071;
    *(uint8_t*)0x7fff001fefe6 = t1072;
    *(uint8_t*)0x7fff001fefe5 = t1073;
    *(uint8_t*)0x7fff001fefe4 = t1074;
    *(uint8_t*)0x7fff001fefe3 = t1075;
    *(uint8_t*)0x7fff001fefe2 = t1076;
    *(uint8_t*)0x7fff001fefe1 = t1077;
    *(uint64_t*)0x7fff001fefe0 = v10632;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1078;
    *(uint8_t*)0x7fff001fefde = t1079;
    *(uint8_t*)0x7fff001fefdd = t1080;
    *(uint8_t*)0x7fff001fefdc = t1081;
    *(uint8_t*)0x7fff001fefdb = t1082;
    *(uint8_t*)0x7fff001fefda = t1083;
    *(uint8_t*)0x7fff001fefd9 = t1084;
    *(uint64_t*)0x7fff001fefd8 = v10630;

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
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;
```
