# Devirtualized pseudocode — chain driver_1403975d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403975d8` |
| seed | `0xa843cf9d0c505910` |
| insns_emulated | `3554` |
| expected_insns | `1130` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9b2435154ac06bd8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1056 |
| raw mem_writes | 6079 |
| stmts after lifting | 2495 |
| constant-only writes before fold | 1251 |
| constant-only writes after fold  | 1251 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 681 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x9b2435154ac05964
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9b2435154ac06bda
```

## CSE common sub-expressions

```
    t1 = (v3606 ^ v3604)
    t2 = (v3610 * v3604)
    t3 = (v3621 >> 0x3c)
    t4 = (v3630 >> 0x20)
    t5 = (v3632 >> (zext<64>(extract<7:0>(v3623)) & 0x3f))
    t6 = (v3639 ^ v3617)
    t7 = (v3655 ^ v3653)
    t8 = (v3657 * v3653)
    t9 = (v3668 >> 0x3c)
   t10 = (v3677 >> 0x20)
   t11 = (v3679 >> (zext<64>(extract<7:0>(v3670)) & 0x3f))
   t12 = (v3646 * v3604)
   t13 = (v3686 ^ v3664)
   t14 = (v3697 * v3653)
   t15 = (v3693 ^ v3704)
   t16 = concat(extract<63:8>(v3664), ((v3752 == 1) ? 0x1 : 0x0))
   t17 = (v3773 ^ v3760)
   t18 = (v3775 * v3760)
   t19 = (v3786 >> 0x3c)
   t20 = (v3795 >> 0x20)
   t21 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t22 = (v3804 ^ v3782)
   t23 = (v3811 * v3760)
   t24 = (v3818 ^ v3704)
   t25 = concat(extract<63:8>(v2403), ((v3848 == 1) ? 0x1 : 0x0))
   t26 = (v3858 ^ v3856)
   t27 = (v3860 * v3856)
   t28 = (v3871 >> 0x3c)
   t29 = (v3880 >> 0x20)
   t30 = (v3882 >> (zext<64>(extract<7:0>(v3873)) & 0x3f))
   t31 = (v3889 ^ v3867)
   t32 = (v3896 * v3856)
   t33 = (v3903 ^ v3704)
   t34 = concat(extract<63:8>(v3608), ((v3922 == 1) ? 0x1 : 0x0))
   t35 = concat(extract<63:8>(v2403), (((v3848 == 1) ? 0x1 : 0x0) & ((v3922 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v2403), ((((v3848 == 1) ? 0x1 : 0x0) & ((v3922 == 1) ? 0x1 : 0x0)) & ((v3752 == 1) ? 0x1 : 0x0)))
   t37 = zext<?>(v4044)
   t38 = zext<?>(v4047)
   t39 = zext<?>(v4057)
   t40 = (v4072 * v4065)
   t41 = (v4080 * v4078)
   t42 = extract<127:64>((zext<?>(v4080) * 0xd1e095dba890a01a))
   t43 = (v4089 + v4074)
   t44 = (v4101 * v4099)
   t45 = extract<127:64>((zext<?>(v4101) * 0xe79942e4817c3824))
   t46 = (v4112 * v4065)
   t47 = (v4110 + v4114)
   t48 = (v4126 * v4065)
   t49 = (v4134 * v4132)
   t50 = extract<127:64>((zext<?>(v4134) * 0xae80f701fbfae82e))
   t51 = (v4137 + v4128)
   t52 = (v4141 + v4151)
   t53 = ((v4172 + v4143) + zext<?>(v4155))
   t54 = (v4193 + v4108)
   t55 = ((v4214 + v4118) + zext<?>(v4197))
   t56 = (v4235 + v4087)
   t57 = ((v4258 + v4091) + zext<?>(v4239))
   t58 = zext<?>(v4772)
   t59 = (v5319 * v4370)
   t60 = (v5327 ^ v5325)
   t61 = (v5331 * v5325)
   t62 = (v5342 >> 0x3c)
   t63 = (v5351 >> 0x20)
   t64 = (v5353 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
   t65 = (v5369 ^ v5367)
   t66 = (v5371 * v5367)
   t67 = (v5382 >> 0x3c)
   t68 = (v5391 >> 0x20)
   t69 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
   t70 = (v5360 ^ v5338)
   t71 = (v5407 * v5325)
   t72 = (v5400 ^ v5378)
   t73 = (v5418 * v5367)
   t74 = (v5431 ^ v5429)
   t75 = (v5433 * v5429)
   t76 = (v5444 >> 0x3c)
   t77 = (v5453 >> 0x20)
   t78 = (v5455 >> (zext<64>(extract<7:0>(v5446)) & 0x3f))
   t79 = (v5462 ^ v5440)
   t80 = (v5469 * v5429)
   t81 = (v5476 ^ v5425)
   t82 = (v5489 ^ v5487)
   t83 = (v5502 * v5487)
   t84 = (v5513 >> 0x3c)
   t85 = (v5522 >> 0x20)
   t86 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t87 = (v5538 ^ v5480)
   t88 = (v5531 ^ v5509)
   t89 = (v5547 * v5487)
   t90 = (v5554 ^ v5425)
   t91 = (v5565 ^ v5558)
   t92 = (v5414 ^ v5425)
   t93 = (v5592 + v5574)
   t94 = (v5567 | v5540)
   t95 = concat(0x0, ((v5614 == 1) ? 0x1 : 0x0))
   t96 = (v5620 ^ v5618)
   t97 = (v5622 * v5618)
   t98 = (v5633 >> 0x3c)
   t99 = (v5642 >> 0x20)
  t100 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t101 = (v5651 ^ v5629)
  t102 = (v5658 * v5618)
  t103 = (v5665 ^ v5425)
  t104 = concat(0x0, ((v5684 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v5690)
  t106 = (v5594 * v5698)
  t107 = (v5806 - v5782)
  t108 = (v5816 + v5782)
  t109 = (v5769 - v5820)
  t110 = (v5836 + v5828)
  t111 = (v5848 ^ v5846)
  t112 = (v5850 * v5846)
  t113 = (v5861 >> 0x3c)
  t114 = (v5870 >> 0x20)
  t115 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
  t116 = (v5879 ^ v5857)
  t117 = (v5900 * v5846)
  t118 = (v5907 ^ v3704)
  t119 = concat(extract<63:8>(v5863), ((v3848 == 1) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v5863), (((v3848 == 1) ? 0x1 : 0x0) & ((v3752 == 1) ? 0x1 : 0x0)))
  t121 = concat(extract<63:8>(v5863), ((((v3848 == 1) ? 0x1 : 0x0) & ((v3752 == 1) ? 0x1 : 0x0)) & ((v3922 == 1) ? 0x1 : 0x0)))
  t122 = zext<?>(v5935)
  t123 = zext<?>(v5938)
  t124 = (v5968 - v5892)
  t125 = (v5911 - v5892)
  t126 = (v5995 - v5991)
  t127 = (v6011 + v6003)
  t128 = (v6013 * v5946)
  t129 = (v5991 + v6090)
  t130 = (v6094 + v5892)
  t131 = (v6104 - v5892)
  t132 = (v6106 - v5991)
  t133 = (v6114 - v6090)
  t134 = (v6157 - v6096)
  t135 = (v6192 + v6184)
  t136 = (v6096 + v4279)
  t137 = (v6218 + v6210)
  t138 = zext<?>(v6253)
  t139 = zext<?>(v6256)
  t140 = zext<?>(v6264)
  t141 = zext<?>(v6275)
  t142 = zext<?>(v6280)
  t143 = zext<?>(v6288)
  t144 = zext<?>(v6297)
  t145 = zext<?>(v6300)
  t146 = zext<?>(v6309)
  t147 = (v6317 >> 0x1c)
  t148 = (v6326 >> 0x1b)
  t149 = zext<?>(v6337)
  t150 = concat(0x0, ((v6354 == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, (((~(v6371) & ~(v6375)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6379)
  t153 = zext<?>(v6390)
  t154 = zext<?>(v6395)
  t155 = zext<?>(v6403)
  t156 = zext<?>(v6412)
  t157 = zext<?>(v6423)
  t158 = (v6413 << 0x1c)
  t159 = (v6431 | v6310)
  t160 = (v6445 >> 0x38)
  t161 = (v6465 >> 0x37)
  t162 = concat(extract<63:8>(v6467), (extract<7:0>(v6467) & 0xfb))
  t163 = concat(extract<63:8>(v6380), ((v6503 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, (((v6354 == 1) ? 0x1 : 0x0) & ((v6503 == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v6380), ((v6516 == 1) ? 0x1 : 0x0))
  t166 = concat(extract<63:8>(v6380), (((v6516 == 1) ? 0x1 : 0x0) | (((v6354 == 1) ? 0x1 : 0x0) & ((v6503 == 1) ? 0x1 : 0x0))))
  t167 = concat(0x0, (((~(v6533) & ~(v6537)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6541)
  t169 = zext<?>(v6550)
  t170 = concat(extract<63:8>(v6551), ((v6564 == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, ((((~(v6371) & ~(v6375)) == 1) ? 0x1 : 0x0) & ((v6564 == 1) ? 0x1 : 0x0)))
  t172 = concat(0x0, (((((~(v6371) & ~(v6375)) == 1) ? 0x1 : 0x0) & ((v6564 == 1) ? 0x1 : 0x0)) | (((~(v6533) & ~(v6537)) == 1) ? 0x1 : 0x0)))
  t173 = concat(0x0, ((((((~(v6371) & ~(v6375)) == 1) ? 0x1 : 0x0) & ((v6564 == 1) ? 0x1 : 0x0)) | (((~(v6533) & ~(v6537)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6467) & 0xfb)))
  t174 = concat(extract<63:8>(v6380), ((((v6516 == 1) ? 0x1 : 0x0) | (((v6354 == 1) ? 0x1 : 0x0) & ((v6503 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6447)))
  t175 = (v6598 & v6438)
  t176 = concat(0xf99e, (0x35 * zext<16>(((((((~(v6371) & ~(v6375)) == 1) ? 0x1 : 0x0) & ((v6564 == 1) ? 0x1 : 0x0)) | (((~(v6533) & ~(v6537)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6467) & 0xfb)))))
  t177 = concat(extract<63:8>(v6380), (((((v6516 == 1) ? 0x1 : 0x0) | (((v6354 == 1) ? 0x1 : 0x0) & ((v6503 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6447)) + extract<7:0>((0x35 * zext<16>(((((((~(v6371) & ~(v6375)) == 1) ? 0x1 : 0x0) & ((v6564 == 1) ? 0x1 : 0x0)) | (((~(v6533) & ~(v6537)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6467) & 0xfb)))))))
  t178 = concat(extract<63:8>(v6380), ((((((v6516 == 1) ? 0x1 : 0x0) | (((v6354 == 1) ? 0x1 : 0x0) & ((v6503 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6447)) + extract<7:0>((0x35 * zext<16>(((((((~(v6371) & ~(v6375)) == 1) ? 0x1 : 0x0) & ((v6564 == 1) ? 0x1 : 0x0)) | (((~(v6533) & ~(v6537)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6467) & 0xfb)))))) + 0x7d))
  t179 = zext<?>(v6628)
  t180 = (v6629 << 0x38)
  t181 = (v6600 | v6631)
  t182 = (v6654 | v5691)
  t183 = (v6674 - v6638)
  t184 = (v6667 * v6676)
  t185 = (v6638 + v6684)
  t186 = (v6696 | v5978)
  t187 = (v6705 - v6688)
  t188 = (v6707 * v6698)
  t189 = -(v6688)
  t190 = (v6688 + v6715)
  t191 = (v6736 - v6715)
  t192 = (v6715 + v6684)
  t193 = (v6768 - v6760)
  t194 = (v6827 * v6829)
  t195 = (v6647 | v6719)
  t196 = (v6842 * v6829)
  t197 = (v6850 * v6848)
  t198 = (v6852 + v6831)
  t199 = (v6844 * v6825)
  t200 = (v6868 * v6829)
  t201 = (v6870 * v6848)
  t202 = (v6872 + v6912)
  t203 = (v6920 + v6864)
  t204 = (v6876 + v6864)
  t205 = (v7016 * v7154)
  t206 = (v7024 - v7156)
  t207 = (v7156 + v6989)
  t208 = (v7160 * v7176)
  t209 = (v7150 - v7168)
  t210 = (v7189 - v7185)
  t211 = (v7205 + v7197)
  t212 = (v7168 + v7185)
  t213 = (v7223 + v7215)
  t214 = (v7322 - v7324)
  t215 = (v7352 + v7324)
  t216 = (v7429 * v6698)
  t217 = -(v7445)
  t218 = (v7499 * v7501)
  t219 = (v7507 * v7503)
  t220 = (v7509 + v5329)
  t221 = (v7521 * v7503)
  t222 = (v7529 * v7501)
  t223 = (v7531 + v7523)
  t224 = (v7535 * v7176)
  t225 = (v7527 * v7501)
  t226 = (v7501 & 0xffffffffffffff00)
  t227 = (v7575 | v7573)
  t228 = (v7589 * v7582)
  t229 = (v7591 + v7554)
  t230 = (v7595 + v7523)
  t231 = (v7513 + v7543)
  t232 = (v7603 - v7543)
  t233 = (v7639 - v2792)
  t234 = (v7641 - v6884)
  t235 = (v7657 + v7649)
  t236 = (v7667 + v6912)
  t237 = (v7721 * v7723)
  t238 = (v7154 * v7731)
  t239 = (v7725 - v7743)
  t240 = (v7739 + v7761)
  t241 = (v7731 - v7765)
  t242 = (v7785 & v7781)
  t243 = (v7787 + v7787)
  t244 = (v7783 + v7781)
  t245 = (v7802 - v7794)
  t246 = (v7804 & v7814)
  t247 = (v7806 & v7814)
  t248 = (v7830 * v7773)
  t249 = (v7759 + v7761)
  t250 = (v7836 + v7832)
  t251 = (v7848 >> 0x28)
  t252 = (v7783 >> 0x27)
  t253 = zext<?>(v7864)
  t254 = concat(0x0, (((~(v7881) & ~(v7885)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v7889)
  t256 = zext<?>(v8057)
  t257 = zext<?>(v8066)
  t258 = (v7823 - v7838)
  t259 = zext<?>(v8083)
  t260 = (v8084 << 0x28)
  t261 = (v8075 + v8092)
  t262 = (v8099 - v7761)
  t263 = (v8107 - v7832)
  t264 = (v7773 - v7832)
  t265 = (v8231 - v8233)
  t266 = (v8243 + v8233)
  t267 = (v8255 - v8247)
  t268 = (v8265 + v8257)
  t269 = (v8279 - v8247)
  t270 = (v8299 + v8297)
  t271 = (v8247 + v4279)
  t272 = (v8325 + v8317)
  t273 = (v8358 * v8360)
  t274 = (v8366 + v8362)
  t275 = (v8362 - v8376)
  t276 = (v8388 + v8380)
  t277 = (v8380 - v8398)
  t278 = (v8410 + v8402)
  t279 = (v8412 * v5939)
  t280 = (v8402 - v8420)
  t281 = (v8432 + v8424)
  t282 = (v8360 * v8446)
  t283 = (v8452 + v8446)
  t284 = (v8448 + v4331)
  t285 = (v8472 + v8376)
  t286 = (v8480 + v8398)
  t287 = (v8488 + v8420)
  t288 = (v8520 + v8512)
  t289 = (v8522 + v6232)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = (v3737 - v3744)
  t375 = extract<63:56>(v3608)
  t376 = extract<55:48>(v3608)
  t377 = extract<47:40>(v3608)
  t378 = extract<39:32>(v3608)
  t379 = extract<31:24>(v3608)
  t380 = extract<23:16>(v3608)
  t381 = extract<15:8>(v3608)
  t382 = extract<63:56>(v3704)
  t383 = extract<55:48>(v3704)
  t384 = extract<47:40>(v3704)
  t385 = extract<39:32>(v3704)
  t386 = extract<31:24>(v3704)
  t387 = extract<23:16>(v3704)
  t388 = extract<15:8>(v3704)
  t389 = (v3822 - v3840)
  t390 = (v3907 - v3914)
  t391 = ((((v3848 == 1) ? 0x1 : 0x0) & ((v3922 == 1) ? 0x1 : 0x0)) & ((v3752 == 1) ? 0x1 : 0x0))
  t392 = zext<?>(v4043)
  t393 = (v4044 & 0x1)
  t394 = (0x1 | v4047)
  t395 = extract<63:56>(v4153)
  t396 = extract<55:48>(v4153)
  t397 = extract<47:40>(v4153)
  t398 = extract<39:32>(v4153)
  t399 = extract<31:24>(v4153)
  t400 = extract<23:16>(v4153)
  t401 = extract<15:8>(v4153)
  t402 = extract<63:56>(v4174)
  t403 = extract<55:48>(v4174)
  t404 = extract<47:40>(v4174)
  t405 = extract<39:32>(v4174)
  t406 = extract<31:24>(v4174)
  t407 = extract<23:16>(v4174)
  t408 = extract<15:8>(v4174)
  t409 = extract<63:56>(v4195)
  t410 = extract<55:48>(v4195)
  t411 = extract<47:40>(v4195)
  t412 = extract<39:32>(v4195)
  t413 = extract<31:24>(v4195)
  t414 = extract<23:16>(v4195)
  t415 = extract<15:8>(v4195)
  t416 = extract<63:56>(v4216)
  t417 = extract<55:48>(v4216)
  t418 = extract<47:40>(v4216)
  t419 = extract<39:32>(v4216)
  t420 = extract<31:24>(v4216)
  t421 = extract<23:16>(v4216)
  t422 = extract<15:8>(v4216)
  t423 = extract<63:56>(v4237)
  t424 = extract<55:48>(v4237)
  t425 = extract<47:40>(v4237)
  t426 = extract<39:32>(v4237)
  t427 = extract<31:24>(v4237)
  t428 = extract<23:16>(v4237)
  t429 = extract<15:8>(v4237)
  t430 = extract<63:56>(v4260)
  t431 = extract<55:48>(v4260)
  t432 = extract<47:40>(v4260)
  t433 = extract<39:32>(v4260)
  t434 = extract<31:24>(v4260)
  t435 = extract<23:16>(v4260)
  t436 = extract<15:8>(v4260)
  t437 = extract<63:56>(v4292)
  t438 = extract<55:48>(v4292)
  t439 = extract<47:40>(v4292)
  t440 = extract<39:32>(v4292)
  t441 = extract<31:24>(v4292)
  t442 = extract<23:16>(v4292)
  t443 = extract<15:8>(v4292)
  t444 = extract<63:56>(v4305)
  t445 = extract<55:48>(v4305)
  t446 = extract<47:40>(v4305)
  t447 = extract<39:32>(v4305)
  t448 = extract<31:24>(v4305)
  t449 = extract<23:16>(v4305)
  t450 = extract<15:8>(v4305)
  t451 = extract<63:56>(v4318)
  t452 = extract<55:48>(v4318)
  t453 = extract<47:40>(v4318)
  t454 = extract<39:32>(v4318)
  t455 = extract<31:24>(v4318)
  t456 = extract<23:16>(v4318)
  t457 = extract<15:8>(v4318)
  t458 = extract<63:56>(v4357)
  t459 = extract<55:48>(v4357)
  t460 = extract<47:40>(v4357)
  t461 = extract<39:32>(v4357)
  t462 = extract<31:24>(v4357)
  t463 = extract<23:16>(v4357)
  t464 = extract<15:8>(v4357)
  t465 = extract<63:56>(v4370)
  t466 = extract<55:48>(v4370)
  t467 = extract<47:40>(v4370)
  t468 = extract<39:32>(v4370)
  t469 = extract<31:24>(v4370)
  t470 = extract<23:16>(v4370)
  t471 = extract<15:8>(v4370)
  t472 = extract<63:56>(v4383)
  t473 = extract<55:48>(v4383)
  t474 = extract<47:40>(v4383)
  t475 = extract<39:32>(v4383)
  t476 = extract<31:24>(v4383)
  t477 = extract<23:16>(v4383)
  t478 = extract<15:8>(v4383)
  t479 = extract<63:56>(v4396)
  t480 = extract<55:48>(v4396)
  t481 = extract<47:40>(v4396)
  t482 = extract<39:32>(v4396)
  t483 = extract<31:24>(v4396)
  t484 = extract<23:16>(v4396)
  t485 = extract<15:8>(v4396)
  t486 = extract<63:56>(v4422)
  t487 = extract<55:48>(v4422)
  t488 = extract<47:40>(v4422)
  t489 = extract<39:32>(v4422)
  t490 = extract<31:24>(v4422)
  t491 = extract<23:16>(v4422)
  t492 = extract<15:8>(v4422)
  t493 = extract<31:0>(v4383)
  t494 = extract<63:56>(v4773)
  t495 = extract<55:48>(v4773)
  t496 = extract<47:40>(v4773)
  t497 = extract<39:32>(v4773)
  t498 = extract<63:56>(v5329)
  t499 = extract<55:48>(v5329)
  t500 = extract<47:40>(v5329)
  t501 = extract<39:32>(v5329)
  t502 = extract<31:24>(v5329)
  t503 = extract<23:16>(v5329)
  t504 = extract<15:8>(v5329)
  t505 = extract<63:56>(v5574)
  t506 = extract<55:48>(v5574)
  t507 = extract<47:40>(v5574)
  t508 = extract<39:32>(v5574)
  t509 = extract<31:24>(v5574)
  t510 = extract<23:16>(v5574)
  t511 = extract<15:8>(v5574)
  t512 = (v5669 - v5676)
  t513 = (extract<31:0>(v5688) & extract<31:0>(v5616))
  t514 = extract<63:56>(v5691)
  t515 = extract<55:48>(v5691)
  t516 = extract<47:40>(v5691)
  t517 = extract<39:32>(v5691)
  t518 = extract<31:24>(v5690)
  t519 = extract<23:16>(v5690)
  t520 = extract<15:8>(v5690)
  t521 = ((((v3848 == 1) ? 0x1 : 0x0) & ((v3752 == 1) ? 0x1 : 0x0)) & ((v3922 == 1) ? 0x1 : 0x0))
  t522 = zext<?>(v5934)
  t523 = (v5935 & 0x1)
  t524 = extract<63:56>(v5939)
  t525 = extract<55:48>(v5939)
  t526 = extract<47:40>(v5939)
  t527 = extract<39:32>(v5939)
  t528 = extract<31:24>(v5938)
  t529 = extract<23:16>(v5938)
  t530 = extract<15:8>(v5938)
  t531 = extract<63:56>(v6232)
  t532 = extract<55:48>(v6232)
  t533 = extract<47:40>(v6232)
  t534 = extract<39:32>(v6232)
  t535 = extract<31:24>(v6232)
  t536 = extract<23:16>(v6232)
  t537 = extract<15:8>(v6232)
  t538 = extract<31:0>(v6251)
  t539 = (v6253 & 0x63223d1)
  t540 = (v6256 + v6256)
  t541 = extract<31:0>((v6251 + v6273))
  t542 = (v6275 & 0xfffffff)
  t543 = -(v6264)
  t544 = extract<31:0>((v6251 + v6289))
  t545 = (v6297 + 0xe3223d1)
  t546 = (v6300 & 0xfffffff)
  t547 = (extract<31:0>(v6330) & 0xf051c51)
  t548 = (v6280 - 0xe3223d1)
  t549 = (v6309 - v6280)
  t550 = (extract<31:0>(v6319) + extract<31:0>(v6360))
  t551 = extract<31:0>((v6380 + v6388))
  t552 = (v6390 & 0xfffffff)
  t553 = (v6390 - v6337)
  t554 = (v6403 - extract<31:0>(v6377))
  t555 = (v6412 & 0xfffffff)
  t556 = (v6379 & 0xfffffff)
  t557 = (v6395 - 0xf828e28)
  t558 = (v6423 - v6395)
  t559 = (v6337 + extract<31:0>(v6377))
  t560 = -(v6541)
  t561 = (v6550 & 0xfffffff)
  t562 = ((((((v6516 == 1) ? 0x1 : 0x0) | (((v6354 == 1) ? 0x1 : 0x0) & ((v6503 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6447)) + extract<7:0>((0x35 * zext<16>(((((((~(v6371) & ~(v6375)) == 1) ? 0x1 : 0x0) & ((v6564 == 1) ? 0x1 : 0x0)) | (((~(v6533) & ~(v6537)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6467) & 0xfb)))))) + 0x7d)
  t563 = zext<?>(v6627)
  t564 = extract<63:56>(v6698)
  t565 = extract<55:48>(v6698)
  t566 = extract<47:40>(v6698)
  t567 = extract<39:32>(v6698)
  t568 = extract<31:24>(v6698)
  t569 = extract<23:16>(v6698)
  t570 = extract<15:8>(v6698)
  t571 = extract<63:56>(v6806)
  t572 = extract<55:48>(v6806)
  t573 = extract<47:40>(v6806)
  t574 = extract<39:32>(v6806)
  t575 = extract<31:24>(v6806)
  t576 = extract<23:16>(v6806)
  t577 = extract<15:8>(v6806)
  t578 = extract<63:56>(v6968)
  t579 = extract<55:48>(v6968)
  t580 = extract<47:40>(v6968)
  t581 = extract<39:32>(v6968)
  t582 = extract<31:24>(v6968)
  t583 = extract<23:16>(v6968)
  t584 = extract<15:8>(v6968)
  t585 = extract<63:56>(v7239)
  t586 = extract<55:48>(v7239)
  t587 = extract<47:40>(v7239)
  t588 = extract<39:32>(v7239)
  t589 = extract<31:24>(v7239)
  t590 = extract<23:16>(v7239)
  t591 = extract<15:8>(v7239)
  t592 = extract<63:56>(v7356)
  t593 = extract<55:48>(v7356)
  t594 = extract<47:40>(v7356)
  t595 = extract<39:32>(v7356)
  t596 = extract<31:24>(v7356)
  t597 = extract<23:16>(v7356)
  t598 = extract<15:8>(v7356)
  t599 = extract<63:56>(v7480)
  t600 = extract<55:48>(v7480)
  t601 = extract<47:40>(v7480)
  t602 = extract<39:32>(v7480)
  t603 = extract<31:24>(v7480)
  t604 = extract<23:16>(v7480)
  t605 = extract<15:8>(v7480)
  t606 = (extract<31:0>(v7857) & 0x14a82a)
  t607 = (v7823 - v7816)
  t608 = (extract<31:0>(v7887) | v7864)
  t609 = (v7816 - v7781)
  t610 = extract<63:56>(v7905)
  t611 = extract<55:48>(v7905)
  t612 = extract<47:40>(v7905)
  t613 = extract<39:32>(v7905)
  t614 = extract<31:24>(v7905)
  t615 = extract<23:16>(v7905)
  t616 = extract<15:8>(v7905)
  t617 = extract<63:56>(v7920)
  t618 = extract<55:48>(v7920)
  t619 = extract<47:40>(v7920)
  t620 = extract<39:32>(v7920)
  t621 = extract<31:24>(v7920)
  t622 = extract<23:16>(v7920)
  t623 = extract<15:8>(v7920)
  t624 = extract<63:56>(v7933)
  t625 = extract<55:48>(v7933)
  t626 = extract<47:40>(v7933)
  t627 = extract<39:32>(v7933)
  t628 = extract<31:24>(v7933)
  t629 = extract<23:16>(v7933)
  t630 = extract<15:8>(v7933)
  t631 = extract<63:56>(v7946)
  t632 = extract<55:48>(v7946)
  t633 = extract<47:40>(v7946)
  t634 = extract<39:32>(v7946)
  t635 = extract<31:24>(v7946)
  t636 = extract<23:16>(v7946)
  t637 = extract<15:8>(v7946)
  t638 = extract<63:56>(v7985)
  t639 = extract<55:48>(v7985)
  t640 = extract<47:40>(v7985)
  t641 = extract<39:32>(v7985)
  t642 = extract<31:24>(v7985)
  t643 = extract<23:16>(v7985)
  t644 = extract<15:8>(v7985)
  t645 = extract<63:56>(v7998)
  t646 = extract<55:48>(v7998)
  t647 = extract<47:40>(v7998)
  t648 = extract<39:32>(v7998)
  t649 = extract<31:24>(v7998)
  t650 = extract<23:16>(v7998)
  t651 = extract<15:8>(v7998)
  t652 = extract<63:56>(v7631)
  t653 = extract<55:48>(v7631)
  t654 = extract<47:40>(v7631)
  t655 = extract<39:32>(v7631)
  t656 = extract<31:24>(v7631)
  t657 = extract<23:16>(v7631)
  t658 = extract<15:8>(v7631)
  t659 = extract<63:56>(v7671)
  t660 = extract<55:48>(v7671)
  t661 = extract<47:40>(v7671)
  t662 = extract<39:32>(v7671)
  t663 = extract<31:24>(v7671)
  t664 = extract<23:16>(v7671)
  t665 = extract<15:8>(v7671)
  t666 = (extract<31:0>(v7850) + zext<?>(v7899))
  t667 = (v8057 - v7889)
  t668 = (v8066 + 0xff8a5415)
  t669 = extract<63:56>(v8159)
  t670 = extract<55:48>(v8159)
  t671 = extract<47:40>(v8159)
  t672 = extract<39:32>(v8159)
  t673 = extract<31:24>(v8159)
  t674 = extract<23:16>(v8159)
  t675 = extract<15:8>(v8159)
  t676 = extract<63:56>(v8339)
  t677 = extract<55:48>(v8339)
  t678 = extract<47:40>(v8339)
  t679 = extract<39:32>(v8339)
  t680 = extract<31:24>(v8339)
  t681 = extract<23:16>(v8339)
  t682 = extract<15:8>(v8339)
  t683 = extract<7:0>(v8596)
  t684 = (0x2 * extract<7:0>(v8596))
  t685 = (0x3 * extract<7:0>(v8596))
  t686 = (0x4 * extract<7:0>(v8596))
  t687 = (0x5 * extract<7:0>(v8596))
  t688 = (0x6 * extract<7:0>(v8596))
  t689 = (0x7 * extract<7:0>(v8596))
  t690 = (0x8 * extract<7:0>(v8596))
  t691 = (0x9 * extract<7:0>(v8596))
  t692 = (0xa * extract<7:0>(v8596))
  t693 = (0xb * extract<7:0>(v8596))
  t694 = (0xc * extract<7:0>(v8596))
  t695 = (0xd * extract<7:0>(v8596))
  t696 = (0xe * extract<7:0>(v8596))
  t697 = (0xf * extract<7:0>(v8596))
  t698 = (0x10 * extract<7:0>(v8596))
  t699 = (0x11 * extract<7:0>(v8596))
  t700 = (0x12 * extract<7:0>(v8596))
  t701 = (0x13 * extract<7:0>(v8596))
  t702 = (0x14 * extract<7:0>(v8596))
  t703 = (0x15 * extract<7:0>(v8596))
  t704 = (0x16 * extract<7:0>(v8596))
  t705 = (0x17 * extract<7:0>(v8596))
  t706 = (0x18 * extract<7:0>(v8596))
  t707 = (0x19 * extract<7:0>(v8596))
  t708 = (0x1a * extract<7:0>(v8596))
  t709 = (0x1b * extract<7:0>(v8596))
  t710 = (0x1c * extract<7:0>(v8596))
  t711 = (0x1d * extract<7:0>(v8596))
  t712 = (0x1e * extract<7:0>(v8596))
  t713 = (0x1f * extract<7:0>(v8596))
  t714 = (0x20 * extract<7:0>(v8596))
  t715 = (0x21 * extract<7:0>(v8596))
  t716 = (0x22 * extract<7:0>(v8596))
  t717 = (0x23 * extract<7:0>(v8596))
  t718 = (0x24 * extract<7:0>(v8596))
  t719 = (0x25 * extract<7:0>(v8596))
  t720 = (0x26 * extract<7:0>(v8596))
  t721 = (0x27 * extract<7:0>(v8596))
  t722 = (0x28 * extract<7:0>(v8596))
  t723 = (0x29 * extract<7:0>(v8596))
  t724 = (0x2a * extract<7:0>(v8596))
  t725 = (0x2b * extract<7:0>(v8596))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425f0891: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141632358: mov rbp, rsp
    rbp = v2770;

    // 0x141632362: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14163236e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141632376: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1416323bb: imul rcx, rdx
    rcx = v2868;

    // 0x1416323bf: mov r10, rdx
    r10 = v2835;

    // 0x1416323e1: mov r13, rcx
    r13 = v2926;

    // 0x1416323ee: mov rdx, r9
    rdx = v2805;

    // 0x1416323f1: xor rdx, rax
    rdx = v2930;

    // 0x1416323f8: mov rcx, rdx
    rcx = v2941;

    // 0x1416323ff: mov rsi, rdx
    rsi = v2941;

    // 0x14163240c: mov r8, rsi
    r8 = v2970;

    // 0x141632419: mov rsi, r9
    rsi = v2805;

    // 0x14163241c: xor rsi, rdx
    rsi = v2979;

    // 0x141632423: mov rcx, rsi
    rcx = v2990;

    // 0x14163242a: mov rdi, rsi
    rdi = v2990;

    // 0x141632468: mov rdx, r9
    rdx = v2805;

    // 0x14163246b: xor rdx, rax
    rdx = v3067;

    // 0x141632472: mov rcx, rdx
    rcx = v3089;

    // 0x141632479: mov rsi, rdx
    rsi = v3089;

    // 0x141632480: shr rsi, cl
    rsi = v3104;

    // 0x1416324b1: mov rdx, r9
    rdx = v2805;

    // 0x1416324b4: xor rdx, rax
    rdx = v3177;

    // 0x1416324bb: mov rcx, rdx
    rcx = v3188;

    // 0x1416324c2: mov rsi, rdx
    rsi = v3188;

    // 0x1416324fd: mov r15, r11
    r15 = v2807;

    // 0x14163250a: mov r14, rcx
    r14 = v3291;

    // 0x14163251c: mov rdx, rcx
    rdx = v3295;

    // 0x14163251f: mov rsi, rcx
    rsi = v3295;

    // 0x141632529: mov rcx, rdx
    rcx = v3310;

    // 0x141632530: mov rdi, rdx
    rdi = v3310;

    // 0x14163254b: mov rdx, rsi
    rdx = v3301;

    // 0x14163254e: mov r8, rsi
    r8 = v3301;

    // 0x141632558: mov rcx, rdx
    rcx = v3363;

    // 0x14163255f: mov rsi, rdx
    rsi = v3363;

    // 0x141632573: mov r9, rdi
    r9 = v3346;

    // 0x14163258d: mov rdi, r8
    rdi = v3354;

    // 0x14163259b: mov rcx, rdi
    rcx = v3443;

    // 0x1416325a2: mov rdx, rdi
    rdx = v3443;

    // 0x1416325a9: shr rdx, cl
    rdx = v3458;

    // 0x1416325c4: mov rdi, r8
    rdi = v3354;

    // 0x1416325ce: mov rcx, rdi
    rcx = v3512;

    // 0x1416325d5: mov r8, rdi
    r8 = v3512;

    // 0x14163260e: mov r9, rdx
    r9 = v3598;

    // 0x141632611: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141632620: mov rsi, rax
    rsi = v3602;

    // 0x141632623: mov rdi, rax
    rdi = v3602;

    // 0x141632626: xor rsi, rdx
    rsi = t1;

    // 0x141632629: imul rsi, rdx
    rsi = t2;

    // 0x14163262d: mov rcx, rsi
    rcx = v3617;

    // 0x141632630: shr rcx, 0x3c
    rcx = t3;

    // 0x141632634: mov rax, rsi
    rax = v3617;

    // 0x141632637: shr rax, 0x20
    rax = t4;

    // 0x14163263b: shr rax, cl
    rax = t5;

    // 0x14163263e: xor rax, rsi
    rax = t6;

    // 0x14163264b: mov r8, rdi
    r8 = v3608;

    // 0x14163264e: xor r8, rsi
    r8 = t7;

    // 0x141632651: imul r8, rsi
    r8 = t8;

    // 0x141632655: mov rcx, r8
    rcx = v3664;

    // 0x141632658: shr rcx, 0x3c
    rcx = t9;

    // 0x14163265c: mov r11, r8
    r11 = v3664;

    // 0x14163265f: shr r11, 0x20
    r11 = t10;

    // 0x141632663: shr r11, cl
    r11 = t11;

    // 0x141632666: imul rax, rdx
    rax = t12;

    // 0x14163266a: xor r11, r8
    r11 = t13;

    // 0x14163266d: imul r11, rsi
    r11 = t14;

    // 0x14163267f: xor rax, r11
    rax = t15;

    // 0x14163268f: sete r8b
    r8 = t16;

    // 0x1416326a5: mov rdx, rdi
    rdx = v3608;

    // 0x1416326a8: xor rdx, rax
    rdx = t17;

    // 0x1416326ab: imul rdx, rax
    rdx = t18;

    // 0x1416326af: mov rcx, rdx
    rcx = v3782;

    // 0x1416326b2: shr rcx, 0x3c
    rcx = t19;

    // 0x1416326b6: mov rsi, rdx
    rsi = v3782;

    // 0x1416326b9: shr rsi, 0x20
    rsi = t20;

    // 0x1416326bd: shr rsi, cl
    rsi = t21;

    // 0x1416326c0: xor rsi, rdx
    rsi = t22;

    // 0x1416326c3: imul rsi, rax
    rsi = t23;

    // 0x1416326c7: xor rsi, r11
    rsi = t24;

    // 0x1416326db: sete bl
    rbx = t25;

    // 0x1416326eb: mov rdx, rdi
    rdx = v3608;

    // 0x1416326ee: xor rdx, rax
    rdx = t26;

    // 0x1416326f1: imul rdx, rax
    rdx = t27;

    // 0x1416326f5: mov rcx, rdx
    rcx = v3867;

    // 0x1416326f8: shr rcx, 0x3c
    rcx = t28;

    // 0x1416326fc: mov rsi, rdx
    rsi = v3867;

    // 0x1416326ff: shr rsi, 0x20
    rsi = t29;

    // 0x141632703: shr rsi, cl
    rsi = t30;

    // 0x141632706: xor rsi, rdx
    rsi = t31;

    // 0x141632709: imul rsi, rax
    rsi = t32;

    // 0x14163270d: xor rsi, r11
    rsi = t33;

    // 0x14163271d: sete dil
    rdi = t34;

    // 0x141632737: mov rsi, r13
    rsi = v2928;

    // 0x14163274e: mov r15, qword ptr [rbp - 0x30]
    r15 = v3164;

    // 0x141632763: and bl, dil
    rbx = t35;

    // 0x141632766: and bl, r8b
    rbx = t36;

    // 0x141632769: movzx eax, bl
    rax = t37;

    // 0x14163276c: and eax, r14d
    rax = t38;

    // 0x14163276f: mov rbx, r14
    rbx = v3293;

    // 0x141632772: or esi, eax
    rsi = t39;

    // 0x141632774: or esi, r9d
    rsi = t39;

    // 0x141632781: imul r8, rsi
    r8 = t40;

    // 0x14163278f: mov rax, rsi
    rax = v4065;

    // 0x141632792: mul rcx
    rax = t41;
    rdx = t42;

    // 0x141632795: mov r9, rax
    r9 = v4082;

    // 0x141632798: mov rcx, rdx
    rcx = v4083;

    // 0x14163279b: add rcx, r8
    rcx = t43;

    // 0x1416327a8: mov rax, rsi
    rax = v4065;

    // 0x1416327ab: mul rdx
    rax = t44;
    rdx = t45;

    // 0x1416327ae: mov r10, rax
    r10 = v4103;

    // 0x1416327b1: mov r8, rdx
    r8 = v4104;

    // 0x1416327be: imul rax, rsi
    rax = t46;

    // 0x1416327c2: add r8, rax
    r8 = t47;

    // 0x1416327cf: imul r14, rsi
    r14 = t48;

    // 0x1416327dd: mov rax, rsi
    rax = v4065;

    // 0x1416327e0: mul rdx
    rax = t49;
    rdx = t50;

    // 0x1416327e3: mov rdi, rax
    rdi = v4136;

    // 0x1416327e6: add rdx, r14
    rdx = t51;

    // 0x1416327f3: add rdi, rsi
    rdi = t52;

    // 0x141632807: adc rax, rdx
    rax = t53;

    // 0x14163281b: add rsi, r10
    rsi = t54;

    // 0x14163282f: adc rax, r8
    rax = t55;

    // 0x141632843: add rax, r9
    rax = t56;

    // 0x141632846: mov r14, rax
    r14 = v4237;

    // 0x14163285a: adc rax, rcx
    rax = t57;

    // 0x141632864: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14163286f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14163287b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141632887: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141632896: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1416328b4: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1416328c3: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1416328d2: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x1416328e1: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1416328fc: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14163293c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2890;

    // 0x141632979: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2807;

    // 0x14163299b: mov r9, qword ptr [rbp - 0x28]
    r9 = v2792;

    // 0x1416329a2: mov rcx, rax
    rcx = v4545;

    // 0x1416329bb: mov rcx, r9
    rcx = v4543;

    // 0x1416329be: mov rdi, r9
    rdi = v4543;

    // 0x1416329db: imul rsi, r15
    rsi = v4565;

    // 0x1416329df: mov r13, r15
    r13 = v4580;

    // 0x1416329e5: mov r11, qword ptr [rbp - 0x10]
    r11 = v2928;

    // 0x1416329fe: mov rdx, rax
    rdx = v4545;

    // 0x141632a21: imul r9, r15
    r9 = v4671;

    // 0x141632a35: mov r9, rax
    r9 = v4545;

    // 0x141632a58: imul r10, r15
    r10 = v4730;

    // 0x141632a63: mov edx, dword ptr [rdx + r8]
    rdx = t58;

    // 0x141632a72: mov r10, qword ptr [rbp - 0x18]
    r10 = v2805;

    // 0x141632a84: mov r8, r14
    r8 = v4518;

    // 0x141632a8a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2839;

    // 0x141632a9e: imul rsi, qword ptr [rbp - 0x38]
    rsi = v4826;

    // 0x141632ae0: imul r9, r15
    r9 = v4892;

    // 0x141632aea: imul rcx, rbx
    rcx = v4865;

    // 0x141632b08: add rsi, rax
    rsi = v4950;

    // 0x141632b0b: mov rdi, r10
    rdi = v4790;

    // 0x141632b0e: mov rcx, r10
    rcx = v4790;

    // 0x141632b1f: mov rax, rcx
    rax = v4974;

    // 0x141632b25: mov r10, rax
    r10 = v4985;

    // 0x141632b56: add rax, r10
    rax = v4990;

    // 0x141632b70: add rdi, rax
    rdi = v5054;

    // 0x141632b73: add r10, r10
    r10 = v5047;

    // 0x141632b76: mov r14, rdi
    r14 = v5056;

    // 0x141632b79: sub rdi, r10
    rdi = v5056;

    // 0x141632b7c: mov r10, rax
    r10 = v5029;

    // 0x141632b9f: mov r15, r14
    r15 = v5107;

    // 0x141632bcc: mov rax, qword ptr [rbp - 0xf0]
    rax = v4331;

    // 0x141632bf6: imul r10, rbx
    r10 = v5229;

    // 0x141632c1e: add rax, rcx
    rax = v5286;

    // 0x141632c39: imul rax, qword ptr [rbp - 0xe0]
    rax = t59;

    // 0x141632c4b: mov rsi, rax
    rsi = v5321;

    // 0x141632c4e: mov rdi, rax
    rdi = v5321;

    // 0x141632c51: xor rsi, rdx
    rsi = t60;

    // 0x141632c54: imul rsi, rdx
    rsi = t61;

    // 0x141632c58: mov rcx, rsi
    rcx = v5338;

    // 0x141632c5b: shr rcx, 0x3c
    rcx = t62;

    // 0x141632c5f: mov r9, rsi
    r9 = v5338;

    // 0x141632c62: shr r9, 0x20
    r9 = t63;

    // 0x141632c66: shr r9, cl
    r9 = t64;

    // 0x141632c73: mov r14, rax
    r14 = v5321;

    // 0x141632c76: xor r14, r10
    r14 = t65;

    // 0x141632c79: imul r14, r10
    r14 = t66;

    // 0x141632c7d: mov rcx, r14
    rcx = v5378;

    // 0x141632c80: shr rcx, 0x3c
    rcx = t67;

    // 0x141632c84: mov rax, r14
    rax = v5378;

    // 0x141632c87: shr rax, 0x20
    rax = t68;

    // 0x141632c8b: shr rax, cl
    rax = t69;

    // 0x141632c8e: xor r9, rsi
    r9 = t70;

    // 0x141632c91: imul r9, rdx
    r9 = t71;

    // 0x141632c95: xor rax, r14
    rax = t72;

    // 0x141632c98: imul rax, r10
    rax = t73;

    // 0x141632ca6: mov rsi, rdi
    rsi = v5329;

    // 0x141632ca9: xor rsi, rdx
    rsi = t74;

    // 0x141632cac: imul rsi, rdx
    rsi = t75;

    // 0x141632cb0: mov rcx, rsi
    rcx = v5440;

    // 0x141632cb3: shr rcx, 0x3c
    rcx = t76;

    // 0x141632cb7: mov r10, rsi
    r10 = v5440;

    // 0x141632cba: shr r10, 0x20
    r10 = t77;

    // 0x141632cbe: shr r10, cl
    r10 = t78;

    // 0x141632cc1: xor r10, rsi
    r10 = t79;

    // 0x141632cc4: imul r10, rdx
    r10 = t80;

    // 0x141632cc8: xor r10, rax
    r10 = t81;

    // 0x141632cd5: mov rsi, rdi
    rsi = v5329;

    // 0x141632cdf: xor rsi, rdx
    rsi = t82;

    // 0x141632ce2: imul rsi, rdx
    rsi = t83;

    // 0x141632ce6: mov rcx, rsi
    rcx = v5509;

    // 0x141632ce9: shr rcx, 0x3c
    rcx = t84;

    // 0x141632ced: mov r14, rsi
    r14 = v5509;

    // 0x141632cf0: shr r14, 0x20
    r14 = t85;

    // 0x141632cf4: shr r14, cl
    r14 = t86;

    // 0x141632d01: xor rcx, r10
    rcx = t87;

    // 0x141632d04: xor r14, rsi
    r14 = t88;

    // 0x141632d07: imul r14, rdx
    r14 = t89;

    // 0x141632d0b: xor r14, rax
    r14 = t90;

    // 0x141632d18: xor r10, r14
    r10 = t91;

    // 0x141632d1b: xor r9, rax
    r9 = t92;

    // 0x141632d2f: add rdx, r9
    rdx = t93;

    // 0x141632d34: or r10, rcx
    r10 = t94;

    // 0x141632d37: sete sil
    rsi = t95;

    // 0x141632d45: mov r14, rdi
    r14 = v5329;

    // 0x141632d48: xor r14, r10
    r14 = t96;

    // 0x141632d4b: imul r14, r10
    r14 = t97;

    // 0x141632d4f: mov rcx, r14
    rcx = v5629;

    // 0x141632d52: shr rcx, 0x3c
    rcx = t98;

    // 0x141632d56: mov r15, r14
    r15 = v5629;

    // 0x141632d59: shr r15, 0x20
    r15 = t99;

    // 0x141632d5d: shr r15, cl
    r15 = t100;

    // 0x141632d60: xor r15, r14
    r15 = t101;

    // 0x141632d63: imul r15, r10
    r15 = t102;

    // 0x141632d67: xor r15, rax
    r15 = t103;

    // 0x141632d7c: sete al
    rax = t104;

    // 0x141632d7f: and eax, esi
    rax = t105;

    // 0x141632d81: mov rdi, rax
    rdi = v5691;

    // 0x141632d92: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3354;

    // 0x141632d9d: mov rcx, rsi
    rcx = v5722;

    // 0x141632da4: mov r9, rsi
    r9 = v5722;

    // 0x141632db9: mov rcx, r9
    rcx = v5762;

    // 0x141632dc3: imul rdx, rdi
    rdx = t106;

    // 0x141632dc7: mov rax, qword ptr [rbp - 0x38]
    rax = v2880;

    // 0x141632ddc: sub rsi, rdx
    rsi = t107;

    // 0x141632ddf: imul rsi, rax
    rsi = v5808;

    // 0x141632de3: add rsi, rdx
    rsi = t108;

    // 0x141632de6: sub rcx, rsi
    rcx = t109;

    // 0x141632df3: add rax, rcx
    rax = t110;

    // 0x141632e00: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3608;

    // 0x141632e04: xor rdi, rdx
    rdi = t111;

    // 0x141632e07: imul rdi, rdx
    rdi = t112;

    // 0x141632e0b: mov rcx, rdi
    rcx = v5857;

    // 0x141632e0e: shr rcx, 0x3c
    rcx = t113;

    // 0x141632e12: mov r10, rdi
    r10 = v5857;

    // 0x141632e15: shr r10, 0x20
    r10 = t114;

    // 0x141632e19: shr r10, cl
    r10 = t115;

    // 0x141632e1c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3719;

    // 0x141632e27: add rax, rsi
    rax = v5820;

    // 0x141632e2a: xor r10, rdi
    r10 = t116;

    // 0x141632e2d: imul r10, rdx
    r10 = t117;

    // 0x141632e31: xor r10, qword ptr [rbp - 0x70]
    r10 = t118;

    // 0x141632e35: mov cl, byte ptr [rbp - 0x48]
    rcx = t119;

    // 0x141632e38: and cl, byte ptr [rbp - 0x78]
    rcx = t120;

    // 0x141632e3b: and cl, byte ptr [rbp - 0x40]
    rcx = t121;

    // 0x141632e3e: movzx edx, cl
    rdx = t122;

    // 0x141632e41: and edx, ebx
    rdx = t123;

    // 0x141632e43: mov r11, rdx
    r11 = v5939;

    // 0x141632e59: sub rdx, rax
    rdx = t124;

    // 0x141632e63: imul rdx, rcx
    rdx = v5970;

    // 0x141632e67: sub r10, rax
    r10 = t125;

    // 0x141632e6a: sub r10, rdx
    r10 = t126;

    // 0x141632e77: add rsi, r10
    rsi = t127;

    // 0x141632e84: mov r10, qword ptr [rbp - 0x18]
    r10 = v2805;

    // 0x141632e88: xor r10, rdi
    r10 = v6021;

    // 0x141632e8f: mov rcx, r10
    rcx = v6032;

    // 0x141632e96: mov rbx, r10
    rbx = v6032;

    // 0x141632eaf: imul rsi, r11
    rsi = t128;

    // 0x141632eb3: lea rcx, [rdx + rsi]
    rcx = t129;

    // 0x141632eb7: add rcx, rax
    rcx = t130;

    // 0x141632eba: mov rdi, rbx
    rdi = v6072;

    // 0x141632ebd: sub rdi, rax
    rdi = t131;

    // 0x141632ec0: sub rdi, rdx
    rdi = t132;

    // 0x141632ec3: sub rdi, rsi
    rdi = t133;

    // 0x141632ec6: mov rax, qword ptr [rbp - 0x10]
    rax = v2928;

    // 0x141632ede: sub rdx, rcx
    rdx = t134;

    // 0x141632eec: sub rdi, rdx
    rdi = v6122;

    // 0x141632ef9: add rax, rdi
    rax = t135;

    // 0x141632efc: add rcx, qword ptr [rbp - 0xe8]
    rcx = t136;

    // 0x141632f03: add rcx, rdx
    rcx = v6202;

    // 0x141632f10: add rdx, rcx
    rdx = t137;

    // 0x141632f17: add rdx, rax
    rdx = v6220;

    // 0x141632f1e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4318;

    // 0x141632f25: mov ecx, edi
    rcx = t138;

    // 0x141632f27: and ecx, 0x63223d1
    rcx = t139;

    // 0x141632f2d: add ecx, ecx
    rcx = t140;

    // 0x141632f34: lea r10d, [rdi + rdx]
    r10 = t141;

    // 0x141632f3d: and r10d, eax
    r10 = t142;

    // 0x141632f40: neg ecx
    rcx = t143;

    // 0x141632f42: lea r14d, [rdi + rcx]
    r14 = t144;

    // 0x141632f46: add r14d, 0xe3223d1
    r14 = t145;

    // 0x141632f4d: and r14d, eax
    r14 = t146;

    // 0x141632f50: mov rbx, rdi
    rbx = v6251;

    // 0x141632f53: shr rbx, 0x1c
    rbx = t147;

    // 0x141632f57: mov rsi, rdi
    rsi = v6251;

    // 0x141632f5a: mov r11, rdi
    r11 = v6251;

    // 0x141632f5d: shr rsi, 0x1b
    rsi = t148;

    // 0x141632f61: and esi, 0xf051c51
    rsi = t149;

    // 0x141632f6c: setb dil
    rdi = t150;

    // 0x141632f75: seta cl
    rcx = t151;

    // 0x141632f78: add ebx, edi
    rbx = t152;

    // 0x141632f80: lea edx, [rbx + r15]
    rdx = t153;

    // 0x141632f84: mov r10d, edx
    r10 = t153;

    // 0x141632f87: and r10d, eax
    r10 = t154;

    // 0x141632f8a: sub edx, esi
    rdx = t155;

    // 0x141632f8c: sub edx, ecx
    rdx = t156;

    // 0x141632f8e: mov r13d, edx
    r13 = t156;

    // 0x141632f91: and r13d, eax
    r13 = t157;

    // 0x141632f94: shl rdx, 0x1c
    rdx = t158;

    // 0x141632f98: or rdx, r14
    rdx = t159;

    // 0x141632f9b: mov r14, r11
    r14 = v6328;

    // 0x141632f9e: shr r14, 0x38
    r14 = t160;

    // 0x141632fa6: mov r12, r11
    r12 = v6328;

    // 0x141632fa9: shr r12, 0x37
    r12 = t161;

    // 0x141632fad: and r12b, 0xfb
    r12 = t162;

    // 0x141632fbe: sete bl
    rbx = t163;

    // 0x141632fc1: and dil, bl
    rdi = t164;

    // 0x141632fc7: setb bl
    rbx = t165;

    // 0x141632fca: or bl, dil
    rbx = t166;

    // 0x141632fd0: seta dil
    rdi = t167;

    // 0x141632fd4: add esi, ecx
    rsi = t168;

    // 0x141632fd6: neg esi
    rsi = t169;

    // 0x141632fde: sete sil
    rsi = t170;

    // 0x141632fe2: and cl, sil
    rcx = t171;

    // 0x141632fe5: or cl, dil
    rcx = t172;

    // 0x141632fe8: add cl, r12b
    rcx = t173;

    // 0x141632feb: add bl, r14b
    rbx = t174;

    // 0x141632ff8: and rsi, rdx
    rsi = t175;

    // 0x141632ffb: mul cl
    rax = t176;

    // 0x141632ffd: add bl, al
    rbx = t177;

    // 0x141632fff: add bl, 0x7d
    rbx = t178;

    // 0x141633002: movzx eax, bl
    rax = t179;

    // 0x141633005: shl rax, 0x38
    rax = t180;

    // 0x141633009: or rsi, rax
    rsi = t181;

    // 0x14163300c: mov rbx, r9
    rbx = v5886;

    // 0x14163300f: or rbx, qword ptr [rbp - 0x38]
    rbx = v5788;

    // 0x141633013: mov rax, rbx
    rax = v6647;

    // 0x14163301a: or rax, qword ptr [rbp - 0x20]
    rax = t182;

    // 0x14163301e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4292;

    // 0x141633025: sub rdx, rsi
    rdx = t183;

    // 0x141633028: imul rax, rdx
    rax = t184;

    // 0x14163302c: add rsi, rax
    rsi = t185;

    // 0x14163302f: mov r8, qword ptr [rbp - 0x50]
    r8 = v5939;

    // 0x141633033: or r8, qword ptr [rbp - 0x60]
    r8 = t186;

    // 0x141633037: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4396;

    // 0x14163303b: sub rdi, rsi
    rdi = t187;

    // 0x14163303e: imul rdi, r8
    rdi = t188;

    // 0x141633042: mov r11, r8
    r11 = v6698;

    // 0x141633049: mov r15, qword ptr [rbp - 0x18]
    r15 = v2805;

    // 0x14163304d: mov rcx, r15
    rcx = v6732;

    // 0x141633050: sub rcx, rsi
    rcx = t189;

    // 0x141633053: add rsi, rdi
    rsi = t190;

    // 0x141633056: sub rcx, rdi
    rcx = t191;

    // 0x141633059: add rdi, rax
    rdi = t192;

    // 0x14163305c: mov rax, rdx
    rax = v6676;

    // 0x14163305f: sub rax, rdi
    rax = t193;

    // 0x141633062: mov r10, qword ptr [rbp - 0x40]
    r10 = v6167;

    // 0x14163306a: add rsi, rcx
    rsi = v6744;

    // 0x14163306d: sub rax, rcx
    rax = v6770;

    // 0x141633070: mov r14, qword ptr [rbp - 0x30]
    r14 = v6132;

    // 0x141633078: add rax, rsi
    rax = v6784;

    // 0x141633090: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4305;

    // 0x141633097: imul rdi, r8
    rdi = t194;

    // 0x14163309b: or rbx, r11
    rbx = t195;

    // 0x14163309e: mov rcx, rbx
    rcx = v6835;

    // 0x1416330a1: imul rcx, r8
    rcx = t196;

    // 0x1416330af: mov rax, rcx
    rax = v6844;

    // 0x1416330b2: imul rax, rdx
    rax = t197;

    // 0x1416330b6: add rax, rdi
    rax = t198;

    // 0x1416330b9: imul rcx, rsi
    rcx = t199;

    // 0x1416330c1: mov rdi, r8
    rdi = v6829;

    // 0x1416330c4: imul rsi, r8
    rsi = t200;

    // 0x1416330c8: imul rdi, rdx
    rdi = t201;

    // 0x1416330d6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2807;

    // 0x1416330f5: add rsi, r13
    rsi = t202;

    // 0x1416330f8: add rsi, rcx
    rsi = t203;

    // 0x1416330fb: add rdi, rcx
    rdi = t204;

    // 0x141633102: add rax, rsi
    rax = v6856;

    // 0x141633105: sub rdi, rsi
    rdi = v6936;

    // 0x14163310c: add rdi, rax
    rdi = v6948;

    // 0x14163312d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3354;

    // 0x141633131: mov rax, rcx
    rax = v6998;

    // 0x141633155: mov r12, r15
    r12 = v6732;

    // 0x141633158: xor r12, r9
    r12 = v7032;

    // 0x14163315f: mov rcx, r12
    rcx = v7043;

    // 0x141633166: mov r14, r12
    r14 = v7043;

    // 0x14163317a: xor r15, rdi
    r15 = v7072;

    // 0x141633181: mov rcx, r15
    rcx = v7081;

    // 0x141633188: mov rsi, r15
    rsi = v7081;

    // 0x1416331a0: mov rcx, r14
    rcx = v7117;

    // 0x1416331b7: mov r11, qword ptr [rbp - 0x20]
    r11 = v5691;

    // 0x1416331bb: imul rax, r11
    rax = t205;

    // 0x1416331bf: sub rdx, rax
    rdx = t206;

    // 0x1416331c2: add rax, r8
    rax = t207;

    // 0x1416331c5: or rbx, r10
    rbx = v6835;

    // 0x1416331c8: mov r12, r10
    r12 = v6778;

    // 0x1416331cb: imul rdx, rbx
    rdx = t208;

    // 0x1416331cf: sub rdi, rax
    rdi = t209;

    // 0x1416331d2: sub rdi, rdx
    rdi = t210;

    // 0x1416331df: add rcx, rdi
    rcx = t211;

    // 0x1416331e2: add rax, rdx
    rax = t212;

    // 0x1416331ef: add rdx, rax
    rdx = t213;

    // 0x1416331f2: mov r8, qword ptr [rbp - 0x30]
    r8 = v6132;

    // 0x1416331fa: add rdx, rcx
    rdx = v7225;

    // 0x141633201: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4260;

    // 0x141633208: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4344;

    // 0x141633213: mov rax, qword ptr [rbp - 0x110]
    rax = v4237;

    // 0x141633224: add rdx, rcx
    rdx = v7262;

    // 0x141633227: add rdx, qword ptr [rbp - 0x118]
    rdx = v4471;

    // 0x141633235: mov rax, qword ptr [rbp - 0xb0]
    rax = v2807;

    // 0x141633241: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4357;

    // 0x141633248: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4773;

    // 0x14163324f: sub rcx, rdx
    rcx = t214;

    // 0x141633258: or rdi, r8
    rdi = v7336;

    // 0x14163325b: mov rax, rcx
    rax = v7326;

    // 0x14163325e: imul rax, rdi
    rax = v7350;

    // 0x141633262: add rax, rdx
    rax = t215;

    // 0x14163327a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2805;

    // 0x141633282: mov r9, qword ptr [rbp - 0x10]
    r9 = v6647;

    // 0x141633294: mov rcx, r9
    rcx = v7387;

    // 0x14163329b: add rcx, rax
    rcx = v7381;

    // 0x1416332aa: add rax, qword ptr [rbp - 0x100]
    rax = v5191;

    // 0x1416332b5: add rax, r9
    rax = v7417;

    // 0x1416332b8: add rdx, r9
    rdx = v7407;

    // 0x1416332bb: imul rax, qword ptr [rbp - 0x48]
    rax = t216;

    // 0x1416332c0: add rcx, rax
    rcx = v7445;

    // 0x1416332c3: sub rdx, rax
    rdx = t217;

    // 0x1416332c6: mov rax, r8
    rax = v7233;

    // 0x1416332c9: mov r10, r8
    r10 = v7233;

    // 0x1416332cc: or rax, r12
    rax = v7183;

    // 0x1416332d3: add rdx, rcx
    rdx = v7449;

    // 0x1416332da: mov rax, r11
    rax = v7154;

    // 0x1416332dd: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4370;

    // 0x1416332e4: imul rax, r8
    rax = t218;

    // 0x1416332f2: imul rdx, rax
    rdx = t219;

    // 0x1416332f6: add rdx, qword ptr [rbp - 0xf8]
    rdx = t220;

    // 0x141633307: imul r15, rax
    r15 = t221;

    // 0x141633319: imul rax, r8
    rax = t222;

    // 0x14163331d: add rax, r15
    rax = t223;

    // 0x141633320: imul rax, rbx
    rax = t224;

    // 0x141633327: imul rcx, r8
    rcx = t225;

    // 0x141633337: and r8, 0xffffffffffffff00
    r8 = t226;

    // 0x14163333e: or r8, rsi
    r8 = t227;

    // 0x14163334b: imul r9, r8
    r9 = t228;

    // 0x14163334f: add r9, rcx
    r9 = t229;

    // 0x141633352: add r9, r15
    r9 = t230;

    // 0x141633355: add rdx, rax
    rdx = t231;

    // 0x141633358: sub r9, rax
    r9 = t232;

    // 0x14163335f: add r9, rdx
    r9 = v7611;

    // 0x141633362: mov rax, qword ptr [rbp - 0x120]
    rax = v4383;

    // 0x141633369: sub rax, qword ptr [rbp - 0x28]
    rax = t233;

    // 0x14163336d: sub rax, qword ptr [rbp - 0x80]
    rax = t234;

    // 0x14163337b: add rbx, rax
    rbx = t235;

    // 0x14163337e: imul rbx, rdi
    rbx = v7659;

    // 0x141633382: add rbx, r13
    rbx = t236;

    // 0x141633385: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4216;

    // 0x14163338c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4409;

    // 0x141633397: mov rax, qword ptr [rbp - 0x128]
    rax = v4195;

    // 0x1416333a5: add rdx, rcx
    rdx = v7683;

    // 0x1416333a8: add rdx, qword ptr [rbp - 0x130]
    rdx = v4486;

    // 0x1416333b9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4422;

    // 0x1416333c0: imul r14, rsi
    r14 = t237;

    // 0x1416333c4: mov r8, qword ptr [rbp - 0x140]
    r8 = v4458;

    // 0x1416333cb: sub rsi, r8
    rsi = v7723;

    // 0x1416333ce: imul r11, rsi
    r11 = t238;

    // 0x1416333d2: add r8, r11
    r8 = v7739;

    // 0x1416333d5: sub r14, r8
    r14 = t239;

    // 0x1416333d8: mov r10, r8
    r10 = v7743;

    // 0x1416333db: imul r14, qword ptr [rbp - 0x10]
    r14 = v7751;

    // 0x1416333e0: add r11, r14
    r11 = t240;

    // 0x1416333e3: sub rsi, r11
    rsi = t241;

    // 0x1416333f0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4318;

    // 0x1416333f7: mov rax, rcx
    rax = v7783;

    // 0x1416333fa: and rax, r12
    rax = t242;

    // 0x1416333fd: add rax, rax
    rax = t243;

    // 0x141633400: lea r15, [rcx + r12]
    r15 = t244;

    // 0x141633404: mov rdi, r15
    rdi = v7802;

    // 0x141633407: sub r15, rax
    r15 = t245;

    // 0x141633414: and rdi, rax
    rdi = t246;

    // 0x141633417: and r15, rax
    r15 = t247;

    // 0x14163341a: mov r8, qword ptr [rbp - 0x48]
    r8 = v6698;

    // 0x14163341e: imul r8, rsi
    r8 = t248;

    // 0x141633422: lea r13, [r10 + r14]
    r13 = t249;

    // 0x141633426: mov r11, r10
    r11 = v7759;

    // 0x141633429: add r13, r8
    r13 = t250;

    // 0x14163342c: mov rax, rcx
    rax = v7783;

    // 0x14163342f: shr rax, 0x28
    rax = t251;

    // 0x141633433: shr rcx, 0x27
    rcx = t252;

    // 0x141633437: and ecx, 0x14a82a
    rcx = t253;

    // 0x141633443: seta r10b
    r10 = t254;

    // 0x141633447: or r10d, ecx
    r10 = t255;

    // 0x14163344d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6232;

    // 0x141633451: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141633459: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6806;

    // 0x141633465: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6968;

    // 0x141633471: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7239;

    // 0x14163347a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7292;

    // 0x141633489: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7268;

    // 0x141633498: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7356;

    // 0x1416334a7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7480;

    // 0x1416334c3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7689;

    // 0x1416334d7: adc eax, 0
    rax = t256;

    // 0x1416334da: sub eax, r10d
    rax = t257;

    // 0x1416334dd: sub r15, r11
    r15 = t258;

    // 0x1416334e0: add eax, 0xff8a5415
    rax = t259;

    // 0x1416334e5: shl rax, 0x28
    rax = t260;

    // 0x1416334e9: add r15, rax
    r15 = t261;

    // 0x1416334ec: sub r15, r14
    r15 = t262;

    // 0x1416334ef: sub r15, r8
    r15 = t263;

    // 0x1416334f2: sub rsi, r8
    rsi = t264;

    // 0x1416334f5: mov r8, qword ptr [rbp - 0x40]
    r8 = v6167;

    // 0x1416334fd: add r13, r15
    r13 = v7840;

    // 0x141633500: sub rsi, r15
    rsi = v8123;

    // 0x141633503: mov r10, qword ptr [rbp - 0x30]
    r10 = v6132;

    // 0x14163350b: add rsi, r13
    rsi = v8137;

    // 0x141633516: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4174;

    // 0x14163351d: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4435;

    // 0x141633528: mov rax, qword ptr [rbp - 0x158]
    rax = v4153;

    // 0x141633532: add rdx, rcx
    rdx = v8182;

    // 0x141633535: add rdx, qword ptr [rbp - 0xa8]
    rdx = v4501;

    // 0x141633556: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5574;

    // 0x14163355d: sub rax, rcx
    rax = t265;

    // 0x141633560: imul rax, qword ptr [rbp - 0x38]
    rax = v8235;

    // 0x141633565: add rax, rcx
    rax = t266;

    // 0x141633568: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5762;

    // 0x14163356f: sub rdx, rax
    rdx = t267;

    // 0x14163357c: add rcx, rdx
    rcx = t268;

    // 0x141633587: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6072;

    // 0x14163358b: sub rdx, rax
    rdx = t269;

    // 0x14163358e: sub rdx, rcx
    rdx = v8281;

    // 0x141633591: mov rsi, rdx
    rsi = v8289;

    // 0x14163359e: add rdx, rsi
    rdx = t270;

    // 0x1416335a1: add rax, qword ptr [rbp - 0xe8]
    rax = t271;

    // 0x1416335a8: add rax, rcx
    rax = v8309;

    // 0x1416335b5: add rcx, rax
    rcx = t272;

    // 0x1416335bc: add rcx, rdx
    rcx = v8327;

    // 0x1416335d1: mov r9, qword ptr [rbp - 0x20]
    r9 = v5691;

    // 0x1416335d5: imul rax, r9
    rax = t273;

    // 0x1416335e3: add rcx, rax
    rcx = t274;

    // 0x1416335e6: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8368;

    // 0x1416335eb: sub rax, rcx
    rax = t275;

    // 0x1416335f8: add rdx, rax
    rdx = t276;

    // 0x1416335fb: imul rdx, qword ptr [rbp - 0x60]
    rdx = v8390;

    // 0x141633600: sub rax, rdx
    rax = t277;

    // 0x14163360d: add rsi, rax
    rsi = t278;

    // 0x141633610: imul rsi, qword ptr [rbp - 0x50]
    rsi = t279;

    // 0x141633615: sub rax, rsi
    rax = t280;

    // 0x141633622: add rdi, rax
    rdi = t281;

    // 0x141633633: imul r9, r8
    r9 = t282;

    // 0x141633637: sub rax, rdi
    rax = v8424;

    // 0x14163363a: add rax, r8
    rax = t283;

    // 0x141633641: add r9, qword ptr [rbp - 0xf0]
    r9 = t284;

    // 0x141633648: add r9, rcx
    r9 = t285;

    // 0x14163364b: add r9, rdx
    r9 = t286;

    // 0x14163364e: add r9, rsi
    r9 = t287;

    // 0x141633651: add r9, rdi
    r9 = v8496;

    // 0x141633654: add r9, rax
    r9 = v8504;

    // 0x141633661: add rax, r9
    rax = t288;

    // 0x141633664: add rax, qword ptr [rbp - 0x58]
    rax = t289;

    // 0x14163366f: pop rbp
    rbp = v2057;

    // 0x1403d6ea2: mov rsp, r12
    rsp = v7907;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7920;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7933;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7946;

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
    r9 = v7985;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7998;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7631;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7671;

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
    rdx = v8159;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d6eb2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403975ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425f08a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425f08b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141632357: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14163236a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141632397: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3a61b9618ca9b92a;

    // 0x1416323a7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2839;

    // 0x1416323c8: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v2890;

    // 0x1416323db: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9d0092229700c908;

    // 0x14163244e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141632454: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x141632464: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x14163248a: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3019;

    // 0x14163249d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416324a3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3164;

    // 0x1416324e2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416324e8: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x1416324fa: cmp r11, rax
    *(bytes<0>*)<sym> = 0x15cf837169f7938;

    // 0x141632500: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x76;
    *(uint8_t*)0x7fff001fed86 = 0x94;
    *(uint8_t*)0x7fff001fed85 = 0x80;
    *(uint8_t*)0x7fff001fed84 = 0xd3;
    *(uint8_t*)0x7fff001fed83 = 0xf9;
    *(uint8_t*)0x7fff001fed82 = 0x9e;
    *(uint8_t*)0x7fff001fed81 = 0xa6;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x141632590: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3354;

    // 0x1416325b6: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3410;

    // 0x141632671: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2880;

    // 0x141632678: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3719;

    // 0x14163268c: cmp rax, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x1416326a1: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t375;
    *(uint8_t*)0x7fff001fede6 = t376;
    *(uint8_t*)0x7fff001fede5 = t377;
    *(uint8_t*)0x7fff001fede4 = t378;
    *(uint8_t*)0x7fff001fede3 = t379;
    *(uint8_t*)0x7fff001fede2 = t380;
    *(uint8_t*)0x7fff001fede1 = t381;
    *(uint64_t*)0x7fff001fede0 = v3608;

    // 0x1416326ca: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t382;
    *(uint8_t*)0x7fff001fedc6 = t383;
    *(uint8_t*)0x7fff001fedc5 = t384;
    *(uint8_t*)0x7fff001fedc4 = t385;
    *(uint8_t*)0x7fff001fedc3 = t386;
    *(uint8_t*)0x7fff001fedc2 = t387;
    *(uint8_t*)0x7fff001fedc1 = t388;
    *(uint64_t*)0x7fff001fedc0 = v3704;

    // 0x1416326d8: cmp rsi, rax
    *(bytes<0>*)<sym> = t389;

    // 0x14163271a: cmp rsi, rax
    *(bytes<0>*)<sym> = t390;

    // 0x14163273a: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2928;

    // 0x141632769: movzx eax, bl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x14163276c: and eax, r14d
    *(bytes<0>*)<sym> = t393;

    // 0x141632772: or esi, eax
    *(bytes<0>*)<sym> = t394;

    // 0x1416327f6: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t395;
    *(uint8_t*)0x7fff001fecde = t396;
    *(uint8_t*)0x7fff001fecdd = t397;
    *(uint8_t*)0x7fff001fecdc = t398;
    *(uint8_t*)0x7fff001fecdb = t399;
    *(uint8_t*)0x7fff001fecda = t400;
    *(uint8_t*)0x7fff001fecd9 = t401;
    *(uint64_t*)0x7fff001fecd8 = v4153;

    // 0x14163280a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t402;
    *(uint8_t*)0x7fff001fecce = t403;
    *(uint8_t*)0x7fff001feccd = t404;
    *(uint8_t*)0x7fff001feccc = t405;
    *(uint8_t*)0x7fff001feccb = t406;
    *(uint8_t*)0x7fff001fecca = t407;
    *(uint8_t*)0x7fff001fecc9 = t408;
    *(uint64_t*)0x7fff001fecc8 = v4174;

    // 0x14163281e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t409;
    *(uint8_t*)0x7fff001fed0e = t410;
    *(uint8_t*)0x7fff001fed0d = t411;
    *(uint8_t*)0x7fff001fed0c = t412;
    *(uint8_t*)0x7fff001fed0b = t413;
    *(uint8_t*)0x7fff001fed0a = t414;
    *(uint8_t*)0x7fff001fed09 = t415;
    *(uint64_t*)0x7fff001fed08 = v4195;

    // 0x141632832: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t416;
    *(uint8_t*)0x7fff001fecee = t417;
    *(uint8_t*)0x7fff001feced = t418;
    *(uint8_t*)0x7fff001fecec = t419;
    *(uint8_t*)0x7fff001feceb = t420;
    *(uint8_t*)0x7fff001fecea = t421;
    *(uint8_t*)0x7fff001fece9 = t422;
    *(uint64_t*)0x7fff001fece8 = v4216;

    // 0x141632849: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t423;
    *(uint8_t*)0x7fff001fed26 = t424;
    *(uint8_t*)0x7fff001fed25 = t425;
    *(uint8_t*)0x7fff001fed24 = t426;
    *(uint8_t*)0x7fff001fed23 = t427;
    *(uint8_t*)0x7fff001fed22 = t428;
    *(uint8_t*)0x7fff001fed21 = t429;
    *(uint64_t*)0x7fff001fed20 = v4237;

    // 0x14163285d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t430;
    *(uint8_t*)0x7fff001fed96 = t431;
    *(uint8_t*)0x7fff001fed95 = t432;
    *(uint8_t*)0x7fff001fed94 = t433;
    *(uint8_t*)0x7fff001fed93 = t434;
    *(uint8_t*)0x7fff001fed92 = t435;
    *(uint8_t*)0x7fff001fed91 = t436;
    *(uint64_t*)0x7fff001fed90 = v4260;

    // 0x141632868: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc;
    *(uint8_t*)0x7fff001fed4e = 0x2f;
    *(uint8_t*)0x7fff001fed4d = 0x8c;
    *(uint8_t*)0x7fff001fed4c = 0xfb;
    *(uint8_t*)0x7fff001fed4b = 0x71;
    *(uint8_t*)0x7fff001fed4a = 0xde;
    *(uint8_t*)0x7fff001fed49 = 0x74;
    *(uint64_t*)0x7fff001fed48 = v4279;

    // 0x141632874: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t437;
    *(uint8_t*)0x7fff001fed7e = t438;
    *(uint8_t*)0x7fff001fed7d = t439;
    *(uint8_t*)0x7fff001fed7c = t440;
    *(uint8_t*)0x7fff001fed7b = t441;
    *(uint8_t*)0x7fff001fed7a = t442;
    *(uint8_t*)0x7fff001fed79 = t443;
    *(uint64_t*)0x7fff001fed78 = v4292;

    // 0x141632880: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t444;
    *(uint8_t*)0x7fff001fed76 = t445;
    *(uint8_t*)0x7fff001fed75 = t446;
    *(uint8_t*)0x7fff001fed74 = t447;
    *(uint8_t*)0x7fff001fed73 = t448;
    *(uint8_t*)0x7fff001fed72 = t449;
    *(uint8_t*)0x7fff001fed71 = t450;
    *(uint64_t*)0x7fff001fed70 = v4305;

    // 0x14163288f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t451;
    *(uint8_t*)0x7fff001fed5e = t452;
    *(uint8_t*)0x7fff001fed5d = t453;
    *(uint8_t*)0x7fff001fed5c = t454;
    *(uint8_t*)0x7fff001fed5b = t455;
    *(uint8_t*)0x7fff001fed5a = t456;
    *(uint8_t*)0x7fff001fed59 = t457;
    *(uint64_t*)0x7fff001fed58 = v4318;

    // 0x14163289e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v4331;

    // 0x1416328ad: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4344;

    // 0x1416328bc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t458;
    *(uint8_t*)0x7fff001fed6e = t459;
    *(uint8_t*)0x7fff001fed6d = t460;
    *(uint8_t*)0x7fff001fed6c = t461;
    *(uint8_t*)0x7fff001fed6b = t462;
    *(uint8_t*)0x7fff001fed6a = t463;
    *(uint8_t*)0x7fff001fed69 = t464;
    *(uint64_t*)0x7fff001fed68 = v4357;

    // 0x1416328cb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t465;
    *(uint8_t*)0x7fff001fed56 = t466;
    *(uint8_t*)0x7fff001fed55 = t467;
    *(uint8_t*)0x7fff001fed54 = t468;
    *(uint8_t*)0x7fff001fed53 = t469;
    *(uint8_t*)0x7fff001fed52 = t470;
    *(uint8_t*)0x7fff001fed51 = t471;
    *(uint64_t*)0x7fff001fed50 = v4370;

    // 0x1416328da: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t472;
    *(uint8_t*)0x7fff001fed16 = t473;
    *(uint8_t*)0x7fff001fed15 = t474;
    *(uint8_t*)0x7fff001fed14 = t475;
    *(uint8_t*)0x7fff001fed13 = t476;
    *(uint8_t*)0x7fff001fed12 = t477;
    *(uint8_t*)0x7fff001fed11 = t478;
    *(uint64_t*)0x7fff001fed10 = v4383;

    // 0x1416328e9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t479;
    *(uint8_t*)0x7fff001fedb6 = t480;
    *(uint8_t*)0x7fff001fedb5 = t481;
    *(uint8_t*)0x7fff001fedb4 = t482;
    *(uint8_t*)0x7fff001fedb3 = t483;
    *(uint8_t*)0x7fff001fedb2 = t484;
    *(uint8_t*)0x7fff001fedb1 = t485;
    *(uint64_t*)0x7fff001fedb0 = v4396;

    // 0x1416328f5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4409;

    // 0x141632904: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t486;
    *(uint8_t*)0x7fff001fece6 = t487;
    *(uint8_t*)0x7fff001fece5 = t488;
    *(uint8_t*)0x7fff001fece4 = t489;
    *(uint8_t*)0x7fff001fece3 = t490;
    *(uint8_t*)0x7fff001fece2 = t491;
    *(uint8_t*)0x7fff001fece1 = t492;
    *(uint64_t*)0x7fff001fece0 = v4422;

    // 0x141632913: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4435;

    // 0x141632947: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4458;

    // 0x141632952: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4471;

    // 0x14163295d: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4486;

    // 0x141632968: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4501;

    // 0x141632980: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9d0092229700c907;

    // 0x141632983: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1416329ed: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x7fff001fecc7 = t472;
    *(uint8_t*)0x7fff001fecc6 = t473;
    *(uint8_t*)0x7fff001fecc5 = t474;
    *(uint8_t*)0x7fff001fecc4 = t475;
    *(uint8_t*)0x7fff001fecc3 = t476;
    *(uint8_t*)0x7fff001fecc2 = t477;
    *(uint8_t*)0x7fff001fecc1 = t478;
    *(uint64_t*)0x7fff001fecc0 = v4383;

    // 0x141632a63: mov edx, dword ptr [rdx + r8]
    *(bytes<0>*)<sym> = t493;

    // 0x141632a67: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t494;
    *(uint8_t*)0x7fff001fedae = t495;
    *(uint8_t*)0x7fff001fedad = t496;
    *(uint8_t*)0x7fff001fedac = t497;
    *(uint8_t*)0x7fff001fedab = t476;
    *(uint8_t*)0x7fff001fedaa = t477;
    *(uint8_t*)0x7fff001feda9 = t478;
    *(uint64_t*)0x7fff001feda8 = v4773;

    // 0x141632a76: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4790;

    // 0x141632ba6: cmp r15d, 0x52b01659
    *(bytes<0>*)<sym> = 0x0;

    // 0x141632bb3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141632bc5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x9b;
    *(uint8_t*)0x7fff001fed36 = 0x24;
    *(uint8_t*)0x7fff001fed35 = 0x35;
    *(uint8_t*)0x7fff001fed34 = 0x15;
    *(uint8_t*)0x7fff001fed33 = 0x4a;
    *(uint8_t*)0x7fff001fed32 = 0xc0;
    *(uint8_t*)0x7fff001fed31 = 0x59;
    *(uint64_t*)0x7fff001fed30 = v5191;

    // 0x141632c2b: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff00f = 0x9b;
    *(uint8_t*)0x7fff001ff00e = 0x24;
    *(uint8_t*)0x7fff001ff00d = 0x35;
    *(uint8_t*)0x7fff001ff00c = 0x15;
    *(uint8_t*)0x7fff001ff00b = 0x4a;
    *(uint8_t*)0x7fff001ff00a = 0xc0;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v5298;

    // 0x141632cd8: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t498;
    *(uint8_t*)0x7fff001fed3e = t499;
    *(uint8_t*)0x7fff001fed3d = t500;
    *(uint8_t*)0x7fff001fed3c = t501;
    *(uint8_t*)0x7fff001fed3b = t502;
    *(uint8_t*)0x7fff001fed3a = t503;
    *(uint8_t*)0x7fff001fed39 = t504;
    *(uint64_t*)0x7fff001fed38 = v5329;

    // 0x141632d1e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t505;
    *(uint8_t*)0x7fff001feda6 = t506;
    *(uint8_t*)0x7fff001feda5 = t507;
    *(uint8_t*)0x7fff001feda4 = t508;
    *(uint8_t*)0x7fff001feda3 = t509;
    *(uint8_t*)0x7fff001feda2 = t510;
    *(uint8_t*)0x7fff001feda1 = t511;
    *(uint64_t*)0x7fff001feda0 = v5574;

    // 0x141632d74: cmp r15, rax
    *(bytes<0>*)<sym> = t512;

    // 0x141632d7f: and eax, esi
    *(bytes<0>*)<sym> = t513;

    // 0x141632d84: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t514;
    *(uint8_t*)0x7fff001fee16 = t515;
    *(uint8_t*)0x7fff001fee15 = t516;
    *(uint8_t*)0x7fff001fee14 = t517;
    *(uint8_t*)0x7fff001fee13 = t518;
    *(uint8_t*)0x7fff001fee12 = t519;
    *(uint8_t*)0x7fff001fee11 = t520;
    *(uint64_t*)0x7fff001fee10 = v5691;

    // 0x141632dbc: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x90;
    *(uint8_t*)0x7fff001fed2e = 0x33;
    *(uint8_t*)0x7fff001fed2d = 0xd1;
    *(uint8_t*)0x7fff001fed2c = 0x3f;
    *(uint8_t*)0x7fff001fed2b = 0x49;
    *(uint8_t*)0x7fff001fed2a = 0x58;
    *(uint8_t*)0x7fff001fed29 = 0x7c;
    *(uint64_t*)0x7fff001fed28 = v5762;

    // 0x141632dce: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5788;

    // 0x141632e3e: movzx edx, cl
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x141632e41: and edx, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x141632e46: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t524;
    *(uint8_t*)0x7fff001fede6 = t525;
    *(uint8_t*)0x7fff001fede5 = t526;
    *(uint8_t*)0x7fff001fede4 = t527;
    *(uint8_t*)0x7fff001fede3 = t528;
    *(uint8_t*)0x7fff001fede2 = t529;
    *(uint8_t*)0x7fff001fede1 = t530;
    *(uint64_t*)0x7fff001fede0 = v5939;

    // 0x141632e5f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5978;

    // 0x141632eab: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x18;
    *(uint8_t*)0x7fff001fedbe = 0xc3;
    *(uint8_t*)0x7fff001fedbd = 0x4e;
    *(uint8_t*)0x7fff001fedbc = 0x17;
    *(uint8_t*)0x7fff001fedbb = 0xc0;
    *(uint8_t*)0x7fff001fedba = 0x8f;
    *(uint8_t*)0x7fff001fedb9 = 0x9e;
    *(uint64_t*)0x7fff001fedb8 = v6072;

    // 0x141632ecd: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6132;

    // 0x141632ee4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6167;

    // 0x141632f1a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t531;
    *(uint8_t*)0x7fff001fedde = t532;
    *(uint8_t*)0x7fff001feddd = t533;
    *(uint8_t*)0x7fff001feddc = t534;
    *(uint8_t*)0x7fff001feddb = t535;
    *(uint8_t*)0x7fff001fedda = t536;
    *(uint8_t*)0x7fff001fedd9 = t537;
    *(uint64_t*)0x7fff001fedd8 = v6232;

    // 0x141632f25: mov ecx, edi
    *(bytes<0>*)<sym> = t538;

    // 0x141632f27: and ecx, 0x63223d1
    *(bytes<0>*)<sym> = t539;

    // 0x141632f2d: add ecx, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x141632f34: lea r10d, [rdi + rdx]
    *(bytes<0>*)<sym> = t541;

    // 0x141632f3d: and r10d, eax
    *(bytes<0>*)<sym> = t542;

    // 0x141632f40: neg ecx
    *(bytes<0>*)<sym> = t543;

    // 0x141632f42: lea r14d, [rdi + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x141632f46: add r14d, 0xe3223d1
    *(bytes<0>*)<sym> = t545;

    // 0x141632f4d: and r14d, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141632f61: and esi, 0xf051c51
    *(bytes<0>*)<sym> = t547;

    // 0x141632f69: cmp r10d, edx
    *(bytes<0>*)<sym> = t548;

    // 0x141632f72: cmp r14d, r10d
    *(bytes<0>*)<sym> = t549;

    // 0x141632f78: add ebx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x141632f80: lea edx, [rbx + r15]
    *(bytes<0>*)<sym> = t551;

    // 0x141632f87: and r10d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x141632f8a: sub edx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x141632f8c: sub edx, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x141632f91: and r13d, eax
    *(bytes<0>*)<sym> = t555;

    // 0x141632fa2: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141632fb8: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = t556;

    // 0x141632fc4: cmp r10d, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x141632fcd: cmp r13d, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x141632fd4: add esi, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x141632fd6: neg esi
    *(bytes<0>*)<sym> = t560;

    // 0x141632fd8: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t561;

    // 0x141633002: movzx eax, bl
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x141633016: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6647;

    // 0x141633045: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t564;
    *(uint8_t*)0x7fff001fedee = t565;
    *(uint8_t*)0x7fff001feded = t566;
    *(uint8_t*)0x7fff001fedec = t567;
    *(uint8_t*)0x7fff001fedeb = t568;
    *(uint8_t*)0x7fff001fedea = t569;
    *(uint8_t*)0x7fff001fede9 = t570;
    *(uint64_t*)0x7fff001fede8 = v6698;

    // 0x14163307b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t571;
    *(uint8_t*)0x7fff001fed7e = t572;
    *(uint8_t*)0x7fff001fed7d = t573;
    *(uint8_t*)0x7fff001fed7c = t574;
    *(uint8_t*)0x7fff001fed7b = t575;
    *(uint8_t*)0x7fff001fed7a = t576;
    *(uint8_t*)0x7fff001fed79 = t577;
    *(uint64_t*)0x7fff001fed78 = v6806;

    // 0x1416330e0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xb0;
    *(uint8_t*)0x7fff001fedb6 = 0xfd;
    *(uint8_t*)0x7fff001fedb5 = 0x7d;
    *(uint8_t*)0x7fff001fedb4 = 0x4b;
    *(uint8_t*)0x7fff001fedb3 = 0x58;
    *(uint8_t*)0x7fff001fedb2 = 0xd4;
    *(uint8_t*)0x7fff001fedb1 = 0x31;
    *(uint64_t*)0x7fff001fedb0 = v6884;

    // 0x14163310f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t578;
    *(uint8_t*)0x7fff001fed76 = t579;
    *(uint8_t*)0x7fff001fed75 = t580;
    *(uint8_t*)0x7fff001fed74 = t581;
    *(uint8_t*)0x7fff001fed73 = t582;
    *(uint8_t*)0x7fff001fed72 = t583;
    *(uint8_t*)0x7fff001fed71 = t584;
    *(uint64_t*)0x7fff001fed70 = v6968;

    // 0x1416331fd: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t585;
    *(uint8_t*)0x7fff001fedce = t586;
    *(uint8_t*)0x7fff001fedcd = t587;
    *(uint8_t*)0x7fff001fedcc = t588;
    *(uint8_t*)0x7fff001fedcb = t589;
    *(uint8_t*)0x7fff001fedca = t590;
    *(uint8_t*)0x7fff001fedc9 = t591;
    *(uint64_t*)0x7fff001fedc8 = v7239;

    // 0x14163321d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7268;

    // 0x14163322e: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7292;

    // 0x141633265: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t592;
    *(uint8_t*)0x7fff001fed6e = t593;
    *(uint8_t*)0x7fff001fed6d = t594;
    *(uint8_t*)0x7fff001fed6c = t595;
    *(uint8_t*)0x7fff001fed6b = t596;
    *(uint8_t*)0x7fff001fed6a = t597;
    *(uint8_t*)0x7fff001fed69 = t598;
    *(uint64_t*)0x7fff001fed68 = v7356;

    // 0x1416332d6: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t599;
    *(uint8_t*)0x7fff001fee1e = t600;
    *(uint8_t*)0x7fff001fee1d = t601;
    *(uint8_t*)0x7fff001fee1c = t602;
    *(uint8_t*)0x7fff001fee1b = t603;
    *(uint8_t*)0x7fff001fee1a = t604;
    *(uint8_t*)0x7fff001fee19 = t605;
    *(uint64_t*)0x7fff001fee18 = v7480;

    // 0x1416333a1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7689;

    // 0x141633437: and ecx, 0x14a82a
    *(bytes<0>*)<sym> = t606;

    // 0x141633440: cmp r15, rdi
    *(bytes<0>*)<sym> = t607;

    // 0x141633447: or r10d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x14163344a: cmp rdi, r12
    *(bytes<0>*)<sym> = t609;

    // 0x141633455: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t610;
    *(uint8_t*)0x7fff001fee46 = t611;
    *(uint8_t*)0x7fff001fee45 = t612;
    *(uint8_t*)0x7fff001fee44 = t613;
    *(uint8_t*)0x7fff001fee43 = t614;
    *(uint8_t*)0x7fff001fee42 = t615;
    *(uint8_t*)0x7fff001fee41 = t616;
    *(uint64_t*)0x7fff001fee40 = v7905;

    // 0x141633460: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v7920;

    // 0x14163346c: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t624;
    *(uint8_t*)0x7fff001fee76 = t625;
    *(uint8_t*)0x7fff001fee75 = t626;
    *(uint8_t*)0x7fff001fee74 = t627;
    *(uint8_t*)0x7fff001fee73 = t628;
    *(uint8_t*)0x7fff001fee72 = t629;
    *(uint8_t*)0x7fff001fee71 = t630;
    *(uint64_t*)0x7fff001fee70 = v7933;

    // 0x141633475: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t631;
    *(uint8_t*)0x7fff001fee8e = t632;
    *(uint8_t*)0x7fff001fee8d = t633;
    *(uint8_t*)0x7fff001fee8c = t634;
    *(uint8_t*)0x7fff001fee8b = t635;
    *(uint8_t*)0x7fff001fee8a = t636;
    *(uint8_t*)0x7fff001fee89 = t637;
    *(uint64_t*)0x7fff001fee88 = v7946;

    // 0x141633481: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7959;

    // 0x141633490: mov qword ptr [r12 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7972;

    // 0x14163349f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t638;
    *(uint8_t*)0x7fff001fef2e = t639;
    *(uint8_t*)0x7fff001fef2d = t640;
    *(uint8_t*)0x7fff001fef2c = t641;
    *(uint8_t*)0x7fff001fef2b = t642;
    *(uint8_t*)0x7fff001fef2a = t643;
    *(uint8_t*)0x7fff001fef29 = t644;
    *(uint64_t*)0x7fff001fef28 = v7985;

    // 0x1416334ab: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t645;
    *(uint8_t*)0x7fff001fef36 = t646;
    *(uint8_t*)0x7fff001fef35 = t647;
    *(uint8_t*)0x7fff001fef34 = t648;
    *(uint8_t*)0x7fff001fef33 = t649;
    *(uint8_t*)0x7fff001fef32 = t650;
    *(uint8_t*)0x7fff001fef31 = t651;
    *(uint64_t*)0x7fff001fef30 = v7998;

    // 0x1416334b3: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t652;
    *(uint8_t*)0x7fff001fef46 = t653;
    *(uint8_t*)0x7fff001fef45 = t654;
    *(uint8_t*)0x7fff001fef44 = t655;
    *(uint8_t*)0x7fff001fef43 = t656;
    *(uint8_t*)0x7fff001fef42 = t657;
    *(uint8_t*)0x7fff001fef41 = t658;
    *(uint64_t*)0x7fff001fef40 = v7631;

    // 0x1416334bb: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t659;
    *(uint8_t*)0x7fff001fef66 = t660;
    *(uint8_t*)0x7fff001fef65 = t661;
    *(uint8_t*)0x7fff001fef64 = t662;
    *(uint8_t*)0x7fff001fef63 = t663;
    *(uint8_t*)0x7fff001fef62 = t664;
    *(uint8_t*)0x7fff001fef61 = t665;
    *(uint64_t*)0x7fff001fef60 = v7671;

    // 0x1416334c7: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8033;

    // 0x1416334cf: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7713;

    // 0x1416334d7: adc eax, 0
    *(bytes<0>*)<sym> = t666;

    // 0x1416334da: sub eax, r10d
    *(bytes<0>*)<sym> = t667;

    // 0x1416334e0: add eax, 0xff8a5415
    *(bytes<0>*)<sym> = t668;

    // 0x14163350e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t669;
    *(uint8_t*)0x7fff001fefb6 = t670;
    *(uint8_t*)0x7fff001fefb5 = t671;
    *(uint8_t*)0x7fff001fefb4 = t672;
    *(uint8_t*)0x7fff001fefb3 = t673;
    *(uint8_t*)0x7fff001fefb2 = t674;
    *(uint8_t*)0x7fff001fefb1 = t675;
    *(uint64_t*)0x7fff001fefb0 = v8159;

    // 0x14163353c: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8201;

    // 0x141633544: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8188;

    // 0x1416335bf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t676;
    *(uint8_t*)0x7fff001fefde = t677;
    *(uint8_t*)0x7fff001fefdd = t678;
    *(uint8_t*)0x7fff001fefdc = t679;
    *(uint8_t*)0x7fff001fefdb = t680;
    *(uint8_t*)0x7fff001fefda = t681;
    *(uint8_t*)0x7fff001fefd9 = t682;
    *(uint64_t*)0x7fff001fefd8 = v8339;

    // 0x1403d6ea5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x1403d6eaa;

    // 0x1403d6eb2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x6e;
    *(uint64_t*)0x7fff001feff8 = 0x1403d6eb6;

    // 0x9b2435154ac05964: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t683;
    *(uint8_t*)0x9b2435154ac05964 = t683;

    // 0x9b2435154ac05966: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t684;
    *(uint8_t*)0x9b2435154ac05964 = t684;

    // 0x9b2435154ac05968: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t685;
    *(uint8_t*)0x9b2435154ac05964 = t685;

    // 0x9b2435154ac0596a: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t686;
    *(uint8_t*)0x9b2435154ac05964 = t686;

    // 0x9b2435154ac0596c: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t687;
    *(uint8_t*)0x9b2435154ac05964 = t687;

    // 0x9b2435154ac0596e: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t688;
    *(uint8_t*)0x9b2435154ac05964 = t688;

    // 0x9b2435154ac05970: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t689;
    *(uint8_t*)0x9b2435154ac05964 = t689;

    // 0x9b2435154ac05972: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t690;
    *(uint8_t*)0x9b2435154ac05964 = t690;

    // 0x9b2435154ac05974: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t691;
    *(uint8_t*)0x9b2435154ac05964 = t691;

    // 0x9b2435154ac05976: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t692;
    *(uint8_t*)0x9b2435154ac05964 = t692;

    // 0x9b2435154ac05978: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t693;
    *(uint8_t*)0x9b2435154ac05964 = t693;

    // 0x9b2435154ac0597a: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t694;
    *(uint8_t*)0x9b2435154ac05964 = t694;

    // 0x9b2435154ac0597c: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t695;
    *(uint8_t*)0x9b2435154ac05964 = t695;

    // 0x9b2435154ac0597e: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t696;
    *(uint8_t*)0x9b2435154ac05964 = t696;

    // 0x9b2435154ac05980: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t697;
    *(uint8_t*)0x9b2435154ac05964 = t697;

    // 0x9b2435154ac05982: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t698;
    *(uint8_t*)0x9b2435154ac05964 = t698;

    // 0x9b2435154ac05984: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t699;
    *(uint8_t*)0x9b2435154ac05964 = t699;

    // 0x9b2435154ac05986: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t700;
    *(uint8_t*)0x9b2435154ac05964 = t700;

    // 0x9b2435154ac05988: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t701;
    *(uint8_t*)0x9b2435154ac05964 = t701;

    // 0x9b2435154ac0598a: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t702;
    *(uint8_t*)0x9b2435154ac05964 = t702;

    // 0x9b2435154ac0598c: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t703;
    *(uint8_t*)0x9b2435154ac05964 = t703;

    // 0x9b2435154ac0598e: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t704;
    *(uint8_t*)0x9b2435154ac05964 = t704;

    // 0x9b2435154ac05990: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t705;
    *(uint8_t*)0x9b2435154ac05964 = t705;

    // 0x9b2435154ac05992: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t706;
    *(uint8_t*)0x9b2435154ac05964 = t706;

    // 0x9b2435154ac05994: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t707;
    *(uint8_t*)0x9b2435154ac05964 = t707;

    // 0x9b2435154ac05996: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t708;
    *(uint8_t*)0x9b2435154ac05964 = t708;

    // 0x9b2435154ac05998: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t709;
    *(uint8_t*)0x9b2435154ac05964 = t709;

    // 0x9b2435154ac0599a: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t710;
    *(uint8_t*)0x9b2435154ac05964 = t710;

    // 0x9b2435154ac0599c: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t711;
    *(uint8_t*)0x9b2435154ac05964 = t711;

    // 0x9b2435154ac0599e: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t712;
    *(uint8_t*)0x9b2435154ac05964 = t712;

    // 0x9b2435154ac059a0: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t713;
    *(uint8_t*)0x9b2435154ac05964 = t713;

    // 0x9b2435154ac059a2: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t714;
    *(uint8_t*)0x9b2435154ac05964 = t714;

    // 0x9b2435154ac059a4: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t715;
    *(uint8_t*)0x9b2435154ac05964 = t715;

    // 0x9b2435154ac059a6: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t716;
    *(uint8_t*)0x9b2435154ac05964 = t716;

    // 0x9b2435154ac059a8: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t717;
    *(uint8_t*)0x9b2435154ac05964 = t717;

    // 0x9b2435154ac059aa: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t718;
    *(uint8_t*)0x9b2435154ac05964 = t718;

    // 0x9b2435154ac059ac: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t719;
    *(uint8_t*)0x9b2435154ac05964 = t719;

    // 0x9b2435154ac059ae: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t720;
    *(uint8_t*)0x9b2435154ac05964 = t720;

    // 0x9b2435154ac059b0: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t721;
    *(uint8_t*)0x9b2435154ac05964 = t721;

    // 0x9b2435154ac059b2: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t722;
    *(uint8_t*)0x9b2435154ac05964 = t722;

    // 0x9b2435154ac059b4: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t723;
    *(uint8_t*)0x9b2435154ac05964 = t723;

    // 0x9b2435154ac059b6: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t724;
    *(uint8_t*)0x9b2435154ac05964 = t724;

    // 0x9b2435154ac059b8: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = t725;
    *(uint8_t*)0x9b2435154ac05964 = t725;
```
