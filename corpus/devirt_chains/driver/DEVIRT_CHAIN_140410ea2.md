# Devirtualized pseudocode — chain driver_140410ea2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410ea2` |
| seed | `0x8e3550a3b4b45049` |
| insns_emulated | `1453` |
| expected_insns | `1392` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14043594e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1264 |
| raw mem_writes | 1729 |
| stmts after lifting | 2993 |
| constant-only writes before fold | 1355 |
| constant-only writes after fold  | 1355 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 934 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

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
    t1 = (v3180 - v2885)
    t2 = (v3172 - v3190)
    t3 = (v3202 + v3194)
    t4 = (v3190 + v2885)
    t5 = (v3387 ^ v3385)
    t6 = (v3389 * v3385)
    t7 = (v3400 >> 0x3c)
    t8 = (v3409 >> 0x20)
    t9 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t10 = (v3438 ^ v3436)
   t11 = (v3440 * v3436)
   t12 = (v3451 >> 0x3c)
   t13 = (v3460 >> 0x20)
   t14 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
   t15 = (v3418 ^ v3396)
   t16 = (v3476 * v3385)
   t17 = (v3469 ^ v3447)
   t18 = (v3487 * v3436)
   t19 = (v3483 ^ v3494)
   t20 = (v3505 + v3498)
   t21 = (v3517 ^ v3515)
   t22 = (v3519 * v3515)
   t23 = (v3530 >> 0x3c)
   t24 = (v3539 >> 0x20)
   t25 = (v3541 >> (zext<64>(extract<7:0>(v3532)) & 0x3f))
   t26 = (v3548 ^ v3526)
   t27 = (v3555 * v3515)
   t28 = (v3562 ^ v3494)
   t29 = (v3573 ^ v3566)
   t30 = (v3584 ^ v3582)
   t31 = (v3586 * v3582)
   t32 = (v3597 >> 0x3c)
   t33 = (v3606 >> 0x20)
   t34 = (v3608 >> (zext<64>(extract<7:0>(v3599)) & 0x3f))
   t35 = (v3615 ^ v3593)
   t36 = (v3622 * v3582)
   t37 = (v3629 ^ v3494)
   t38 = (v3640 ^ v3633)
   t39 = (v3642 | v3575)
   t40 = concat(0x0, ((v3678 == 1) ? 0x1 : 0x0))
   t41 = (v2943 ^ v3682)
   t42 = (v3684 * v3682)
   t43 = (v3695 >> 0x3c)
   t44 = (v3704 >> 0x20)
   t45 = (v3706 >> (zext<64>(extract<7:0>(v3697)) & 0x3f))
   t46 = (v3713 ^ v3691)
   t47 = (v3720 * v3682)
   t48 = (v3727 ^ v3494)
   t49 = concat(0x0, ((v3753 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3757)
   t51 = (v3758 * v3507)
   t52 = (v3792 ^ v3788)
   t53 = (v3794 * v3788)
   t54 = (v3805 >> 0x3c)
   t55 = (v3814 >> 0x20)
   t56 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t57 = (v3832 ^ v3830)
   t58 = (v3836 * v3830)
   t59 = (v3847 >> 0x3c)
   t60 = (v3856 >> 0x20)
   t61 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t62 = (v3823 ^ v3801)
   t63 = (v3872 * v3788)
   t64 = (v3865 ^ v3843)
   t65 = (v3883 * v3830)
   t66 = (v3890 ^ v3879)
   t67 = (v3901 ^ v3894)
   t68 = (v3912 ^ v3910)
   t69 = (v3914 * v3910)
   t70 = (v3925 >> 0x3c)
   t71 = (v3934 >> 0x20)
   t72 = (v3936 >> (zext<64>(extract<7:0>(v3927)) & 0x3f))
   t73 = (v3943 ^ v3921)
   t74 = (v3950 * v3910)
   t75 = (v3957 ^ v3879)
   t76 = (v3968 ^ v3961)
   t77 = (v3997 - v3765)
   t78 = (v3970 | v3903)
   t79 = concat(0x0, ((v4016 == 1) ? 0x1 : 0x0))
   t80 = (v4022 ^ v4020)
   t81 = (v4024 * v4020)
   t82 = (v4035 >> 0x3c)
   t83 = (v4044 >> 0x20)
   t84 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
   t85 = (v4053 ^ v4031)
   t86 = (v4073 * v4020)
   t87 = concat(0x0, (0x1 & ((v4016 == 1) ? 0x1 : 0x0)))
   t88 = (v4080 ^ v3879)
   t89 = concat(0x0, ((v4113 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4124)
   t91 = (v4129 ^ v4127)
   t92 = (v4133 * v4127)
   t93 = (v4144 >> 0x3c)
   t94 = (v4153 >> 0x20)
   t95 = (v4155 >> (zext<64>(extract<7:0>(v4146)) & 0x3f))
   t96 = zext<?>(v4169)
   t97 = (v4162 ^ v4140)
   t98 = (v4188 * v4127)
   t99 = (v4195 ^ v3879)
  t100 = (v4007 + v3765)
  t101 = (v4225 - v4217)
  t102 = (v4235 + v4227)
  t103 = (v4237 * v4170)
  t104 = (v4245 + v4217)
  t105 = (v4453 - v4249)
  t106 = (v4677 - v4249)
  t107 = (v4679 - v4476)
  t108 = (v4699 ^ v4695)
  t109 = (v4701 * v4695)
  t110 = (v4712 >> 0x3c)
  t111 = (v4721 >> 0x20)
  t112 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
  t113 = (v4737 + v4687)
  t114 = (v4730 ^ v4708)
  t115 = (v4747 * v4695)
  t116 = (v4760 ^ v4758)
  t117 = (v4762 * v4758)
  t118 = (v4773 >> 0x3c)
  t119 = (v4782 >> 0x20)
  t120 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
  t121 = (v4791 ^ v4769)
  t122 = (v4798 * v4758)
  t123 = (v4754 ^ v4805)
  t124 = (v4816 ^ v4809)
  t125 = (v4827 ^ v4825)
  t126 = (v4829 * v4825)
  t127 = (v4840 >> 0x3c)
  t128 = (v4849 >> 0x20)
  t129 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
  t130 = (v4858 ^ v4836)
  t131 = (v4865 * v4825)
  t132 = (v4872 ^ v4805)
  t133 = (v4883 ^ v4876)
  t134 = (v4907 + v4249)
  t135 = (v4917 - v4909)
  t136 = (v4885 | v4818)
  t137 = concat(extract<63:8>(v4818), ((v4949 == 1) ? 0x1 : 0x0))
  t138 = (v4955 ^ v4953)
  t139 = (v4957 * v4953)
  t140 = (v4968 >> 0x3c)
  t141 = (v4977 >> 0x20)
  t142 = (v4979 >> (zext<64>(extract<7:0>(v4970)) & 0x3f))
  t143 = concat(extract<63:8>(v4818), 0x0)
  t144 = (v4986 ^ v4964)
  t145 = (v5000 * v4953)
  t146 = (v5007 ^ v4805)
  t147 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
  t148 = (v5041 ^ v5039)
  t149 = (v5043 * v5039)
  t150 = (v5054 >> 0x3c)
  t151 = (v5063 >> 0x20)
  t152 = (v5065 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
  t153 = (v5072 ^ v5050)
  t154 = (v5090 * v5039)
  t155 = (v5097 ^ v4805)
  t156 = (v5108 - v4249)
  t157 = (v5110 - v4476)
  t158 = (v5142 + v5134)
  t159 = (v4909 + v2805)
  t160 = (v5160 + v5172)
  t161 = (v5210 - v5203)
  t162 = (v5220 + v5212)
  t163 = (v5232 + v5305)
  t164 = (v5343 - v5341)
  t165 = (v5353 | v4170)
  t166 = (v5362 * v5355)
  t167 = (v5370 * v5355)
  t168 = (v5355 | v5393)
  t169 = (v5404 * v5345)
  t170 = (v5341 + v5411)
  t171 = (v5417 - v5411)
  t172 = (v5345 - v5411)
  t173 = (v5649 + v4199)
  t174 = (v5651 * v4170)
  t175 = (v5663 + v5659)
  t176 = (v5665 + v5669)
  t177 = (v5271 - v5671)
  t178 = (v5687 + v5679)
  t179 = (v5101 - v5669)
  t180 = (v5697 - v5705)
  t181 = (v5717 + v5709)
  t182 = (v5659 + v5667)
  t183 = (v5727 + v5705)
  t184 = (v5747 + v5755)
  t185 = (v5757 + 0xd77a9)
  t186 = (v5825 + v5827)
  t187 = (v5827 - v5837)
  t188 = (v5849 + v5841)
  t189 = (v5863 + v5871)
  t190 = (v5873 + 0xc2b2)
  t191 = (v5364 + v5663)
  t192 = (v5893 + v5837)
  t193 = (v5925 + v5917)
  t194 = (v5927 + v5182)
  t195 = (v5317 + v5955)
  t196 = zext<?>(v6041)
  t197 = zext<?>(v6102)
  t198 = zext<?>(v6193)
  t199 = zext<?>(v6254)
  t200 = zext<?>(v6285)
  t201 = zext<?>(v6316)
  t202 = zext<?>(v6497)
  t203 = zext<?>(v6588)
  t204 = zext<?>(v6649)
  t205 = zext<?>(v6740)
  t206 = (v5961 + v5955)
  t207 = (v6763 & 0xfffffffffffffff0)
  t208 = (v6774 - 0x8)
  t209 = (v6793 + v6791)
  t210 = (v6814 + v6791)
  t211 = (v6795 + 0x140003dc3)
  t212 = (v6843 + v6835)
  t213 = (v6781 - 0x8)
  t214 = (v6855 - 0xa8)
  t215 = concat(0x0, (((~(v6947) & ~(v6951)) == 1) ? 0x1 : 0x0))
  t216 = (0xffffffffffffff58 + v6867)
  t217 = (v6959 - v6957)
  t218 = (v6969 ^ v6920)
  t219 = (v6971 + v6961)
  t220 = (v6986 + v6978)
  t221 = (v6988 * v6955)
  t222 = (v7052 ^ v6920)
  t223 = (v7061 + v7054)
  t224 = (v7071 ^ v6920)
  t225 = (v7080 + v7073)
  t226 = (v7063 + v6961)
  t227 = (v7090 * v6955)
  t228 = (v7107 ^ v6920)
  t229 = (v7116 - v6957)
  t230 = (v7131 + v7109)
  t231 = (v7147 + v7139)
  t232 = (v7149 * v6955)
  t233 = (v7063 + v6918)
  t234 = concat(extract<63:8>(v7161), ((v7195 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((~(v7214) & ~(v7218)) == 1) ? 0x1 : 0x0))
  t236 = (v7235 ^ v6920)
  t237 = (v7237 + v6961)
  t238 = (v7252 - v6957)
  t239 = (v7254 * v7222)
  t240 = (v7244 - v7262)
  t241 = (v7274 + v7266)
  t242 = (v7295 ^ v6920)
  t243 = (v7304 ^ v6920)
  t244 = (v7306 + v7118)
  t245 = (v7313 - v7297)
  t246 = (v7329 + v7321)
  t247 = (v7339 + v7297)
  t248 = (v7331 * v6955)
  t249 = (v7341 + v7351)
  t250 = (v7262 + v6957)
  t251 = (v7371 ^ v6920)
  t252 = (v6957 - v6918)
  t253 = (v7391 - v7373)
  t254 = (v7407 + v7399)
  t255 = concat(extract<63:8>(v7161), (((v7195 == 1) ? 0x1 : 0x0) | (((~(v6947) & ~(v6951)) == 1) ? 0x1 : 0x0)))
  t256 = zext<?>(v7436)
  t257 = (v7437 * v7409)
  t258 = (v7373 + v6918)
  t259 = (v7443 + v7439)
  t260 = (v7461 ^ v7459)
  t261 = (v7463 * v7459)
  t262 = (v7474 >> 0x3c)
  t263 = (v7483 >> 0x20)
  t264 = (v7485 >> (zext<64>(extract<7:0>(v7476)) & 0x3f))
  t265 = (v7512 ^ v7510)
  t266 = (v7514 * v7510)
  t267 = (v7525 >> 0x3c)
  t268 = (v7534 >> 0x20)
  t269 = (v7536 >> (zext<64>(extract<7:0>(v7527)) & 0x3f))
  t270 = (v7492 ^ v7470)
  t271 = (v7550 * v7459)
  t272 = (v7543 ^ v7521)
  t273 = (v7561 * v7510)
  t274 = (v7557 ^ v7568)
  t275 = (v7579 + v7572)
  t276 = (v7591 ^ v7589)
  t277 = (v7593 * v7589)
  t278 = (v7604 >> 0x3c)
  t279 = (v7613 >> 0x20)
  t280 = (v7615 >> (zext<64>(extract<7:0>(v7606)) & 0x3f))
  t281 = (v7622 ^ v7600)
  t282 = (v7629 * v7589)
  t283 = (v7636 ^ v7568)
  t284 = (v7647 ^ v7640)
  t285 = (v7658 ^ v7656)
  t286 = (v7660 * v7656)
  t287 = (v7671 >> 0x3c)
  t288 = (v7680 >> 0x20)
  t289 = (v7682 >> (zext<64>(extract<7:0>(v7673)) & 0x3f))
  t290 = (v7689 ^ v7667)
  t291 = (v7696 * v7656)
  t292 = (v7703 ^ v7568)
  t293 = (v7714 ^ v7707)
  t294 = (v7723 * v7349)
  t295 = (v7716 | v7649)
  t296 = concat(0x0, ((v7752 == 1) ? 0x1 : 0x0))
  t297 = (v7015 ^ v7756)
  t298 = (v7758 * v7756)
  t299 = (v7769 >> 0x3c)
  t300 = (v7778 >> 0x20)
  t301 = (v7780 >> (zext<64>(extract<7:0>(v7771)) & 0x3f))
  t302 = (v7787 ^ v7765)
  t303 = (v7794 * v7756)
  t304 = (v7801 ^ v7568)
  t305 = concat(0x0, ((v7827 == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v7831)
  t307 = (v7832 * v7581)
  t308 = concat(0x0, (((~(v7854) & ~(v7858)) == 1) ? 0x1 : 0x0))
  t309 = (v7866 ^ v7862)
  t310 = (v7868 * v7862)
  t311 = (v7879 >> 0x3c)
  t312 = (v7888 >> 0x20)
  t313 = (v7890 >> (zext<64>(extract<7:0>(v7881)) & 0x3f))
  t314 = (v7906 ^ v7904)
  t315 = (v7910 * v7904)
  t316 = (v7921 >> 0x3c)
  t317 = (v7930 >> 0x20)
  t318 = (v7932 >> (zext<64>(extract<7:0>(v7923)) & 0x3f))
  t319 = (v7897 ^ v7875)
  t320 = (v7946 * v7862)
  t321 = (v7939 ^ v7917)
  t322 = (v7957 * v7904)
  t323 = (v7964 ^ v7953)
  t324 = (v7975 ^ v7968)
  t325 = (v7986 ^ v7984)
  t326 = (v7988 * v7984)
  t327 = (v7999 >> 0x3c)
  t328 = (v8008 >> 0x20)
  t329 = (v8010 >> (zext<64>(extract<7:0>(v8001)) & 0x3f))
  t330 = (v8017 ^ v7995)
  t331 = (v8024 * v7984)
  t332 = (v8031 ^ v7953)
  t333 = (v8042 ^ v8035)
  t334 = zext<?>(v8051)
  t335 = zext<?>(v8054)
  t336 = (v8073 - v7839)
  t337 = (v8075 * v8055)
  t338 = (v8044 | v7977)
  t339 = concat(extract<63:8>(v8055), ((v8092 == 1) ? 0x1 : 0x0))
  t340 = (v8098 ^ v8096)
  t341 = (v8100 * v8096)
  t342 = (v8111 >> 0x3c)
  t343 = (v8120 >> 0x20)
  t344 = (v8122 >> (zext<64>(extract<7:0>(v8113)) & 0x3f))
  t345 = (v8129 ^ v8107)
  t346 = (v8149 * v8096)
  t347 = concat(0x0, ((((~(v7854) & ~(v7858)) == 1) ? 0x1 : 0x0) & ((v8092 == 1) ? 0x1 : 0x0)))
  t348 = (v8156 ^ v7953)
  t349 = concat(0x0, ((v8189 == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v8200)
  t351 = (v8205 ^ v8203)
  t352 = (v8209 * v8203)
  t353 = (v8220 >> 0x3c)
  t354 = (v8229 >> 0x20)
  t355 = (v8231 >> (zext<64>(extract<7:0>(v8222)) & 0x3f))
  t356 = zext<?>(v8245)
  t357 = (v8238 ^ v8216)
  t358 = (v8264 * v8203)
  t359 = (v8271 ^ v7953)
  t360 = (v8083 + v7839)
  t361 = (v8301 - v8293)
  t362 = (v8311 + v8303)
  t363 = (v8313 * v8246)
  t364 = (v8321 + v8293)
  t365 = (v8335 ^ v8333)
  t366 = (v8337 * v8333)
  t367 = (v8348 >> 0x3c)
  t368 = (v8357 >> 0x20)
  t369 = (v8359 >> (zext<64>(extract<7:0>(v8350)) & 0x3f))
  t370 = (v8366 ^ v8344)
  t371 = (v8382 ^ v8380)
  t372 = (v8384 * v8380)
  t373 = (v8395 >> 0x3c)
  t374 = (v8404 >> 0x20)
  t375 = (v8406 >> (zext<64>(extract<7:0>(v8397)) & 0x3f))
  t376 = (v8373 * v8333)
  t377 = (v8413 ^ v8391)
  t378 = (v8424 * v8380)
  t379 = (v8420 ^ v8431)
  t380 = (v8444 ^ v8442)
  t381 = (v8446 * v8442)
  t382 = (v8457 >> 0x3c)
  t383 = (v8466 >> 0x20)
  t384 = (v8468 >> (zext<64>(extract<7:0>(v8459)) & 0x3f))
  t385 = (v8482 ^ v8435)
  t386 = (v8475 ^ v8453)
  t387 = (v8491 * v8442)
  t388 = (v8498 ^ v8431)
  t389 = (v8509 ^ v8502)
  t390 = zext<?>(v8518)
  t391 = concat(extract<63:8>(v8519), (extract<7:0>(v6920) & (((~(v7214) & ~(v7218)) == 1) ? 0x1 : 0x0)))
  t392 = (v8530 - v8325)
  t393 = zext<?>(v8541)
  t394 = (v8532 * v8542)
  t395 = (v8511 | v8484)
  t396 = concat(extract<63:8>(v8559), ((v8564 == 1) ? 0x1 : 0x0))
  t397 = concat(extract<63:8>(v8559), (((v8564 == 1) ? 0x1 : 0x0) & (((~(v7214) & ~(v7218)) == 1) ? 0x1 : 0x0)))
  t398 = (v8590 ^ v8575)
  t399 = (v8592 * v8575)
  t400 = (v8603 >> 0x3c)
  t401 = (v8612 >> 0x20)
  t402 = (v8614 >> (zext<64>(extract<7:0>(v8605)) & 0x3f))
  t403 = (v8621 ^ v8599)
  t404 = (v8628 * v8575)
  t405 = (v8635 ^ v8431)
  t406 = concat(0x0, ((v8661 == 1) ? 0x1 : 0x0))
  t407 = (v8669 ^ v8667)
  t408 = (v8671 * v8667)
  t409 = (v8682 >> 0x3c)
  t410 = (v8691 >> 0x20)
  t411 = (v8693 >> (zext<64>(extract<7:0>(v8684)) & 0x3f))
  t412 = zext<?>(v8708)
  t413 = zext<?>(v8711)
  t414 = (v8700 ^ v8678)
  t415 = (v8730 * v8667)
  t416 = (v8737 ^ v8431)
  t417 = (v8759 - v8325)
  t418 = (v8761 - v8555)
  t419 = (v8781 ^ v8777)
  t420 = (v8783 * v8777)
  t421 = (v8794 >> 0x3c)
  t422 = (v8803 >> 0x20)
  t423 = (v8805 >> (zext<64>(extract<7:0>(v8796)) & 0x3f))
  t424 = (v8819 + v8769)
  t425 = (v8812 ^ v8790)
  t426 = (v8829 * v8777)
  t427 = (v8842 ^ v8840)
  t428 = (v8844 * v8840)
  t429 = (v8855 >> 0x3c)
  t430 = (v8864 >> 0x20)
  t431 = (v8866 >> (zext<64>(extract<7:0>(v8857)) & 0x3f))
  t432 = (v8873 ^ v8851)
  t433 = (v8880 * v8840)
  t434 = (v8836 ^ v8887)
  t435 = (v8898 ^ v8891)
  t436 = (v8909 ^ v8907)
  t437 = (v8911 * v8907)
  t438 = (v8922 >> 0x3c)
  t439 = (v8931 >> 0x20)
  t440 = (v8933 >> (zext<64>(extract<7:0>(v8924)) & 0x3f))
  t441 = (v8940 ^ v8918)
  t442 = (v8947 * v8907)
  t443 = (v8954 ^ v8887)
  t444 = (v8965 ^ v8958)
  t445 = (v8821 * v8712)
  t446 = zext<?>(v8978)
  t447 = concat(extract<63:8>(v8979), (extract<7:0>(v6920) & (((~(v6947) & ~(v6951)) == 1) ? 0x1 : 0x0)))
  t448 = (v8555 + v8974)
  t449 = (v8990 + v8325)
  t450 = (v9000 - v8992)
  t451 = zext<?>(v9011)
  t452 = (v9002 * v9012)
  t453 = (v8967 | v8900)
  t454 = concat(extract<63:8>(v8900), ((v9034 == 1) ? 0x1 : 0x0))
  t455 = (v9040 ^ v9038)
  t456 = (v9042 * v9038)
  t457 = (v9053 >> 0x3c)
  t458 = (v9062 >> 0x20)
  t459 = (v9064 >> (zext<64>(extract<7:0>(v9055)) & 0x3f))
  t460 = concat(extract<63:8>(v8900), (((v9034 == 1) ? 0x1 : 0x0) & (((~(v6947) & ~(v6951)) == 1) ? 0x1 : 0x0)))
  t461 = (v9071 ^ v9049)
  t462 = (v9085 * v9038)
  t463 = (v9092 ^ v8887)
  t464 = concat(0x0, ((v9118 == 1) ? 0x1 : 0x0))
  t465 = (v9126 ^ v9124)
  t466 = (v9128 * v9124)
  t467 = (v9139 >> 0x3c)
  t468 = (v9148 >> 0x20)
  t469 = (v9150 >> (zext<64>(extract<7:0>(v9141)) & 0x3f))
  t470 = zext<?>(v9165)
  t471 = zext<?>(v9170)
  t472 = (v9157 ^ v9135)
  t473 = (v9178 * v9124)
  t474 = (v9185 ^ v8887)
  t475 = (v9196 - v8325)
  t476 = (v9198 - v8555)
  t477 = (v9206 - v8974)
  t478 = (v9214 - v9025)
  t479 = (v9230 + v9222)
  t480 = (v8992 + v6877)
  t481 = (v9240 + v9025)
  t482 = (v9232 * v9171)
  t483 = (v9248 + v9260)
  t484 = (v9262 + v9256)
  t485 = (v9289 ^ v6920)
  t486 = (v9298 - v9291)
  t487 = (v9308 + v9300)
  t488 = (v9318 + v9291)
  t489 = (v9328 ^ v6920)
  t490 = (v9337 ^ v6920)
  t491 = (v9357 ^ v6920)
  t492 = zext<?>(v9366)
  t493 = concat(extract<63:8>(v9367), ~(extract<7:0>(v6920)))
  t494 = concat(extract<63:8>(v9367), (~(extract<7:0>(v6920)) | ((v6926 == 1) ? 0x1 : 0x0)))
  t495 = zext<?>(v9379)
  t496 = zext<?>(v9382)
  t497 = (v9383 | v9171)
  t498 = (v9310 * v9390)
  t499 = (v9320 + v9397)
  t500 = (v9445 | v8246)
  t501 = (v9454 * v9447)
  t502 = (v9462 * v9447)
  t503 = (v9447 | v9485)
  t504 = (v9487 | v9494)
  t505 = (v9496 * v9437)
  t506 = (v9509 - v9503)
  t507 = (v9437 - v9503)
  t508 = (v9525 * v9541)
  t509 = (v9517 + v9543)
  t510 = (v9533 - v9543)
  t511 = (v9555 * v9171)
  t512 = (v9563 + v9547)
  t513 = (v9590 - v9330)
  t514 = (v9606 + v9598)
  t515 = (v9608 * v9390)
  t516 = (v9330 + v9588)
  t517 = (v9628 + v9620)
  t518 = (v9630 + v9616)
  t519 = (v9657 - v9659)
  t520 = (v9669 + v9661)
  t521 = (v9485 | v9494)
  t522 = (v9671 * v9679)
  t523 = (v9686 + v9659)
  t524 = (v9698 - v9690)
  t525 = (v9708 + v9690)
  t526 = (v9700 * v9171)
  t527 = (v9710 + v9718)
  t528 = (v9741 + v8275)
  t529 = (v9743 * v8246)
  t530 = (v9755 + v9757)
  t531 = (v9755 + v9751)
  t532 = (v9757 + v9761)
  t533 = (v9359 - v9763)
  t534 = (v9779 + v9771)
  t535 = (v9189 - v9761)
  t536 = (v9781 * v9679)
  t537 = (v9789 - v9797)
  t538 = (v9809 + v9801)
  t539 = (v9751 + v9759)
  t540 = (v9819 + v9797)
  t541 = (v9811 * v9171)
  t542 = (v9827 + v9835)
  t543 = (v9839 + v9847)
  t544 = (v9849 + 0xd77a9)
  t545 = (v9876 + v8741)
  t546 = (v9878 * v9494)
  t547 = (v9759 + v9847)
  t548 = (v9890 + v9886)
  t549 = (v9917 + v9919)
  t550 = (v9921 * v9679)
  t551 = (v9919 - v9929)
  t552 = (v9941 + v9933)
  t553 = (v9943 * v9541)
  t554 = (v9933 - v9951)
  t555 = (v9955 + v9963)
  t556 = (v9965 + 0xc2b2)
  t557 = (v9973 * v9171)
  t558 = (v9456 + v9755)
  t559 = (v9985 + v9929)
  t560 = (v9993 + v9951)
  t561 = (v10001 + v9981)
  t562 = (v10017 + v10009)
  t563 = (v10019 + v9270)
  t564 = (v6869 + 0xa8)
  t565 = (v10035 + 0x8)
  t566 = (v10047 - 0x8)
  t567 = (v10049 + 0x8)
  t568 = (0x1c0 + v10124)
  t569 = (v10125 + 0x8)
  t570 = extract<63:56>(v2048)
  t571 = extract<55:48>(v2048)
  t572 = extract<47:40>(v2048)
  t573 = extract<39:32>(v2048)
  t574 = extract<31:24>(v2048)
  t575 = extract<23:16>(v2048)
  t576 = extract<15:8>(v2048)
  t577 = extract<63:56>(v2050)
  t578 = extract<55:48>(v2050)
  t579 = extract<47:40>(v2050)
  t580 = extract<39:32>(v2050)
  t581 = extract<31:24>(v2050)
  t582 = extract<23:16>(v2050)
  t583 = extract<15:8>(v2050)
  t584 = extract<63:56>(v2054)
  t585 = extract<55:48>(v2054)
  t586 = extract<47:40>(v2054)
  t587 = extract<39:32>(v2054)
  t588 = extract<31:24>(v2054)
  t589 = extract<23:16>(v2054)
  t590 = extract<15:8>(v2054)
  t591 = extract<63:56>(v2058)
  t592 = extract<55:48>(v2058)
  t593 = extract<47:40>(v2058)
  t594 = extract<39:32>(v2058)
  t595 = extract<31:24>(v2058)
  t596 = extract<23:16>(v2058)
  t597 = extract<15:8>(v2058)
  t598 = extract<63:56>(v2056)
  t599 = extract<55:48>(v2056)
  t600 = extract<47:40>(v2056)
  t601 = extract<39:32>(v2056)
  t602 = extract<31:24>(v2056)
  t603 = extract<23:16>(v2056)
  t604 = extract<15:8>(v2056)
  t605 = extract<63:56>(v2051)
  t606 = extract<55:48>(v2051)
  t607 = extract<47:40>(v2051)
  t608 = extract<39:32>(v2051)
  t609 = extract<31:24>(v2051)
  t610 = extract<23:16>(v2051)
  t611 = extract<15:8>(v2051)
  t612 = extract<63:56>(v2053)
  t613 = extract<55:48>(v2053)
  t614 = extract<47:40>(v2053)
  t615 = extract<39:32>(v2053)
  t616 = extract<31:24>(v2053)
  t617 = extract<23:16>(v2053)
  t618 = extract<15:8>(v2053)
  t619 = extract<63:56>(v2055)
  t620 = extract<55:48>(v2055)
  t621 = extract<47:40>(v2055)
  t622 = extract<39:32>(v2055)
  t623 = extract<31:24>(v2055)
  t624 = extract<23:16>(v2055)
  t625 = extract<15:8>(v2055)
  t626 = extract<63:56>(v2057)
  t627 = extract<55:48>(v2057)
  t628 = extract<47:40>(v2057)
  t629 = extract<39:32>(v2057)
  t630 = extract<31:24>(v2057)
  t631 = extract<23:16>(v2057)
  t632 = extract<15:8>(v2057)
  t633 = extract<63:56>(v2403)
  t634 = extract<55:48>(v2403)
  t635 = extract<47:40>(v2403)
  t636 = extract<39:32>(v2403)
  t637 = extract<31:24>(v2403)
  t638 = extract<23:16>(v2403)
  t639 = extract<15:8>(v2403)
  t640 = extract<63:56>(v2059)
  t641 = extract<55:48>(v2059)
  t642 = extract<47:40>(v2059)
  t643 = extract<39:32>(v2059)
  t644 = extract<31:24>(v2059)
  t645 = extract<23:16>(v2059)
  t646 = extract<15:8>(v2059)
  t647 = extract<63:56>(v2049)
  t648 = extract<55:48>(v2049)
  t649 = extract<47:40>(v2049)
  t650 = extract<39:32>(v2049)
  t651 = extract<31:24>(v2049)
  t652 = extract<23:16>(v2049)
  t653 = extract<15:8>(v2049)
  t654 = extract<63:56>(v2818)
  t655 = extract<55:48>(v2818)
  t656 = extract<47:40>(v2818)
  t657 = extract<39:32>(v2818)
  t658 = extract<31:24>(v2818)
  t659 = extract<23:16>(v2818)
  t660 = extract<15:8>(v2818)
  t661 = extract<63:56>(v2831)
  t662 = extract<55:48>(v2831)
  t663 = extract<47:40>(v2831)
  t664 = extract<39:32>(v2831)
  t665 = extract<31:24>(v2831)
  t666 = extract<23:16>(v2831)
  t667 = extract<15:8>(v2831)
  t668 = extract<63:56>(v2844)
  t669 = extract<55:48>(v2844)
  t670 = extract<47:40>(v2844)
  t671 = extract<39:32>(v2844)
  t672 = extract<31:24>(v2844)
  t673 = extract<23:16>(v2844)
  t674 = extract<15:8>(v2844)
  t675 = extract<63:56>(v3204)
  t676 = extract<55:48>(v3204)
  t677 = extract<47:40>(v3204)
  t678 = extract<39:32>(v3204)
  t679 = extract<31:24>(v3204)
  t680 = extract<23:16>(v3204)
  t681 = extract<15:8>(v3204)
  t682 = (v3731 - v3738)
  t683 = (extract<31:0>(v3755) & extract<31:0>(v3680))
  t684 = (v4091 - v4098)
  t685 = (0x1 & ((v4016 == 1) ? 0x1 : 0x0))
  t686 = zext<?>(v4123)
  t687 = (extract<31:0>(v4121) & v4124)
  t688 = extract<63:56>(v4170)
  t689 = extract<55:48>(v4170)
  t690 = extract<47:40>(v4170)
  t691 = extract<39:32>(v4170)
  t692 = extract<31:24>(v4169)
  t693 = extract<23:16>(v4169)
  t694 = extract<15:8>(v4169)
  t695 = extract<63:56>(v4199)
  t696 = extract<55:48>(v4199)
  t697 = extract<47:40>(v4199)
  t698 = extract<39:32>(v4199)
  t699 = extract<31:24>(v4199)
  t700 = extract<23:16>(v4199)
  t701 = extract<15:8>(v4199)
  t702 = (v5011 - v5018)
  t703 = extract<63:56>(v5182)
  t704 = extract<55:48>(v5182)
  t705 = extract<47:40>(v5182)
  t706 = extract<39:32>(v5182)
  t707 = extract<31:24>(v5182)
  t708 = extract<23:16>(v5182)
  t709 = extract<15:8>(v5182)
  t710 = extract<63:56>(v5309)
  t711 = extract<55:48>(v5309)
  t712 = extract<47:40>(v5309)
  t713 = extract<39:32>(v5309)
  t714 = extract<31:24>(v5309)
  t715 = extract<23:16>(v5309)
  t716 = extract<15:8>(v5309)
  t717 = extract<63:56>(v5378)
  t718 = extract<55:48>(v5378)
  t719 = extract<47:40>(v5378)
  t720 = extract<39:32>(v5378)
  t721 = extract<31:24>(v5378)
  t722 = extract<23:16>(v5378)
  t723 = extract<15:8>(v5378)
  t724 = extract<63:56>(v5475)
  t725 = extract<55:48>(v5475)
  t726 = extract<47:40>(v5475)
  t727 = extract<39:32>(v5475)
  t728 = extract<31:24>(v5475)
  t729 = extract<23:16>(v5475)
  t730 = extract<15:8>(v5475)
  t731 = extract<63:56>(v5765)
  t732 = extract<55:48>(v5765)
  t733 = extract<47:40>(v5765)
  t734 = extract<39:32>(v5765)
  t735 = extract<31:24>(v5765)
  t736 = extract<23:16>(v5765)
  t737 = extract<15:8>(v5765)
  t738 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t739 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t740 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t741 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t742 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5555, v5556, v5557, v5558, v5559, v5560, v5561, v5562)
  t743 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t744 = concat(v5484, v5485, v5486, v5487, v5488, v5489, v5490, v5491, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t745 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t746 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t747 = concat(v5331, v5332, v5333, v5334, v5335, v5336, v5337, v5338, v5320, v5321, v5322, v5323, v5324, v5325, v5326, v5327)
  t748 = extract<63:56>(v6795)
  t749 = extract<55:48>(v6795)
  t750 = extract<47:40>(v6795)
  t751 = extract<39:32>(v6795)
  t752 = extract<31:24>(v6795)
  t753 = extract<23:16>(v6795)
  t754 = extract<15:8>(v6795)
  t755 = extract<63:56>(v6816)
  t756 = extract<55:48>(v6816)
  t757 = extract<47:40>(v6816)
  t758 = extract<39:32>(v6816)
  t759 = extract<31:24>(v6816)
  t760 = extract<23:16>(v6816)
  t761 = extract<15:8>(v6816)
  t762 = extract<63:56>(v5951)
  t763 = extract<55:48>(v5951)
  t764 = extract<47:40>(v5951)
  t765 = extract<39:32>(v5951)
  t766 = extract<31:24>(v5951)
  t767 = extract<23:16>(v5951)
  t768 = extract<15:8>(v5951)
  t769 = extract<63:56>(v6877)
  t770 = extract<55:48>(v6877)
  t771 = extract<47:40>(v6877)
  t772 = extract<39:32>(v6877)
  t773 = extract<31:24>(v6877)
  t774 = extract<23:16>(v6877)
  t775 = extract<15:8>(v6877)
  t776 = extract<63:56>(v6890)
  t777 = extract<55:48>(v6890)
  t778 = extract<47:40>(v6890)
  t779 = extract<39:32>(v6890)
  t780 = extract<31:24>(v6890)
  t781 = extract<23:16>(v6890)
  t782 = extract<15:8>(v6890)
  t783 = extract<63:56>(v6903)
  t784 = extract<55:48>(v6903)
  t785 = extract<47:40>(v6903)
  t786 = extract<39:32>(v6903)
  t787 = extract<31:24>(v6903)
  t788 = extract<23:16>(v6903)
  t789 = extract<15:8>(v6903)
  t790 = (v6920 - v6922)
  t791 = (v6920 - v6936)
  t792 = extract<63:56>(v6916)
  t793 = extract<55:48>(v6916)
  t794 = extract<47:40>(v6916)
  t795 = extract<39:32>(v6916)
  t796 = extract<31:24>(v6916)
  t797 = extract<23:16>(v6916)
  t798 = extract<15:8>(v6916)
  t799 = extract<63:56>(v7082)
  t800 = extract<55:48>(v7082)
  t801 = extract<47:40>(v7082)
  t802 = extract<39:32>(v7082)
  t803 = extract<31:24>(v7082)
  t804 = extract<23:16>(v7082)
  t805 = extract<15:8>(v7082)
  t806 = extract<63:56>(v7161)
  t807 = extract<55:48>(v7161)
  t808 = extract<47:40>(v7161)
  t809 = extract<39:32>(v7161)
  t810 = extract<31:24>(v7161)
  t811 = extract<23:16>(v7161)
  t812 = extract<15:8>(v7161)
  t813 = (v6920 - v7191)
  t814 = (v6920 - v7203)
  t815 = extract<63:56>(v7276)
  t816 = extract<55:48>(v7276)
  t817 = extract<47:40>(v7276)
  t818 = extract<39:32>(v7276)
  t819 = extract<31:24>(v7276)
  t820 = extract<23:16>(v7276)
  t821 = extract<15:8>(v7276)
  t822 = (((v7195 == 1) ? 0x1 : 0x0) | (((~(v6947) & ~(v6951)) == 1) ? 0x1 : 0x0))
  t823 = zext<?>(v7435)
  t824 = extract<63:56>(v6772)
  t825 = extract<55:48>(v6772)
  t826 = extract<47:40>(v6772)
  t827 = extract<39:32>(v6772)
  t828 = extract<31:24>(v6772)
  t829 = extract<23:16>(v6772)
  t830 = extract<15:8>(v6772)
  t831 = extract<63:56>(v7725)
  t832 = extract<55:48>(v7725)
  t833 = extract<47:40>(v7725)
  t834 = extract<39:32>(v7725)
  t835 = extract<31:24>(v7725)
  t836 = extract<23:16>(v7725)
  t837 = extract<15:8>(v7725)
  t838 = (v7805 - v7812)
  t839 = (extract<31:0>(v7829) & extract<31:0>(v7754))
  t840 = (v6920 - v7843)
  t841 = extract<31:0>(v6920)
  t842 = (v8051 & extract<31:0>(v7860))
  t843 = extract<63:56>(v8055)
  t844 = extract<55:48>(v8055)
  t845 = extract<47:40>(v8055)
  t846 = extract<39:32>(v8055)
  t847 = extract<31:24>(v8054)
  t848 = extract<23:16>(v8054)
  t849 = extract<15:8>(v8054)
  t850 = extract<63:56>(v7355)
  t851 = extract<55:48>(v7355)
  t852 = extract<47:40>(v7355)
  t853 = extract<39:32>(v7355)
  t854 = extract<31:24>(v7355)
  t855 = extract<23:16>(v7355)
  t856 = extract<15:8>(v7355)
  t857 = (v8167 - v8174)
  t858 = ((((~(v7854) & ~(v7858)) == 1) ? 0x1 : 0x0) & ((v8092 == 1) ? 0x1 : 0x0))
  t859 = zext<?>(v8199)
  t860 = (extract<31:0>(v8197) & v8200)
  t861 = extract<63:56>(v8246)
  t862 = extract<55:48>(v8246)
  t863 = extract<47:40>(v8246)
  t864 = extract<39:32>(v8246)
  t865 = extract<31:24>(v8245)
  t866 = extract<23:16>(v8245)
  t867 = extract<15:8>(v8245)
  t868 = extract<63:56>(v8275)
  t869 = extract<55:48>(v8275)
  t870 = extract<47:40>(v8275)
  t871 = extract<39:32>(v8275)
  t872 = extract<31:24>(v8275)
  t873 = extract<23:16>(v8275)
  t874 = extract<15:8>(v8275)
  t875 = (extract<7:0>(v6920) & (((~(v7214) & ~(v7218)) == 1) ? 0x1 : 0x0))
  t876 = zext<?>(v8540)
  t877 = extract<63:56>(v8542)
  t878 = extract<55:48>(v8542)
  t879 = extract<47:40>(v8542)
  t880 = extract<39:32>(v8542)
  t881 = extract<31:24>(v8541)
  t882 = extract<23:16>(v8541)
  t883 = extract<15:8>(v8541)
  t884 = extract<63:56>(v8193)
  t885 = extract<55:48>(v8193)
  t886 = extract<47:40>(v8193)
  t887 = extract<39:32>(v8193)
  t888 = extract<31:24>(v8193)
  t889 = extract<23:16>(v8193)
  t890 = extract<15:8>(v8193)
  t891 = (v8639 - v8646)
  t892 = (((v8564 == 1) ? 0x1 : 0x0) & (((~(v7214) & ~(v7218)) == 1) ? 0x1 : 0x0))
  t893 = zext<?>(v8707)
  t894 = (extract<31:0>(v8665) & v8708)
  t895 = extract<63:56>(v8712)
  t896 = extract<55:48>(v8712)
  t897 = extract<47:40>(v8712)
  t898 = extract<39:32>(v8712)
  t899 = extract<31:24>(v8711)
  t900 = extract<23:16>(v8711)
  t901 = extract<15:8>(v8711)
  t902 = extract<63:56>(v8741)
  t903 = extract<55:48>(v8741)
  t904 = extract<47:40>(v8741)
  t905 = extract<39:32>(v8741)
  t906 = extract<31:24>(v8741)
  t907 = extract<23:16>(v8741)
  t908 = extract<15:8>(v8741)
  t909 = (extract<7:0>(v6920) & (((~(v6947) & ~(v6951)) == 1) ? 0x1 : 0x0))
  t910 = zext<?>(v9010)
  t911 = extract<63:56>(v9012)
  t912 = extract<55:48>(v9012)
  t913 = extract<47:40>(v9012)
  t914 = extract<39:32>(v9012)
  t915 = extract<31:24>(v9011)
  t916 = extract<23:16>(v9011)
  t917 = extract<15:8>(v9011)
  t918 = (v9096 - v9103)
  t919 = (((v9034 == 1) ? 0x1 : 0x0) & (((~(v6947) & ~(v6951)) == 1) ? 0x1 : 0x0))
  t920 = zext<?>(v9164)
  t921 = (extract<31:0>(v9168) & v9165)
  t922 = extract<63:56>(v9270)
  t923 = extract<55:48>(v9270)
  t924 = extract<47:40>(v9270)
  t925 = extract<39:32>(v9270)
  t926 = extract<31:24>(v9270)
  t927 = extract<23:16>(v9270)
  t928 = extract<15:8>(v9270)
  t929 = extract<63:56>(v9339)
  t930 = extract<55:48>(v9339)
  t931 = extract<47:40>(v9339)
  t932 = extract<39:32>(v9339)
  t933 = extract<31:24>(v9339)
  t934 = extract<23:16>(v9339)
  t935 = extract<15:8>(v9339)
  t936 = (~(extract<7:0>(v6920)) | ((v6926 == 1) ? 0x1 : 0x0))
  t937 = zext<?>(v9378)
  t938 = (v9379 & 0x1)
  t939 = extract<63:56>(v9401)
  t940 = extract<55:48>(v9401)
  t941 = extract<47:40>(v9401)
  t942 = extract<39:32>(v9401)
  t943 = extract<31:24>(v9401)
  t944 = extract<23:16>(v9401)
  t945 = extract<15:8>(v9401)
  t946 = extract<63:56>(v9470)
  t947 = extract<55:48>(v9470)
  t948 = extract<47:40>(v9470)
  t949 = extract<39:32>(v9470)
  t950 = extract<31:24>(v9470)
  t951 = extract<23:16>(v9470)
  t952 = extract<15:8>(v9470)
  t953 = extract<63:56>(v9567)
  t954 = extract<55:48>(v9567)
  t955 = extract<47:40>(v9567)
  t956 = extract<39:32>(v9567)
  t957 = extract<31:24>(v9567)
  t958 = extract<23:16>(v9567)
  t959 = extract<15:8>(v9567)
  t960 = extract<63:56>(v9638)
  t961 = extract<55:48>(v9638)
  t962 = extract<47:40>(v9638)
  t963 = extract<39:32>(v9638)
  t964 = extract<31:24>(v9638)
  t965 = extract<23:16>(v9638)
  t966 = extract<15:8>(v9638)
  t967 = extract<63:56>(v9722)
  t968 = extract<55:48>(v9722)
  t969 = extract<47:40>(v9722)
  t970 = extract<39:32>(v9722)
  t971 = extract<31:24>(v9722)
  t972 = extract<23:16>(v9722)
  t973 = extract<15:8>(v9722)
  t974 = extract<63:56>(v9857)
  t975 = extract<55:48>(v9857)
  t976 = extract<47:40>(v9857)
  t977 = extract<39:32>(v9857)
  t978 = extract<31:24>(v9857)
  t979 = extract<23:16>(v9857)
  t980 = extract<15:8>(v9857)
  t981 = extract<63:56>(v9898)
  t982 = extract<55:48>(v9898)
  t983 = extract<47:40>(v9898)
  t984 = extract<39:32>(v9898)
  t985 = extract<31:24>(v9898)
  t986 = extract<23:16>(v9898)
  t987 = extract<15:8>(v9898)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140021a22: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dfa1c1: mov rbp, rsp
    rbp = v2783;

    // 0x141dfa1cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141dfa1d3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141dfa1dc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141dfa1e5: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141dfa1ed: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141dfa1f5: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x141dfa220: mov r15, rcx
    r15 = v2881;

    // 0x141dfa22a: mov rcx, r14
    rcx = v2846;

    // 0x141dfa24d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141dfa259: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141dfa268: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141dfa270: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141dfa2d4: mov rsi, rdi
    rsi = v2924;

    // 0x141dfa2d7: mov r10, rdi
    r10 = v2924;

    // 0x141dfa32a: mov rdx, rsi
    rdx = v3148;

    // 0x141dfa341: mov rdi, rbx
    rdi = v2844;

    // 0x141dfa344: sub rdi, rax
    rdi = t1;

    // 0x141dfa347: imul rdi, rdx
    rdi = v3182;

    // 0x141dfa34b: sub rsi, rdi
    rsi = t2;

    // 0x141dfa358: add rcx, rsi
    rcx = t3;

    // 0x141dfa399: mov rbx, r15
    rbx = v2883;

    // 0x141dfa3a0: add r13, r10
    r13 = v3279;

    // 0x141dfa3a3: add rdi, rax
    rdi = t4;

    // 0x141dfa3dc: add rsi, rax
    rsi = v3369;

    // 0x141dfa3e9: mov r15, r9
    r15 = v2943;

    // 0x141dfa3ec: xor r15, r10
    r15 = t5;

    // 0x141dfa3ef: imul r15, r10
    r15 = t6;

    // 0x141dfa3f3: mov rcx, r15
    rcx = v3396;

    // 0x141dfa3f6: shr rcx, 0x3c
    rcx = t7;

    // 0x141dfa3fa: mov r8, r15
    r8 = v3396;

    // 0x141dfa3fd: shr r8, 0x20
    r8 = t8;

    // 0x141dfa401: shr r8, cl
    r8 = t9;

    // 0x141dfa412: mov rax, r9
    rax = v2943;

    // 0x141dfa415: xor rax, r12
    rax = t10;

    // 0x141dfa418: imul rax, r12
    rax = t11;

    // 0x141dfa41c: mov rcx, rax
    rcx = v3447;

    // 0x141dfa41f: shr rcx, 0x3c
    rcx = t12;

    // 0x141dfa423: mov rdx, rax
    rdx = v3447;

    // 0x141dfa426: shr rdx, 0x20
    rdx = t13;

    // 0x141dfa42a: shr rdx, cl
    rdx = t14;

    // 0x141dfa42d: xor r8, r15
    r8 = t15;

    // 0x141dfa430: imul r8, r10
    r8 = t16;

    // 0x141dfa434: xor rdx, rax
    rdx = t17;

    // 0x141dfa437: imul rdx, r12
    rdx = t18;

    // 0x141dfa43b: xor r8, rdx
    r8 = t19;

    // 0x141dfa448: add r10, r8
    r10 = t20;

    // 0x141dfa455: mov r8, r9
    r8 = v2943;

    // 0x141dfa458: xor r8, rax
    r8 = t21;

    // 0x141dfa45b: imul r8, rax
    r8 = t22;

    // 0x141dfa45f: mov rcx, r8
    rcx = v3526;

    // 0x141dfa462: shr rcx, 0x3c
    rcx = t23;

    // 0x141dfa466: mov r15, r8
    r15 = v3526;

    // 0x141dfa469: shr r15, 0x20
    r15 = t24;

    // 0x141dfa46d: shr r15, cl
    r15 = t25;

    // 0x141dfa470: xor r15, r8
    r15 = t26;

    // 0x141dfa473: imul r15, rax
    r15 = t27;

    // 0x141dfa477: xor r15, rdx
    r15 = t28;

    // 0x141dfa484: xor rax, r15
    rax = t29;

    // 0x141dfa491: mov r15, r9
    r15 = v2943;

    // 0x141dfa494: xor r15, r8
    r15 = t30;

    // 0x141dfa497: imul r15, r8
    r15 = t31;

    // 0x141dfa49b: mov rcx, r15
    rcx = v3593;

    // 0x141dfa49e: shr rcx, 0x3c
    rcx = t32;

    // 0x141dfa4a2: mov r12, r15
    r12 = v3593;

    // 0x141dfa4a5: shr r12, 0x20
    r12 = t33;

    // 0x141dfa4a9: shr r12, cl
    r12 = t34;

    // 0x141dfa4ac: xor r12, r15
    r12 = t35;

    // 0x141dfa4af: imul r12, r8
    r12 = t36;

    // 0x141dfa4b3: xor r12, rdx
    r12 = t37;

    // 0x141dfa4c0: xor rcx, r12
    rcx = t38;

    // 0x141dfa4c3: mov r8, qword ptr [rbp - 8]
    r8 = v3204;

    // 0x141dfa4d2: or rcx, rax
    rcx = t39;

    // 0x141dfa4d5: sete r8b
    r8 = t40;

    // 0x141dfa4e3: xor r9, rax
    r9 = t41;

    // 0x141dfa4e6: imul r9, rax
    r9 = t42;

    // 0x141dfa4ea: mov rcx, r9
    rcx = v3691;

    // 0x141dfa4ed: shr rcx, 0x3c
    rcx = t43;

    // 0x141dfa4f1: mov r12, r9
    r12 = v3691;

    // 0x141dfa4f4: shr r12, 0x20
    r12 = t44;

    // 0x141dfa4f8: shr r12, cl
    r12 = t45;

    // 0x141dfa4fb: xor r12, r9
    r12 = t46;

    // 0x141dfa4fe: imul r12, rax
    r12 = t47;

    // 0x141dfa502: xor r12, rdx
    r12 = t48;

    // 0x141dfa515: sete r15b
    r15 = t49;

    // 0x141dfa519: and r15d, r8d
    r15 = t50;

    // 0x141dfa51c: imul r15, r10
    r15 = t51;

    // 0x141dfa53e: mov r12, qword ptr [rbp - 0x48]
    r12 = v2831;

    // 0x141dfa542: mov r10, r12
    r10 = v3790;

    // 0x141dfa545: xor r10, r8
    r10 = t52;

    // 0x141dfa548: imul r10, r8
    r10 = t53;

    // 0x141dfa54c: mov rcx, r10
    rcx = v3801;

    // 0x141dfa54f: shr rcx, 0x3c
    rcx = t54;

    // 0x141dfa553: mov rax, r10
    rax = v3801;

    // 0x141dfa556: shr rax, 0x20
    rax = t55;

    // 0x141dfa55a: shr rax, cl
    rax = t56;

    // 0x141dfa567: mov r14, r12
    r14 = v3790;

    // 0x141dfa56a: mov rbx, r12
    rbx = v3790;

    // 0x141dfa56d: xor r14, rdx
    r14 = t57;

    // 0x141dfa570: imul r14, rdx
    r14 = t58;

    // 0x141dfa574: mov rcx, r14
    rcx = v3843;

    // 0x141dfa577: shr rcx, 0x3c
    rcx = t59;

    // 0x141dfa57b: mov r12, r14
    r12 = v3843;

    // 0x141dfa57e: shr r12, 0x20
    r12 = t60;

    // 0x141dfa582: shr r12, cl
    r12 = t61;

    // 0x141dfa585: xor rax, r10
    rax = t62;

    // 0x141dfa588: imul rax, r8
    rax = t63;

    // 0x141dfa58c: xor r12, r14
    r12 = t64;

    // 0x141dfa58f: imul r12, rdx
    r12 = t65;

    // 0x141dfa593: xor r12, rax
    r12 = t66;

    // 0x141dfa5a0: xor r8, r12
    r8 = t67;

    // 0x141dfa5ad: mov r10, rbx
    r10 = v3834;

    // 0x141dfa5b0: xor r10, rdx
    r10 = t68;

    // 0x141dfa5b3: imul r10, rdx
    r10 = t69;

    // 0x141dfa5b7: mov rcx, r10
    rcx = v3921;

    // 0x141dfa5ba: shr rcx, 0x3c
    rcx = t70;

    // 0x141dfa5be: mov r14, r10
    r14 = v3921;

    // 0x141dfa5c1: shr r14, 0x20
    r14 = t71;

    // 0x141dfa5c5: shr r14, cl
    r14 = t72;

    // 0x141dfa5c8: xor r14, r10
    r14 = t73;

    // 0x141dfa5cb: imul r14, rdx
    r14 = t74;

    // 0x141dfa5cf: xor r14, rax
    r14 = t75;

    // 0x141dfa5dc: xor rcx, r14
    rcx = t76;

    // 0x141dfa5f3: sub r12, r15
    r12 = t77;

    // 0x141dfa5f6: imul r12, rdx
    r12 = v3999;

    // 0x141dfa5fa: or rcx, r8
    rcx = t78;

    // 0x141dfa5fd: sete dl
    rdx = t79;

    // 0x141dfa60a: mov r10, rbx
    r10 = v3834;

    // 0x141dfa60d: xor r10, r8
    r10 = t80;

    // 0x141dfa610: imul r10, r8
    r10 = t81;

    // 0x141dfa614: mov rcx, r10
    rcx = v4031;

    // 0x141dfa617: shr rcx, 0x3c
    rcx = t82;

    // 0x141dfa61b: mov r14, r10
    r14 = v4031;

    // 0x141dfa61e: shr r14, 0x20
    r14 = t83;

    // 0x141dfa622: shr r14, cl
    r14 = t84;

    // 0x141dfa625: mov rcx, qword ptr [rbp - 8]
    rcx = v3651;

    // 0x141dfa62d: xor r14, r10
    r14 = t85;

    // 0x141dfa630: imul r14, r8
    r14 = t86;

    // 0x141dfa634: and r9b, dl
    r9 = t87;

    // 0x141dfa637: xor r14, rax
    r14 = t88;

    // 0x141dfa657: sete dl
    rdx = t89;

    // 0x141dfa65a: mov r8, rdx
    r8 = v4119;

    // 0x141dfa65d: movzx edx, r9b
    rdx = t90;

    // 0x141dfa66b: mov rdi, rbx
    rdi = v3834;

    // 0x141dfa66e: mov r14, rbx
    r14 = v3834;

    // 0x141dfa671: xor rdi, rsi
    rdi = t91;

    // 0x141dfa674: imul rdi, rsi
    rdi = t92;

    // 0x141dfa678: mov rcx, rdi
    rcx = v4140;

    // 0x141dfa67b: shr rcx, 0x3c
    rcx = t93;

    // 0x141dfa67f: mov r9, rdi
    r9 = v4140;

    // 0x141dfa682: shr r9, 0x20
    r9 = t94;

    // 0x141dfa686: shr r9, cl
    r9 = t95;

    // 0x141dfa689: and r8d, edx
    r8 = t96;

    // 0x141dfa690: xor r9, rdi
    r9 = t97;

    // 0x141dfa693: imul r9, rsi
    r9 = t98;

    // 0x141dfa697: xor r9, rax
    r9 = t99;

    // 0x141dfa69e: add r12, r15
    r12 = t100;

    // 0x141dfa6a1: mov rax, r9
    rax = v4199;

    // 0x141dfa6a4: sub rax, r12
    rax = t101;

    // 0x141dfa6b1: add rdi, rax
    rdi = t102;

    // 0x141dfa6b4: imul rdi, r8
    rdi = t103;

    // 0x141dfa6b8: add rdi, r12
    rdi = t104;

    // 0x141dfa6c5: mov rax, r10
    rax = v4117;

    // 0x141dfa6c8: xor rax, rsi
    rax = v4257;

    // 0x141dfa6cf: mov rcx, rax
    rcx = v4268;

    // 0x141dfa6d6: mov rdx, rax
    rdx = v4268;

    // 0x141dfa6ed: mov r9, r10
    r9 = v4117;

    // 0x141dfa6f0: xor r9, r8
    r9 = v4304;

    // 0x141dfa6f7: mov rcx, r9
    rcx = v4315;

    // 0x141dfa6fe: mov rax, r9
    rax = v4315;

    // 0x141dfa720: mov r8, r10
    r8 = v4117;

    // 0x141dfa723: xor r8, rsi
    r8 = v4366;

    // 0x141dfa72a: mov rcx, r8
    rcx = v4377;

    // 0x141dfa731: mov r9, r8
    r9 = v4377;

    // 0x141dfa762: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3148;

    // 0x141dfa773: sub r8, rdi
    r8 = t105;

    // 0x141dfa77e: imul r8, r9
    r8 = v4455;

    // 0x141dfa795: mov rbx, r10
    rbx = v4117;

    // 0x141dfa79c: mov r9, r10
    r9 = v4117;

    // 0x141dfa79f: xor r9, rsi
    r9 = v4496;

    // 0x141dfa7a6: mov rcx, r9
    rcx = v4520;

    // 0x141dfa7ad: mov r10, r9
    r10 = v4520;

    // 0x141dfa7d4: mov r10, rsi
    r10 = v4584;

    // 0x141dfa7e1: mov r9, rbx
    r9 = v4498;

    // 0x141dfa7e4: xor r9, rsi
    r9 = v4588;

    // 0x141dfa7eb: mov rcx, r9
    rcx = v4599;

    // 0x141dfa7f2: mov rbx, r9
    rbx = v4599;

    // 0x141dfa814: mov rax, rbx
    rax = v4659;

    // 0x141dfa817: sub rax, rdi
    rax = t106;

    // 0x141dfa81a: sub rax, r8
    rax = t107;

    // 0x141dfa827: mov r12, r14
    r12 = v4131;

    // 0x141dfa82a: mov rbx, r14
    rbx = v4131;

    // 0x141dfa82d: xor rbx, r9
    rbx = t108;

    // 0x141dfa830: imul rbx, r9
    rbx = t109;

    // 0x141dfa834: mov rcx, rbx
    rcx = v4708;

    // 0x141dfa837: shr rcx, 0x3c
    rcx = t110;

    // 0x141dfa83b: mov rdx, rbx
    rdx = v4708;

    // 0x141dfa83e: shr rdx, 0x20
    rdx = t111;

    // 0x141dfa842: shr rdx, cl
    rdx = t112;

    // 0x141dfa84f: add rsi, rax
    rsi = t113;

    // 0x141dfa852: xor rdx, rbx
    rdx = t114;

    // 0x141dfa855: imul rdx, r9
    rdx = t115;

    // 0x141dfa863: mov rbx, r14
    rbx = v4131;

    // 0x141dfa866: xor rbx, r9
    rbx = t116;

    // 0x141dfa869: imul rbx, r9
    rbx = t117;

    // 0x141dfa86d: mov rcx, rbx
    rcx = v4769;

    // 0x141dfa870: shr rcx, 0x3c
    rcx = t118;

    // 0x141dfa874: mov rax, rbx
    rax = v4769;

    // 0x141dfa877: shr rax, 0x20
    rax = t119;

    // 0x141dfa87b: shr rax, cl
    rax = t120;

    // 0x141dfa87e: xor rax, rbx
    rax = t121;

    // 0x141dfa881: imul rax, r9
    rax = t122;

    // 0x141dfa885: xor rdx, rax
    rdx = t123;

    // 0x141dfa892: xor rbx, rdx
    rbx = t124;

    // 0x141dfa89f: mov r9, r14
    r9 = v4131;

    // 0x141dfa8a2: xor r9, rdx
    r9 = t125;

    // 0x141dfa8a5: imul r9, rdx
    r9 = t126;

    // 0x141dfa8a9: mov rcx, r9
    rcx = v4836;

    // 0x141dfa8ac: shr rcx, 0x3c
    rcx = t127;

    // 0x141dfa8b0: mov r14, r9
    r14 = v4836;

    // 0x141dfa8b3: shr r14, 0x20
    r14 = t128;

    // 0x141dfa8b7: shr r14, cl
    r14 = t129;

    // 0x141dfa8ba: xor r14, r9
    r14 = t130;

    // 0x141dfa8bd: imul r14, rdx
    r14 = t131;

    // 0x141dfa8c1: xor r14, rax
    r14 = t132;

    // 0x141dfa8ce: xor rcx, r14
    rcx = t133;

    // 0x141dfa8d8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2883;

    // 0x141dfa8df: lea r9, [r8 + rsi]
    r9 = v4476;

    // 0x141dfa8e3: add r9, rdi
    r9 = t134;

    // 0x141dfa8f0: sub rdx, r9
    rdx = t135;

    // 0x141dfa8ff: or rcx, rbx
    rcx = t136;

    // 0x141dfa902: sete bl
    rbx = t137;

    // 0x141dfa90f: mov r13, r12
    r13 = v4697;

    // 0x141dfa912: xor r13, r14
    r13 = t138;

    // 0x141dfa915: imul r13, r14
    r13 = t139;

    // 0x141dfa919: mov rcx, r13
    rcx = v4964;

    // 0x141dfa91c: shr rcx, 0x3c
    rcx = t140;

    // 0x141dfa920: mov r15, r13
    r15 = v4964;

    // 0x141dfa923: shr r15, 0x20
    r15 = t141;

    // 0x141dfa927: shr r15, cl
    r15 = t142;

    // 0x141dfa92a: and bl, r10b
    rbx = t143;

    // 0x141dfa92d: xor r15, r13
    r15 = t144;

    // 0x141dfa930: imul r15, r14
    r15 = t145;

    // 0x141dfa934: xor r15, rax
    r15 = t146;

    // 0x141dfa947: sete r10b
    r10 = t147;

    // 0x141dfa94b: mov r13, r10
    r13 = v5035;

    // 0x141dfa958: mov r10, r12
    r10 = v4697;

    // 0x141dfa95b: xor r10, r14
    r10 = t148;

    // 0x141dfa95e: imul r10, r14
    r10 = t149;

    // 0x141dfa962: mov rcx, r10
    rcx = v5050;

    // 0x141dfa965: shr rcx, 0x3c
    rcx = t150;

    // 0x141dfa969: mov r15, r10
    r15 = v5050;

    // 0x141dfa96c: shr r15, 0x20
    r15 = t151;

    // 0x141dfa970: shr r15, cl
    r15 = t152;

    // 0x141dfa976: mov rbx, r13
    rbx = v5037;

    // 0x141dfa97b: xor r15, r10
    r15 = t153;

    // 0x141dfa97e: imul r15, r14
    r15 = t154;

    // 0x141dfa982: xor r15, rax
    r15 = t155;

    // 0x141dfa985: mov rax, r15
    rax = v5101;

    // 0x141dfa988: sub rax, rdi
    rax = t156;

    // 0x141dfa98b: sub rax, r8
    rax = t157;

    // 0x141dfa98e: sub rax, rsi
    rax = v5118;

    // 0x141dfa991: sub rax, rdx
    rax = v5126;

    // 0x141dfa99e: add rsi, rax
    rsi = t158;

    // 0x141dfa9a1: add r9, qword ptr [rbp - 0x30]
    r9 = t159;

    // 0x141dfa9a5: add r9, rdx
    r9 = v5152;

    // 0x141dfa9b6: add r9, rax
    r9 = t160;

    // 0x141dfa9b9: add r9, rsi
    r9 = v5174;

    // 0x141dfa9cd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x141dfa9d1: sub rcx, rax
    rcx = t161;

    // 0x141dfa9de: add r8, rcx
    r8 = t162;

    // 0x141dfaa2b: or r11, rbx
    r11 = v5291;

    // 0x141dfaa2e: imul r8, r11
    r8 = v5222;

    // 0x141dfaa32: add rdi, r8
    rdi = t163;

    // 0x141dfaa35: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141dfaa42: mov r8, qword ptr [rbp - 0x88]
    r8 = v2945;

    // 0x141dfaa49: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2844;

    // 0x141dfaa4d: sub rcx, r8
    rcx = t164;

    // 0x141dfaa50: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3979;

    // 0x141dfaa54: or rsi, qword ptr [rbp - 8]
    rsi = t165;

    // 0x141dfaa62: imul rdi, rsi
    rdi = t166;

    // 0x141dfaa76: imul rax, rsi
    rax = t167;

    // 0x141dfaa7e: mov r9, qword ptr [rbp - 0x58]
    r9 = v4463;

    // 0x141dfaa82: or rsi, r9
    rsi = t168;

    // 0x141dfaa85: mov r10, qword ptr [rbp - 0x40]
    r10 = v4630;

    // 0x141dfaa89: or rsi, r10
    rsi = v5395;

    // 0x141dfaa8c: imul rsi, rcx
    rsi = t169;

    // 0x141dfaa90: mov rax, qword ptr [rbp - 0x98]
    rax = v3089;

    // 0x141dfaa9a: add r8, rsi
    r8 = t170;

    // 0x141dfaa9d: sub rax, rsi
    rax = t171;

    // 0x141dfaaa0: sub rcx, rsi
    rcx = t172;

    // 0x141dfaaa3: mov r14, qword ptr [rbp - 0x38]
    r14 = v4927;

    // 0x141dfaaab: add r8, rax
    r8 = v5425;

    // 0x141dfaaae: sub rcx, rax
    rcx = v5441;

    // 0x141dfaab5: add rcx, r8
    rcx = v5455;

    // 0x141dfaac0: mov rax, qword ptr [rbp - 0xa0]
    rax = v2930;

    // 0x141dfaac7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2846;

    // 0x141dfaade: imul rsi, r11
    rsi = v5516;

    // 0x141dfaafd: mov rax, qword ptr [rbp - 0x50]
    rax = v4117;

    // 0x141dfab01: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5251;

    // 0x141dfab15: or r9, r10
    r9 = v5393;

    // 0x141dfab18: imul rdx, r9
    rdx = v5579;

    // 0x141dfab3d: add rsi, rax
    rsi = v5626;

    // 0x141dfab52: add rax, qword ptr [rbp - 0x68]
    rax = t173;

    // 0x141dfab56: imul rax, qword ptr [rbp - 8]
    rax = t174;

    // 0x141dfab5b: mov r11, qword ptr [rbp - 0x90]
    r11 = v2924;

    // 0x141dfab62: mov r8, qword ptr [rbp - 0x30]
    r8 = v2805;

    // 0x141dfab6a: lea rsi, [r11 + rax]
    rsi = t175;

    // 0x141dfab6e: add r8, rsi
    r8 = t176;

    // 0x141dfab71: sub r13, r8
    r13 = t177;

    // 0x141dfab7e: add r8, r13
    r8 = t178;

    // 0x141dfab81: sub r15, rsi
    r15 = t179;

    // 0x141dfab84: imul r8, r9
    r8 = v5689;

    // 0x141dfab88: sub r15, r8
    r15 = t180;

    // 0x141dfab95: add rsi, r15
    rsi = t181;

    // 0x141dfab98: add rax, rdx
    rax = t182;

    // 0x141dfab9b: add rax, r8
    rax = t183;

    // 0x141dfaba2: add rax, rsi
    rax = v5735;

    // 0x141dfabaf: add rax, rsi
    rax = t184;

    // 0x141dfabb2: add rax, 0xd77a9
    rax = t185;

    // 0x141dfabd5: add rdx, rax
    rdx = v5798;

    // 0x141dfabea: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5378;

    // 0x141dfabee: add rax, rcx
    rax = t186;

    // 0x141dfabf1: imul rax, r9
    rax = v5829;

    // 0x141dfabf5: sub rcx, rax
    rcx = t187;

    // 0x141dfac02: add rdx, rcx
    rdx = t188;

    // 0x141dfac09: sub rcx, rdx
    rcx = v5841;

    // 0x141dfac16: add rcx, rsi
    rcx = t189;

    // 0x141dfac19: add rcx, 0xc2b2
    rcx = t190;

    // 0x141dfac24: add rdi, r11
    rdi = t191;

    // 0x141dfac27: add rdi, rax
    rdi = t192;

    // 0x141dfac2a: add rdi, rdx
    rdi = v5901;

    // 0x141dfac2d: add rdi, rcx
    rdi = v5909;

    // 0x141dfac3a: add rax, rdi
    rax = t193;

    // 0x141dfac3d: add rax, qword ptr [rbp - 0x18]
    rax = t194;

    // 0x141dfac48: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5765;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5806;

    // 0x14038d65a: mov rsp, r12
    rsp = v5317;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t195;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;

    // 0x14038d675: add rsp, rax
    rsp = t206;

    // 0x14038d691: mov r12, rsp
    r12 = v6763;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t207;

    // 0x14038d698: sub rsp, 8
    rsp = t208;

    // 0x1400ae623: mov rax, qword ptr [r12]
    rax = v5182;

    // 0x1400ae631: add rcx, rax
    rcx = t209;

    // 0x1400ae642: add rdx, rax
    rdx = t210;

    // 0x1400ae64d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t211;

    // 0x1400ae65f: add rax, rcx
    rax = t212;

    // 0x141dfa1c0: push rbp
    rsp = t213;

    // 0x141dfa1c1: mov rbp, rsp
    rbp = v6855;

    // 0x141dfa1c4: sub rsp, 0xa8
    rsp = t214;

    // 0x141dfa1cb: mov rax, qword ptr [r12]
    rax = v6795;

    // 0x141dfa1d3: mov rax, qword ptr [r12 + 8]
    rax = v5309;

    // 0x141dfa1dc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141dfa1e5: mov rbx, qword ptr [r12 + 0x88]
    rbx = v5475;

    // 0x141dfa1f5: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v6816;

    // 0x141dfa21d: seta cl
    rcx = t215;

    // 0x141dfa220: mov r15, rcx
    r15 = v6953;

    // 0x141dfa223: lea rax, [rbp - 0xa8]
    rax = t216;

    // 0x141dfa22a: mov rcx, r14
    rcx = v6918;

    // 0x141dfa22d: sub rcx, rax
    rcx = t217;

    // 0x141dfa23a: xor rdx, r11
    rdx = t218;

    // 0x141dfa23d: add rdx, rcx
    rdx = t219;

    // 0x141dfa24a: add rsi, rdx
    rsi = t220;

    // 0x141dfa255: imul rsi, r15
    rsi = t221;

    // 0x141dfa268: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141dfa291: xor rdx, r11
    rdx = t222;

    // 0x141dfa29e: add r8, rdx
    r8 = t223;

    // 0x141dfa2ab: xor rdx, r11
    rdx = t224;

    // 0x141dfa2b8: add rsi, rdx
    rsi = t225;

    // 0x141dfa2bb: lea rdx, [r8 + rcx]
    rdx = t226;

    // 0x141dfa2bf: imul rdx, r15
    rdx = t227;

    // 0x141dfa2d1: xor rdx, r11
    rdx = t228;

    // 0x141dfa2d4: mov rsi, rdi
    rsi = v6996;

    // 0x141dfa2d7: mov r10, rdi
    r10 = v6996;

    // 0x141dfa2e1: sub rsi, rax
    rsi = t229;

    // 0x141dfa2e4: add rsi, rdx
    rsi = t230;

    // 0x141dfa2f1: add rdx, rsi
    rdx = t231;

    // 0x141dfa2f4: imul rdx, r15
    rdx = t232;

    // 0x141dfa2f8: add r8, r14
    r8 = t233;

    // 0x141dfa313: setb r8b
    r8 = t234;

    // 0x141dfa326: seta sil
    rsi = t235;

    // 0x141dfa32a: mov rdx, rsi
    rdx = v7220;

    // 0x141dfa33b: xor rsi, r11
    rsi = t236;

    // 0x141dfa33e: add rsi, rcx
    rsi = t237;

    // 0x141dfa341: mov rdi, rbx
    rdi = v6916;

    // 0x141dfa344: sub rdi, rax
    rdi = t238;

    // 0x141dfa347: imul rdi, rdx
    rdi = t239;

    // 0x141dfa34b: sub rsi, rdi
    rsi = t240;

    // 0x141dfa358: add rcx, rsi
    rcx = t241;

    // 0x141dfa369: xor rcx, r11
    rcx = t242;

    // 0x141dfa376: xor rsi, r11
    rsi = t243;

    // 0x141dfa379: add rsi, r10
    rsi = t244;

    // 0x141dfa37c: sub rsi, rcx
    rsi = t245;

    // 0x141dfa389: add r10, rsi
    r10 = t246;

    // 0x141dfa396: add r13, rcx
    r13 = t247;

    // 0x141dfa399: mov rbx, r15
    rbx = v6955;

    // 0x141dfa39c: imul r10, r15
    r10 = t248;

    // 0x141dfa3a0: add r13, r10
    r13 = t249;

    // 0x141dfa3a3: add rdi, rax
    rdi = t250;

    // 0x141dfa3b0: xor rsi, r11
    rsi = t251;

    // 0x141dfa3b7: sub rax, r14
    rax = t252;

    // 0x141dfa3ba: sub rax, rsi
    rax = t253;

    // 0x141dfa3c7: add rcx, rax
    rcx = t254;

    // 0x141dfa3ca: or r8b, bl
    r8 = t255;

    // 0x141dfa3d1: movzx eax, r8b
    rax = t256;

    // 0x141dfa3d5: imul rax, rcx
    rax = t257;

    // 0x141dfa3d9: add rsi, r14
    rsi = t258;

    // 0x141dfa3dc: add rsi, rax
    rsi = t259;

    // 0x141dfa3e9: mov r15, r9
    r15 = v7015;

    // 0x141dfa3ec: xor r15, r10
    r15 = t260;

    // 0x141dfa3ef: imul r15, r10
    r15 = t261;

    // 0x141dfa3f3: mov rcx, r15
    rcx = v7470;

    // 0x141dfa3f6: shr rcx, 0x3c
    rcx = t262;

    // 0x141dfa3fa: mov r8, r15
    r8 = v7470;

    // 0x141dfa3fd: shr r8, 0x20
    r8 = t263;

    // 0x141dfa401: shr r8, cl
    r8 = t264;

    // 0x141dfa412: mov rax, r9
    rax = v7015;

    // 0x141dfa415: xor rax, r12
    rax = t265;

    // 0x141dfa418: imul rax, r12
    rax = t266;

    // 0x141dfa41c: mov rcx, rax
    rcx = v7521;

    // 0x141dfa41f: shr rcx, 0x3c
    rcx = t267;

    // 0x141dfa423: mov rdx, rax
    rdx = v7521;

    // 0x141dfa426: shr rdx, 0x20
    rdx = t268;

    // 0x141dfa42a: shr rdx, cl
    rdx = t269;

    // 0x141dfa42d: xor r8, r15
    r8 = t270;

    // 0x141dfa430: imul r8, r10
    r8 = t271;

    // 0x141dfa434: xor rdx, rax
    rdx = t272;

    // 0x141dfa437: imul rdx, r12
    rdx = t273;

    // 0x141dfa43b: xor r8, rdx
    r8 = t274;

    // 0x141dfa448: add r10, r8
    r10 = t275;

    // 0x141dfa455: mov r8, r9
    r8 = v7015;

    // 0x141dfa458: xor r8, rax
    r8 = t276;

    // 0x141dfa45b: imul r8, rax
    r8 = t277;

    // 0x141dfa45f: mov rcx, r8
    rcx = v7600;

    // 0x141dfa462: shr rcx, 0x3c
    rcx = t278;

    // 0x141dfa466: mov r15, r8
    r15 = v7600;

    // 0x141dfa469: shr r15, 0x20
    r15 = t279;

    // 0x141dfa46d: shr r15, cl
    r15 = t280;

    // 0x141dfa470: xor r15, r8
    r15 = t281;

    // 0x141dfa473: imul r15, rax
    r15 = t282;

    // 0x141dfa477: xor r15, rdx
    r15 = t283;

    // 0x141dfa484: xor rax, r15
    rax = t284;

    // 0x141dfa491: mov r15, r9
    r15 = v7015;

    // 0x141dfa494: xor r15, r8
    r15 = t285;

    // 0x141dfa497: imul r15, r8
    r15 = t286;

    // 0x141dfa49b: mov rcx, r15
    rcx = v7667;

    // 0x141dfa49e: shr rcx, 0x3c
    rcx = t287;

    // 0x141dfa4a2: mov r12, r15
    r12 = v7667;

    // 0x141dfa4a5: shr r12, 0x20
    r12 = t288;

    // 0x141dfa4a9: shr r12, cl
    r12 = t289;

    // 0x141dfa4ac: xor r12, r15
    r12 = t290;

    // 0x141dfa4af: imul r12, r8
    r12 = t291;

    // 0x141dfa4b3: xor r12, rdx
    r12 = t292;

    // 0x141dfa4c0: xor rcx, r12
    rcx = t293;

    // 0x141dfa4c3: mov r8, qword ptr [rbp - 8]
    r8 = v7276;

    // 0x141dfa4c7: imul r8, rbx
    r8 = t294;

    // 0x141dfa4d2: or rcx, rax
    rcx = t295;

    // 0x141dfa4d5: sete r8b
    r8 = t296;

    // 0x141dfa4e3: xor r9, rax
    r9 = t297;

    // 0x141dfa4e6: imul r9, rax
    r9 = t298;

    // 0x141dfa4ea: mov rcx, r9
    rcx = v7765;

    // 0x141dfa4ed: shr rcx, 0x3c
    rcx = t299;

    // 0x141dfa4f1: mov r12, r9
    r12 = v7765;

    // 0x141dfa4f4: shr r12, 0x20
    r12 = t300;

    // 0x141dfa4f8: shr r12, cl
    r12 = t301;

    // 0x141dfa4fb: xor r12, r9
    r12 = t302;

    // 0x141dfa4fe: imul r12, rax
    r12 = t303;

    // 0x141dfa502: xor r12, rdx
    r12 = t304;

    // 0x141dfa515: sete r15b
    r15 = t305;

    // 0x141dfa519: and r15d, r8d
    r15 = t306;

    // 0x141dfa51c: imul r15, r10
    r15 = t307;

    // 0x141dfa530: seta r9b
    r9 = t308;

    // 0x141dfa53e: mov r12, qword ptr [rbp - 0x48]
    r12 = v6903;

    // 0x141dfa542: mov r10, r12
    r10 = v7864;

    // 0x141dfa545: xor r10, r8
    r10 = t309;

    // 0x141dfa548: imul r10, r8
    r10 = t310;

    // 0x141dfa54c: mov rcx, r10
    rcx = v7875;

    // 0x141dfa54f: shr rcx, 0x3c
    rcx = t311;

    // 0x141dfa553: mov rax, r10
    rax = v7875;

    // 0x141dfa556: shr rax, 0x20
    rax = t312;

    // 0x141dfa55a: shr rax, cl
    rax = t313;

    // 0x141dfa567: mov r14, r12
    r14 = v7864;

    // 0x141dfa56a: mov rbx, r12
    rbx = v7864;

    // 0x141dfa56d: xor r14, rdx
    r14 = t314;

    // 0x141dfa570: imul r14, rdx
    r14 = t315;

    // 0x141dfa574: mov rcx, r14
    rcx = v7917;

    // 0x141dfa577: shr rcx, 0x3c
    rcx = t316;

    // 0x141dfa57b: mov r12, r14
    r12 = v7917;

    // 0x141dfa57e: shr r12, 0x20
    r12 = t317;

    // 0x141dfa582: shr r12, cl
    r12 = t318;

    // 0x141dfa585: xor rax, r10
    rax = t319;

    // 0x141dfa588: imul rax, r8
    rax = t320;

    // 0x141dfa58c: xor r12, r14
    r12 = t321;

    // 0x141dfa58f: imul r12, rdx
    r12 = t322;

    // 0x141dfa593: xor r12, rax
    r12 = t323;

    // 0x141dfa5a0: xor r8, r12
    r8 = t324;

    // 0x141dfa5ad: mov r10, rbx
    r10 = v7908;

    // 0x141dfa5b0: xor r10, rdx
    r10 = t325;

    // 0x141dfa5b3: imul r10, rdx
    r10 = t326;

    // 0x141dfa5b7: mov rcx, r10
    rcx = v7995;

    // 0x141dfa5ba: shr rcx, 0x3c
    rcx = t327;

    // 0x141dfa5be: mov r14, r10
    r14 = v7995;

    // 0x141dfa5c1: shr r14, 0x20
    r14 = t328;

    // 0x141dfa5c5: shr r14, cl
    r14 = t329;

    // 0x141dfa5c8: xor r14, r10
    r14 = t330;

    // 0x141dfa5cb: imul r14, rdx
    r14 = t331;

    // 0x141dfa5cf: xor r14, rax
    r14 = t332;

    // 0x141dfa5dc: xor rcx, r14
    rcx = t333;

    // 0x141dfa5df: mov edx, r11d
    rdx = t334;

    // 0x141dfa5e2: and edx, r9d
    rdx = t335;

    // 0x141dfa5f3: sub r12, r15
    r12 = t336;

    // 0x141dfa5f6: imul r12, rdx
    r12 = t337;

    // 0x141dfa5fa: or rcx, r8
    rcx = t338;

    // 0x141dfa5fd: sete dl
    rdx = t339;

    // 0x141dfa60a: mov r10, rbx
    r10 = v7908;

    // 0x141dfa60d: xor r10, r8
    r10 = t340;

    // 0x141dfa610: imul r10, r8
    r10 = t341;

    // 0x141dfa614: mov rcx, r10
    rcx = v8107;

    // 0x141dfa617: shr rcx, 0x3c
    rcx = t342;

    // 0x141dfa61b: mov r14, r10
    r14 = v8107;

    // 0x141dfa61e: shr r14, 0x20
    r14 = t343;

    // 0x141dfa622: shr r14, cl
    r14 = t344;

    // 0x141dfa625: mov rcx, qword ptr [rbp - 8]
    rcx = v7725;

    // 0x141dfa62d: xor r14, r10
    r14 = t345;

    // 0x141dfa630: imul r14, r8
    r14 = t346;

    // 0x141dfa634: and r9b, dl
    r9 = t347;

    // 0x141dfa637: xor r14, rax
    r14 = t348;

    // 0x141dfa653: mov r10, qword ptr [rcx + rsi]
    r10 = v7355;

    // 0x141dfa657: sete dl
    rdx = t349;

    // 0x141dfa65a: mov r8, rdx
    r8 = v8195;

    // 0x141dfa65d: movzx edx, r9b
    rdx = t350;

    // 0x141dfa66b: mov rdi, rbx
    rdi = v7908;

    // 0x141dfa66e: mov r14, rbx
    r14 = v7908;

    // 0x141dfa671: xor rdi, rsi
    rdi = t351;

    // 0x141dfa674: imul rdi, rsi
    rdi = t352;

    // 0x141dfa678: mov rcx, rdi
    rcx = v8216;

    // 0x141dfa67b: shr rcx, 0x3c
    rcx = t353;

    // 0x141dfa67f: mov r9, rdi
    r9 = v8216;

    // 0x141dfa682: shr r9, 0x20
    r9 = t354;

    // 0x141dfa686: shr r9, cl
    r9 = t355;

    // 0x141dfa689: and r8d, edx
    r8 = t356;

    // 0x141dfa690: xor r9, rdi
    r9 = t357;

    // 0x141dfa693: imul r9, rsi
    r9 = t358;

    // 0x141dfa697: xor r9, rax
    r9 = t359;

    // 0x141dfa69e: add r12, r15
    r12 = t360;

    // 0x141dfa6a1: mov rax, r9
    rax = v8275;

    // 0x141dfa6a4: sub rax, r12
    rax = t361;

    // 0x141dfa6b1: add rdi, rax
    rdi = t362;

    // 0x141dfa6b4: imul rdi, r8
    rdi = t363;

    // 0x141dfa6b8: add rdi, r12
    rdi = t364;

    // 0x141dfa6c5: mov rax, r10
    rax = v8193;

    // 0x141dfa6c8: xor rax, rsi
    rax = t365;

    // 0x141dfa6cb: imul rax, rsi
    rax = t366;

    // 0x141dfa6cf: mov rcx, rax
    rcx = v8344;

    // 0x141dfa6d2: shr rcx, 0x3c
    rcx = t367;

    // 0x141dfa6d6: mov rdx, rax
    rdx = v8344;

    // 0x141dfa6d9: shr rdx, 0x20
    rdx = t368;

    // 0x141dfa6dd: shr rdx, cl
    rdx = t369;

    // 0x141dfa6e0: xor rdx, rax
    rdx = t370;

    // 0x141dfa6ed: mov r9, r10
    r9 = v8193;

    // 0x141dfa6f0: xor r9, r8
    r9 = t371;

    // 0x141dfa6f3: imul r9, r8
    r9 = t372;

    // 0x141dfa6f7: mov rcx, r9
    rcx = v8391;

    // 0x141dfa6fa: shr rcx, 0x3c
    rcx = t373;

    // 0x141dfa6fe: mov rax, r9
    rax = v8391;

    // 0x141dfa701: shr rax, 0x20
    rax = t374;

    // 0x141dfa705: shr rax, cl
    rax = t375;

    // 0x141dfa708: imul rdx, rsi
    rdx = t376;

    // 0x141dfa70c: xor rax, r9
    rax = t377;

    // 0x141dfa70f: imul rax, r8
    rax = t378;

    // 0x141dfa713: xor rdx, rax
    rdx = t379;

    // 0x141dfa720: mov r8, r10
    r8 = v8193;

    // 0x141dfa723: xor r8, rsi
    r8 = t380;

    // 0x141dfa726: imul r8, rsi
    r8 = t381;

    // 0x141dfa72a: mov rcx, r8
    rcx = v8453;

    // 0x141dfa72d: shr rcx, 0x3c
    rcx = t382;

    // 0x141dfa731: mov r9, r8
    r9 = v8453;

    // 0x141dfa734: shr r9, 0x20
    r9 = t383;

    // 0x141dfa738: shr r9, cl
    r9 = t384;

    // 0x141dfa745: xor rcx, rdx
    rcx = t385;

    // 0x141dfa748: xor r9, r8
    r9 = t386;

    // 0x141dfa74b: imul r9, rsi
    r9 = t387;

    // 0x141dfa74f: xor r9, rax
    r9 = t388;

    // 0x141dfa75c: xor rdx, r9
    rdx = t389;

    // 0x141dfa75f: mov ebx, r11d
    rbx = t390;

    // 0x141dfa762: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7220;

    // 0x141dfa766: and bl, sil
    rbx = t391;

    // 0x141dfa773: sub r8, rdi
    r8 = t392;

    // 0x141dfa776: movzx r9d, bl
    r9 = t393;

    // 0x141dfa77e: imul r8, r9
    r8 = t394;

    // 0x141dfa782: or rdx, rcx
    rdx = t395;

    // 0x141dfa785: sete dl
    rdx = t396;

    // 0x141dfa788: and dl, sil
    rdx = t397;

    // 0x141dfa795: mov rbx, r10
    rbx = v8193;

    // 0x141dfa79c: mov r9, r10
    r9 = v8193;

    // 0x141dfa79f: xor r9, rsi
    r9 = t398;

    // 0x141dfa7a2: imul r9, rsi
    r9 = t399;

    // 0x141dfa7a6: mov rcx, r9
    rcx = v8599;

    // 0x141dfa7a9: shr rcx, 0x3c
    rcx = t400;

    // 0x141dfa7ad: mov r10, r9
    r10 = v8599;

    // 0x141dfa7b0: shr r10, 0x20
    r10 = t401;

    // 0x141dfa7b4: shr r10, cl
    r10 = t402;

    // 0x141dfa7b7: xor r10, r9
    r10 = t403;

    // 0x141dfa7ba: imul r10, rsi
    r10 = t404;

    // 0x141dfa7be: xor r10, rax
    r10 = t405;

    // 0x141dfa7d0: sete sil
    rsi = t406;

    // 0x141dfa7d4: mov r10, rsi
    r10 = v8663;

    // 0x141dfa7e1: mov r9, rbx
    r9 = v8577;

    // 0x141dfa7e4: xor r9, rsi
    r9 = t407;

    // 0x141dfa7e7: imul r9, rsi
    r9 = t408;

    // 0x141dfa7eb: mov rcx, r9
    rcx = v8678;

    // 0x141dfa7ee: shr rcx, 0x3c
    rcx = t409;

    // 0x141dfa7f2: mov rbx, r9
    rbx = v8678;

    // 0x141dfa7f5: shr rbx, 0x20
    rbx = t410;

    // 0x141dfa7f9: shr rbx, cl
    rbx = t411;

    // 0x141dfa7fc: movzx ecx, dl
    rcx = t412;

    // 0x141dfa7ff: and r10d, ecx
    r10 = t413;

    // 0x141dfa806: xor rbx, r9
    rbx = t414;

    // 0x141dfa809: imul rbx, rsi
    rbx = t415;

    // 0x141dfa80d: xor rbx, rax
    rbx = t416;

    // 0x141dfa814: mov rax, rbx
    rax = v8741;

    // 0x141dfa817: sub rax, rdi
    rax = t417;

    // 0x141dfa81a: sub rax, r8
    rax = t418;

    // 0x141dfa827: mov r12, r14
    r12 = v8207;

    // 0x141dfa82a: mov rbx, r14
    rbx = v8207;

    // 0x141dfa82d: xor rbx, r9
    rbx = t419;

    // 0x141dfa830: imul rbx, r9
    rbx = t420;

    // 0x141dfa834: mov rcx, rbx
    rcx = v8790;

    // 0x141dfa837: shr rcx, 0x3c
    rcx = t421;

    // 0x141dfa83b: mov rdx, rbx
    rdx = v8790;

    // 0x141dfa83e: shr rdx, 0x20
    rdx = t422;

    // 0x141dfa842: shr rdx, cl
    rdx = t423;

    // 0x141dfa84f: add rsi, rax
    rsi = t424;

    // 0x141dfa852: xor rdx, rbx
    rdx = t425;

    // 0x141dfa855: imul rdx, r9
    rdx = t426;

    // 0x141dfa863: mov rbx, r14
    rbx = v8207;

    // 0x141dfa866: xor rbx, r9
    rbx = t427;

    // 0x141dfa869: imul rbx, r9
    rbx = t428;

    // 0x141dfa86d: mov rcx, rbx
    rcx = v8851;

    // 0x141dfa870: shr rcx, 0x3c
    rcx = t429;

    // 0x141dfa874: mov rax, rbx
    rax = v8851;

    // 0x141dfa877: shr rax, 0x20
    rax = t430;

    // 0x141dfa87b: shr rax, cl
    rax = t431;

    // 0x141dfa87e: xor rax, rbx
    rax = t432;

    // 0x141dfa881: imul rax, r9
    rax = t433;

    // 0x141dfa885: xor rdx, rax
    rdx = t434;

    // 0x141dfa892: xor rbx, rdx
    rbx = t435;

    // 0x141dfa89f: mov r9, r14
    r9 = v8207;

    // 0x141dfa8a2: xor r9, rdx
    r9 = t436;

    // 0x141dfa8a5: imul r9, rdx
    r9 = t437;

    // 0x141dfa8a9: mov rcx, r9
    rcx = v8918;

    // 0x141dfa8ac: shr rcx, 0x3c
    rcx = t438;

    // 0x141dfa8b0: mov r14, r9
    r14 = v8918;

    // 0x141dfa8b3: shr r14, 0x20
    r14 = t439;

    // 0x141dfa8b7: shr r14, cl
    r14 = t440;

    // 0x141dfa8ba: xor r14, r9
    r14 = t441;

    // 0x141dfa8bd: imul r14, rdx
    r14 = t442;

    // 0x141dfa8c1: xor r14, rax
    r14 = t443;

    // 0x141dfa8ce: xor rcx, r14
    rcx = t444;

    // 0x141dfa8d1: imul rsi, r10
    rsi = t445;

    // 0x141dfa8d5: mov r14d, r11d
    r14 = t446;

    // 0x141dfa8d8: mov r10, qword ptr [rbp - 0x18]
    r10 = v6955;

    // 0x141dfa8dc: and r14b, r10b
    r14 = t447;

    // 0x141dfa8df: lea r9, [r8 + rsi]
    r9 = t448;

    // 0x141dfa8e3: add r9, rdi
    r9 = t449;

    // 0x141dfa8f0: sub rdx, r9
    rdx = t450;

    // 0x141dfa8f3: movzx r14d, r14b
    r14 = t451;

    // 0x141dfa8fb: imul rdx, r14
    rdx = t452;

    // 0x141dfa8ff: or rcx, rbx
    rcx = t453;

    // 0x141dfa902: sete bl
    rbx = t454;

    // 0x141dfa90f: mov r13, r12
    r13 = v8779;

    // 0x141dfa912: xor r13, r14
    r13 = t455;

    // 0x141dfa915: imul r13, r14
    r13 = t456;

    // 0x141dfa919: mov rcx, r13
    rcx = v9049;

    // 0x141dfa91c: shr rcx, 0x3c
    rcx = t457;

    // 0x141dfa920: mov r15, r13
    r15 = v9049;

    // 0x141dfa923: shr r15, 0x20
    r15 = t458;

    // 0x141dfa927: shr r15, cl
    r15 = t459;

    // 0x141dfa92a: and bl, r10b
    rbx = t460;

    // 0x141dfa92d: xor r15, r13
    r15 = t461;

    // 0x141dfa930: imul r15, r14
    r15 = t462;

    // 0x141dfa934: xor r15, rax
    r15 = t463;

    // 0x141dfa947: sete r10b
    r10 = t464;

    // 0x141dfa94b: mov r13, r10
    r13 = v9120;

    // 0x141dfa958: mov r10, r12
    r10 = v8779;

    // 0x141dfa95b: xor r10, r14
    r10 = t465;

    // 0x141dfa95e: imul r10, r14
    r10 = t466;

    // 0x141dfa962: mov rcx, r10
    rcx = v9135;

    // 0x141dfa965: shr rcx, 0x3c
    rcx = t467;

    // 0x141dfa969: mov r15, r10
    r15 = v9135;

    // 0x141dfa96c: shr r15, 0x20
    r15 = t468;

    // 0x141dfa970: shr r15, cl
    r15 = t469;

    // 0x141dfa973: movzx ecx, bl
    rcx = t470;

    // 0x141dfa976: mov rbx, r13
    rbx = v9122;

    // 0x141dfa979: and ebx, ecx
    rbx = t471;

    // 0x141dfa97b: xor r15, r10
    r15 = t472;

    // 0x141dfa97e: imul r15, r14
    r15 = t473;

    // 0x141dfa982: xor r15, rax
    r15 = t474;

    // 0x141dfa985: mov rax, r15
    rax = v9189;

    // 0x141dfa988: sub rax, rdi
    rax = t475;

    // 0x141dfa98b: sub rax, r8
    rax = t476;

    // 0x141dfa98e: sub rax, rsi
    rax = t477;

    // 0x141dfa991: sub rax, rdx
    rax = t478;

    // 0x141dfa99e: add rsi, rax
    rsi = t479;

    // 0x141dfa9a1: add r9, qword ptr [rbp - 0x30]
    r9 = t480;

    // 0x141dfa9a5: add r9, rdx
    r9 = t481;

    // 0x141dfa9a8: imul rsi, rbx
    rsi = t482;

    // 0x141dfa9b6: add r9, rax
    r9 = t483;

    // 0x141dfa9b9: add r9, rsi
    r9 = t484;

    // 0x141dfa9ca: xor rax, r11
    rax = t485;

    // 0x141dfa9cd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6890;

    // 0x141dfa9d1: sub rcx, rax
    rcx = t486;

    // 0x141dfa9de: add r8, rcx
    r8 = t487;

    // 0x141dfa9eb: add rdi, rax
    rdi = t488;

    // 0x141dfa9f8: xor rdx, r11
    rdx = t489;

    // 0x141dfaa05: xor rax, r11
    rax = t490;

    // 0x141dfaa16: xor r13, r11
    r13 = t491;

    // 0x141dfaa19: mov esi, r11d
    rsi = t492;

    // 0x141dfaa1c: not sil
    rsi = t493;

    // 0x141dfaa1f: or sil, byte ptr [rbp - 0x28]
    rsi = t494;

    // 0x141dfaa23: movzx r11d, sil
    r11 = t495;

    // 0x141dfaa27: and r11d, 1
    r11 = t496;

    // 0x141dfaa2b: or r11, rbx
    r11 = t497;

    // 0x141dfaa2e: imul r8, r11
    r8 = t498;

    // 0x141dfaa32: add rdi, r8
    rdi = t499;

    // 0x141dfaa35: mov r12, qword ptr [rbp - 0x70]
    r12 = v6772;

    // 0x141dfaa42: mov r8, qword ptr [rbp - 0x88]
    r8 = v7017;

    // 0x141dfaa49: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6916;

    // 0x141dfaa4d: sub rcx, r8
    rcx = v9435;

    // 0x141dfaa50: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8055;

    // 0x141dfaa54: or rsi, qword ptr [rbp - 8]
    rsi = t500;

    // 0x141dfaa62: imul rdi, rsi
    rdi = t501;

    // 0x141dfaa76: imul rax, rsi
    rax = t502;

    // 0x141dfaa7e: mov r9, qword ptr [rbp - 0x58]
    r9 = v8542;

    // 0x141dfaa82: or rsi, r9
    rsi = t503;

    // 0x141dfaa85: mov r10, qword ptr [rbp - 0x40]
    r10 = v8712;

    // 0x141dfaa89: or rsi, r10
    rsi = t504;

    // 0x141dfaa8c: imul rsi, rcx
    rsi = t505;

    // 0x141dfaa90: mov rax, qword ptr [rbp - 0x98]
    rax = v7161;

    // 0x141dfaa97: sub rax, r8
    rax = v9507;

    // 0x141dfaa9a: add r8, rsi
    r8 = v9503;

    // 0x141dfaa9d: sub rax, rsi
    rax = t506;

    // 0x141dfaaa0: sub rcx, rsi
    rcx = t507;

    // 0x141dfaaa3: mov r14, qword ptr [rbp - 0x38]
    r14 = v9012;

    // 0x141dfaaa7: imul rax, r14
    rax = t508;

    // 0x141dfaaab: add r8, rax
    r8 = t509;

    // 0x141dfaaae: sub rcx, rax
    rcx = t510;

    // 0x141dfaab1: imul rcx, rbx
    rcx = t511;

    // 0x141dfaab5: add rcx, r8
    rcx = t512;

    // 0x141dfaac0: mov rax, qword ptr [rbp - 0xa0]
    rax = v7002;

    // 0x141dfaac7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6918;

    // 0x141dfaace: sub rax, rdx
    rax = t513;

    // 0x141dfaadb: add rsi, rax
    rsi = t514;

    // 0x141dfaade: imul rsi, r11
    rsi = t515;

    // 0x141dfaae2: add rdx, rcx
    rdx = t516;

    // 0x141dfaaef: add r8, rdx
    r8 = t517;

    // 0x141dfaaf2: add r8, rsi
    r8 = t518;

    // 0x141dfaafd: mov rax, qword ptr [rbp - 0x50]
    rax = v8193;

    // 0x141dfab01: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9339;

    // 0x141dfab05: sub rax, rsi
    rax = t519;

    // 0x141dfab12: add rdx, rax
    rdx = t520;

    // 0x141dfab15: or r9, r10
    r9 = t521;

    // 0x141dfab18: imul rdx, r9
    rdx = t522;

    // 0x141dfab1c: add rdx, rsi
    rdx = t523;

    // 0x141dfab29: sub rax, rdx
    rax = t524;

    // 0x141dfab36: add rsi, rdx
    rsi = t525;

    // 0x141dfab39: imul rax, rbx
    rax = t526;

    // 0x141dfab3d: add rsi, rax
    rsi = t527;

    // 0x141dfab52: add rax, qword ptr [rbp - 0x68]
    rax = t528;

    // 0x141dfab56: imul rax, qword ptr [rbp - 8]
    rax = t529;

    // 0x141dfab5b: mov r11, qword ptr [rbp - 0x90]
    r11 = v6996;

    // 0x141dfab62: mov r8, qword ptr [rbp - 0x30]
    r8 = v6877;

    // 0x141dfab66: lea rdx, [r11 + r8]
    rdx = t530;

    // 0x141dfab6a: lea rsi, [r11 + rax]
    rsi = t531;

    // 0x141dfab6e: add r8, rsi
    r8 = t532;

    // 0x141dfab71: sub r13, r8
    r13 = t533;

    // 0x141dfab7e: add r8, r13
    r8 = t534;

    // 0x141dfab81: sub r15, rsi
    r15 = t535;

    // 0x141dfab84: imul r8, r9
    r8 = t536;

    // 0x141dfab88: sub r15, r8
    r15 = t537;

    // 0x141dfab95: add rsi, r15
    rsi = t538;

    // 0x141dfab98: add rax, rdx
    rax = t539;

    // 0x141dfab9b: add rax, r8
    rax = t540;

    // 0x141dfab9e: imul rsi, rbx
    rsi = t541;

    // 0x141dfaba2: add rax, rsi
    rax = t542;

    // 0x141dfabaf: add rax, rsi
    rax = t543;

    // 0x141dfabb2: add rax, 0xd77a9
    rax = t544;

    // 0x141dfabca: add rax, qword ptr [rbp - 0x10]
    rax = t545;

    // 0x141dfabce: imul rax, r10
    rax = t546;

    // 0x141dfabd2: add rdx, rsi
    rdx = t547;

    // 0x141dfabd5: add rdx, rax
    rdx = t548;

    // 0x141dfabea: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9470;

    // 0x141dfabee: add rax, rcx
    rax = t549;

    // 0x141dfabf1: imul rax, r9
    rax = t550;

    // 0x141dfabf5: sub rcx, rax
    rcx = t551;

    // 0x141dfac02: add rdx, rcx
    rdx = t552;

    // 0x141dfac05: imul rdx, r14
    rdx = t553;

    // 0x141dfac09: sub rcx, rdx
    rcx = t554;

    // 0x141dfac16: add rcx, rsi
    rcx = t555;

    // 0x141dfac19: add rcx, 0xc2b2
    rcx = t556;

    // 0x141dfac20: imul rcx, rbx
    rcx = t557;

    // 0x141dfac24: add rdi, r11
    rdi = t558;

    // 0x141dfac27: add rdi, rax
    rdi = t559;

    // 0x141dfac2a: add rdi, rdx
    rdi = t560;

    // 0x141dfac2d: add rdi, rcx
    rdi = t561;

    // 0x141dfac3a: add rax, rdi
    rax = t562;

    // 0x141dfac3d: add rax, qword ptr [rbp - 0x18]
    rax = t563;

    // 0x141dfac41: add rsp, 0xa8
    rsp = t564;

    // 0x141dfac48: pop rbp
    rbp = v5951;
    rsp = t565;

    // 0x14043593e: mov rsp, r12
    rsp = v9409;

    // 0x140435941: call 0x14038d18e
    rsp = t566;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9401;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v9567;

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
    rax = v9638;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t567;

    // 0x140435946: lea rsp, [rsp + 0x1c0]
    rsp = t568;

    // 0x14043594e: ret
    rsp = t569;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t570;
    *(uint8_t*)0x7fff001fee4e = t571;
    *(uint8_t*)0x7fff001fee4d = t572;
    *(uint8_t*)0x7fff001fee4c = t573;
    *(uint8_t*)0x7fff001fee4b = t574;
    *(uint8_t*)0x7fff001fee4a = t575;
    *(uint8_t*)0x7fff001fee49 = t576;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t577;
    *(uint8_t*)0x7fff001fee76 = t578;
    *(uint8_t*)0x7fff001fee75 = t579;
    *(uint8_t*)0x7fff001fee74 = t580;
    *(uint8_t*)0x7fff001fee73 = t581;
    *(uint8_t*)0x7fff001fee72 = t582;
    *(uint8_t*)0x7fff001fee71 = t583;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t584;
    *(uint8_t*)0x7fff001fee96 = t585;
    *(uint8_t*)0x7fff001fee95 = t586;
    *(uint8_t*)0x7fff001fee94 = t587;
    *(uint8_t*)0x7fff001fee93 = t588;
    *(uint8_t*)0x7fff001fee92 = t589;
    *(uint8_t*)0x7fff001fee91 = t590;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t591;
    *(uint8_t*)0x7fff001feece = t592;
    *(uint8_t*)0x7fff001feecd = t593;
    *(uint8_t*)0x7fff001feecc = t594;
    *(uint8_t*)0x7fff001feecb = t595;
    *(uint8_t*)0x7fff001feeca = t596;
    *(uint8_t*)0x7fff001feec9 = t597;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t598;
    *(uint8_t*)0x7fff001fee26 = t599;
    *(uint8_t*)0x7fff001fee25 = t600;
    *(uint8_t*)0x7fff001fee24 = t601;
    *(uint8_t*)0x7fff001fee23 = t602;
    *(uint8_t*)0x7fff001fee22 = t603;
    *(uint8_t*)0x7fff001fee21 = t604;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t605;
    *(uint8_t*)0x7fff001fef2e = t606;
    *(uint8_t*)0x7fff001fef2d = t607;
    *(uint8_t*)0x7fff001fef2c = t608;
    *(uint8_t*)0x7fff001fef2b = t609;
    *(uint8_t*)0x7fff001fef2a = t610;
    *(uint8_t*)0x7fff001fef29 = t611;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t612;
    *(uint8_t*)0x7fff001fef3e = t613;
    *(uint8_t*)0x7fff001fef3d = t614;
    *(uint8_t*)0x7fff001fef3c = t615;
    *(uint8_t*)0x7fff001fef3b = t616;
    *(uint8_t*)0x7fff001fef3a = t617;
    *(uint8_t*)0x7fff001fef39 = t618;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t619;
    *(uint8_t*)0x7fff001fef46 = t620;
    *(uint8_t*)0x7fff001fef45 = t621;
    *(uint8_t*)0x7fff001fef44 = t622;
    *(uint8_t*)0x7fff001fef43 = t623;
    *(uint8_t*)0x7fff001fef42 = t624;
    *(uint8_t*)0x7fff001fef41 = t625;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t626;
    *(uint8_t*)0x7fff001fef66 = t627;
    *(uint8_t*)0x7fff001fef65 = t628;
    *(uint8_t*)0x7fff001fef64 = t629;
    *(uint8_t*)0x7fff001fef63 = t630;
    *(uint8_t*)0x7fff001fef62 = t631;
    *(uint8_t*)0x7fff001fef61 = t632;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t633;
    *(uint8_t*)0x7fff001fef96 = t634;
    *(uint8_t*)0x7fff001fef95 = t635;
    *(uint8_t*)0x7fff001fef94 = t636;
    *(uint8_t*)0x7fff001fef93 = t637;
    *(uint8_t*)0x7fff001fef92 = t638;
    *(uint8_t*)0x7fff001fef91 = t639;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t640;
    *(uint8_t*)0x7fff001fef9e = t641;
    *(uint8_t*)0x7fff001fef9d = t642;
    *(uint8_t*)0x7fff001fef9c = t643;
    *(uint8_t*)0x7fff001fef9b = t644;
    *(uint8_t*)0x7fff001fef9a = t645;
    *(uint8_t*)0x7fff001fef99 = t646;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t647;
    *(uint8_t*)0x7fff001fefb6 = t648;
    *(uint8_t*)0x7fff001fefb5 = t649;
    *(uint8_t*)0x7fff001fefb4 = t650;
    *(uint8_t*)0x7fff001fefb3 = t651;
    *(uint8_t*)0x7fff001fefb2 = t652;
    *(uint8_t*)0x7fff001fefb1 = t653;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140410eb9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140021a33: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140021a41: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140021a56: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141dfa1c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t626;
    *(uint8_t*)0x7fff001fee36 = t627;
    *(uint8_t*)0x7fff001fee35 = t628;
    *(uint8_t*)0x7fff001fee34 = t629;
    *(uint8_t*)0x7fff001fee33 = t630;
    *(uint8_t*)0x7fff001fee32 = t631;
    *(uint8_t*)0x7fff001fee31 = t632;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dfa1cf: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141dfa1d8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t654;
    *(uint8_t*)0x7fff001fee16 = t655;
    *(uint8_t*)0x7fff001fee15 = t656;
    *(uint8_t*)0x7fff001fee14 = t657;
    *(uint8_t*)0x7fff001fee13 = t658;
    *(uint8_t*)0x7fff001fee12 = t659;
    *(uint8_t*)0x7fff001fee11 = t660;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x141dfa1e1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t661;
    *(uint8_t*)0x7fff001fedee = t662;
    *(uint8_t*)0x7fff001feded = t663;
    *(uint8_t*)0x7fff001fedec = t664;
    *(uint8_t*)0x7fff001fedeb = t665;
    *(uint8_t*)0x7fff001fedea = t666;
    *(uint8_t*)0x7fff001fede9 = t667;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x141dfa207: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa246d6f47d6c6ea9;

    // 0x141dfa21a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa246d6f47d6c6eaa;

    // 0x141dfa261: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2930;

    // 0x141dfa278: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xb4;
    *(uint8_t*)0x7fff001fedae = 0x26;
    *(uint8_t*)0x7fff001fedad = 0xbd;
    *(uint8_t*)0x7fff001fedac = 0x2a;
    *(uint8_t*)0x7fff001fedab = 0x66;
    *(uint8_t*)0x7fff001fedaa = 0xc8;
    *(uint8_t*)0x7fff001feda9 = 0xd5;
    *(uint64_t*)0x7fff001feda8 = v2945;

    // 0x141dfa27f: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fed8f = t668;
    *(uint8_t*)0x7fff001fed8e = t669;
    *(uint8_t*)0x7fff001fed8d = t670;
    *(uint8_t*)0x7fff001fed8c = t671;
    *(uint8_t*)0x7fff001fed8b = t672;
    *(uint8_t*)0x7fff001fed8a = t673;
    *(uint8_t*)0x7fff001fed89 = t674;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x141dfa283: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t668;
    *(uint8_t*)0x7fff001fedbe = t669;
    *(uint8_t*)0x7fff001fedbd = t670;
    *(uint8_t*)0x7fff001fedbc = t671;
    *(uint8_t*)0x7fff001fedbb = t672;
    *(uint8_t*)0x7fff001fedba = t673;
    *(uint8_t*)0x7fff001fedb9 = t674;
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x141dfa2c3: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed88 = v3010;

    // 0x141dfa2da: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2924;

    // 0x141dfa2fb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xce;
    *(uint8_t*)0x7fff001fed9e = 0x33;
    *(uint8_t*)0x7fff001fed9d = 0xda;
    *(uint8_t*)0x7fff001fed9c = 0xef;
    *(uint8_t*)0x7fff001fed9b = 0x6;
    *(uint8_t*)0x7fff001fed9a = 0xd;
    *(uint8_t*)0x7fff001fed99 = 0x77;
    *(uint64_t*)0x7fff001fed98 = v3089;

    // 0x141dfa302: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0x33;
    *(uint8_t*)0x7fff001fed8d = 0xda;
    *(uint8_t*)0x7fff001fed8c = 0xef;
    *(uint8_t*)0x7fff001fed8b = 0x6;
    *(uint8_t*)0x7fff001fed8a = 0xd;
    *(uint8_t*)0x7fff001fed89 = 0x77;
    *(uint64_t*)0x7fff001fed88 = v3089;

    // 0x141dfa310: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x294ee1995f60f64d;

    // 0x141dfa323: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x294ee1995f60f64e;

    // 0x141dfa32d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3148;

    // 0x141dfa35b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t675;
    *(uint8_t*)0x7fff001fee2e = t676;
    *(uint8_t*)0x7fff001fee2d = t677;
    *(uint8_t*)0x7fff001fee2c = t678;
    *(uint8_t*)0x7fff001fee2b = t679;
    *(uint8_t*)0x7fff001fee2a = t680;
    *(uint8_t*)0x7fff001fee29 = t681;
    *(uint64_t*)0x7fff001fee28 = v3204;

    // 0x141dfa3b3: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x141dfa3cd: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2883;

    // 0x141dfa404: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141dfa4cb: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3651;

    // 0x141dfa512: cmp r12, rax
    *(bytes<0>*)<sym> = t682;

    // 0x141dfa519: and r15d, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x141dfa52d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x417bfc1cf5f09bde;

    // 0x141dfa5e5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3979;

    // 0x141dfa629: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3283;

    // 0x141dfa646: cmp r14, rcx
    *(bytes<0>*)<sym> = t684;

    // 0x141dfa65d: movzx edx, r9b
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x141dfa689: and r8d, edx
    *(bytes<0>*)<sym> = t687;

    // 0x141dfa68c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t688;
    *(uint8_t*)0x7fff001fee2e = t689;
    *(uint8_t*)0x7fff001fee2d = t690;
    *(uint8_t*)0x7fff001fee2c = t691;
    *(uint8_t*)0x7fff001fee2b = t692;
    *(uint8_t*)0x7fff001fee2a = t693;
    *(uint8_t*)0x7fff001fee29 = t694;
    *(uint64_t*)0x7fff001fee28 = v4170;

    // 0x141dfa69a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t695;
    *(uint8_t*)0x7fff001fedce = t696;
    *(uint8_t*)0x7fff001fedcd = t697;
    *(uint8_t*)0x7fff001fedcc = t698;
    *(uint8_t*)0x7fff001fedcb = t699;
    *(uint8_t*)0x7fff001fedca = t700;
    *(uint8_t*)0x7fff001fedc9 = t701;
    *(uint64_t*)0x7fff001fedc8 = v4199;

    // 0x141dfa77a: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4463;

    // 0x141dfa798: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4117;

    // 0x141dfa7cd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x695aafa2cfb33b46;

    // 0x141dfa802: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4630;

    // 0x141dfa810: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4659;

    // 0x141dfa8f7: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4927;

    // 0x141dfa944: cmp r15, rcx
    *(bytes<0>*)<sym> = t702;

    // 0x141dfa9bc: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t703;
    *(uint8_t*)0x7fff001fee1e = t704;
    *(uint8_t*)0x7fff001fee1d = t705;
    *(uint8_t*)0x7fff001fee1c = t706;
    *(uint8_t*)0x7fff001fee1b = t707;
    *(uint8_t*)0x7fff001fee1a = t708;
    *(uint8_t*)0x7fff001fee19 = t709;
    *(uint64_t*)0x7fff001fee18 = v5182;

    // 0x141dfaa08: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5251;

    // 0x141dfaa39: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t703;
    *(uint8_t*)0x7fff001fee46 = t704;
    *(uint8_t*)0x7fff001fee45 = t705;
    *(uint8_t*)0x7fff001fee44 = t706;
    *(uint8_t*)0x7fff001fee43 = t707;
    *(uint8_t*)0x7fff001fee42 = t708;
    *(uint8_t*)0x7fff001fee41 = t709;
    *(uint64_t*)0x7fff001fee40 = v5182;

    // 0x141dfaa3d: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t710;
    *(uint8_t*)0x7fff001fee4e = t711;
    *(uint8_t*)0x7fff001fee4d = t712;
    *(uint8_t*)0x7fff001fee4c = t713;
    *(uint8_t*)0x7fff001fee4b = t714;
    *(uint8_t*)0x7fff001fee4a = t715;
    *(uint8_t*)0x7fff001fee49 = t716;
    *(uint64_t*)0x7fff001fee48 = v5309;

    // 0x141dfaa7a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t717;
    *(uint8_t*)0x7fff001fee0e = t718;
    *(uint8_t*)0x7fff001fee0d = t719;
    *(uint8_t*)0x7fff001fee0c = t720;
    *(uint8_t*)0x7fff001fee0b = t721;
    *(uint8_t*)0x7fff001fee0a = t722;
    *(uint8_t*)0x7fff001fee09 = t723;
    *(uint64_t*)0x7fff001fee08 = v5378;

    // 0x141dfaab8: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t724;
    *(uint8_t*)0x7fff001feece = t725;
    *(uint8_t*)0x7fff001feecd = t726;
    *(uint8_t*)0x7fff001feecc = t727;
    *(uint8_t*)0x7fff001feecb = t728;
    *(uint8_t*)0x7fff001feeca = t729;
    *(uint8_t*)0x7fff001feec9 = t730;
    *(uint64_t*)0x7fff001feec8 = v5475;

    // 0x141dfaaf5: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v5546;

    // 0x141dfab40: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5630;

    // 0x141dfabb8: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v5765;

    // 0x141dfabd8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v5806;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5955;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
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
    *(bytes<0>*)<sym> = t738;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v6041;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t739;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6102;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t740;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6193;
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
    *(bytes<0>*)<sym> = t741;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6254;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t742;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5555;
    *(uint8_t*)0x7fff001fef8e = v5556;
    *(uint8_t*)0x7fff001fef8d = v5557;
    *(uint8_t*)0x7fff001fef8c = v5558;
    *(uint8_t*)0x7fff001fef8b = v5559;
    *(uint8_t*)0x7fff001fef8a = v5560;
    *(uint8_t*)0x7fff001fef89 = v5561;
    *(uint128_t*)0x7fff001fef88 = v6285;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t743;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6316;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t744;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5484;
    *(uint8_t*)0x7fff001fef26 = v5485;
    *(uint8_t*)0x7fff001fef25 = v5486;
    *(uint8_t*)0x7fff001fef24 = v5487;
    *(uint8_t*)0x7fff001fef23 = v5488;
    *(uint8_t*)0x7fff001fef22 = v5489;
    *(uint8_t*)0x7fff001fef21 = v5490;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6497;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t745;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6588;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t746;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6649;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t747;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5331;
    *(uint8_t*)0x7fff001feea6 = v5332;
    *(uint8_t*)0x7fff001feea5 = v5333;
    *(uint8_t*)0x7fff001feea4 = v5334;
    *(uint8_t*)0x7fff001feea3 = v5335;
    *(uint8_t*)0x7fff001feea2 = v5336;
    *(uint8_t*)0x7fff001feea1 = v5337;
    *(uint8_t*)0x7fff001fee9f = v5320;
    *(uint8_t*)0x7fff001fee9e = v5321;
    *(uint8_t*)0x7fff001fee9d = v5322;
    *(uint8_t*)0x7fff001fee9c = v5323;
    *(uint8_t*)0x7fff001fee9b = v5324;
    *(uint8_t*)0x7fff001fee9a = v5325;
    *(uint8_t*)0x7fff001fee99 = v5326;
    *(uint128_t*)0x7fff001fee98 = v6740;

    // 0x1400ae634: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t748;
    *(uint8_t*)0x7fff001fee9e = t749;
    *(uint8_t*)0x7fff001fee9d = t750;
    *(uint8_t*)0x7fff001fee9c = t751;
    *(uint8_t*)0x7fff001fee9b = t752;
    *(uint8_t*)0x7fff001fee9a = t753;
    *(uint8_t*)0x7fff001fee99 = t754;
    *(uint64_t*)0x7fff001fee98 = v6795;

    // 0x1400ae645: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t755;
    *(uint8_t*)0x7fff001ff03e = t756;
    *(uint8_t*)0x7fff001ff03d = t757;
    *(uint8_t*)0x7fff001ff03c = t758;
    *(uint8_t*)0x7fff001ff03b = t759;
    *(uint8_t*)0x7fff001ff03a = t760;
    *(uint8_t*)0x7fff001ff039 = t761;
    *(uint64_t*)0x7fff001ff038 = v6816;

    // 0x141dfa1c0: push rbp
    *(uint8_t*)0x7fff001fee87 = t762;
    *(uint8_t*)0x7fff001fee86 = t763;
    *(uint8_t*)0x7fff001fee85 = t764;
    *(uint8_t*)0x7fff001fee84 = t765;
    *(uint8_t*)0x7fff001fee83 = t766;
    *(uint8_t*)0x7fff001fee82 = t767;
    *(uint8_t*)0x7fff001fee81 = t768;
    *(uint64_t*)0x7fff001fee80 = v5951;

    // 0x141dfa1cf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee57 = t769;
    *(uint8_t*)0x7fff001fee56 = t770;
    *(uint8_t*)0x7fff001fee55 = t771;
    *(uint8_t*)0x7fff001fee54 = t772;
    *(uint8_t*)0x7fff001fee53 = t773;
    *(uint8_t*)0x7fff001fee52 = t774;
    *(uint8_t*)0x7fff001fee51 = t775;
    *(uint64_t*)0x7fff001fee50 = v6877;

    // 0x141dfa1d8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t776;
    *(uint8_t*)0x7fff001fee66 = t777;
    *(uint8_t*)0x7fff001fee65 = t778;
    *(uint8_t*)0x7fff001fee64 = t779;
    *(uint8_t*)0x7fff001fee63 = t780;
    *(uint8_t*)0x7fff001fee62 = t781;
    *(uint8_t*)0x7fff001fee61 = t782;
    *(uint64_t*)0x7fff001fee60 = v6890;

    // 0x141dfa1e1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = t783;
    *(uint8_t*)0x7fff001fee3e = t784;
    *(uint8_t*)0x7fff001fee3d = t785;
    *(uint8_t*)0x7fff001fee3c = t786;
    *(uint8_t*)0x7fff001fee3b = t787;
    *(uint8_t*)0x7fff001fee3a = t788;
    *(uint8_t*)0x7fff001fee39 = t789;
    *(uint64_t*)0x7fff001fee38 = v6903;

    // 0x141dfa207: cmp r11, rax
    *(bytes<0>*)<sym> = t790;

    // 0x141dfa21a: cmp r11, rax
    *(bytes<0>*)<sym> = t791;

    // 0x141dfa261: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7002;

    // 0x141dfa278: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7017;

    // 0x141dfa27f: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001feddf = t792;
    *(uint8_t*)0x7fff001fedde = t793;
    *(uint8_t*)0x7fff001feddd = t794;
    *(uint8_t*)0x7fff001feddc = t795;
    *(uint8_t*)0x7fff001feddb = t796;
    *(uint8_t*)0x7fff001fedda = t797;
    *(uint8_t*)0x7fff001fedd9 = t798;
    *(uint64_t*)0x7fff001fedd8 = v6916;

    // 0x141dfa283: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fee0f = t792;
    *(uint8_t*)0x7fff001fee0e = t793;
    *(uint8_t*)0x7fff001fee0d = t794;
    *(uint8_t*)0x7fff001fee0c = t795;
    *(uint8_t*)0x7fff001fee0b = t796;
    *(uint8_t*)0x7fff001fee0a = t797;
    *(uint8_t*)0x7fff001fee09 = t798;
    *(uint64_t*)0x7fff001fee08 = v6916;

    // 0x141dfa2c3: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001feddf = t799;
    *(uint8_t*)0x7fff001fedde = t800;
    *(uint8_t*)0x7fff001feddd = t801;
    *(uint8_t*)0x7fff001feddc = t802;
    *(uint8_t*)0x7fff001feddb = t803;
    *(uint8_t*)0x7fff001fedda = t804;
    *(uint8_t*)0x7fff001fedd9 = t805;
    *(uint64_t*)0x7fff001fedd8 = v7082;

    // 0x141dfa2da: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v6996;

    // 0x141dfa2fb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fedef = t806;
    *(uint8_t*)0x7fff001fedee = t807;
    *(uint8_t*)0x7fff001feded = t808;
    *(uint8_t*)0x7fff001fedec = t809;
    *(uint8_t*)0x7fff001fedeb = t810;
    *(uint8_t*)0x7fff001fedea = t811;
    *(uint8_t*)0x7fff001fede9 = t812;
    *(uint64_t*)0x7fff001fede8 = v7161;

    // 0x141dfa302: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001feddf = t806;
    *(uint8_t*)0x7fff001fedde = t807;
    *(uint8_t*)0x7fff001feddd = t808;
    *(uint8_t*)0x7fff001feddc = t809;
    *(uint8_t*)0x7fff001feddb = t810;
    *(uint8_t*)0x7fff001fedda = t811;
    *(uint8_t*)0x7fff001fedd9 = t812;
    *(uint64_t*)0x7fff001fedd8 = v7161;

    // 0x141dfa310: cmp r11, rdx
    *(bytes<0>*)<sym> = t813;

    // 0x141dfa323: cmp r11, rdx
    *(bytes<0>*)<sym> = t814;

    // 0x141dfa32d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee70 = v7220;

    // 0x141dfa35b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee7f = t815;
    *(uint8_t*)0x7fff001fee7e = t816;
    *(uint8_t*)0x7fff001fee7d = t817;
    *(uint8_t*)0x7fff001fee7c = t818;
    *(uint8_t*)0x7fff001fee7b = t819;
    *(uint8_t*)0x7fff001fee7a = t820;
    *(uint8_t*)0x7fff001fee79 = t821;
    *(uint64_t*)0x7fff001fee78 = v7276;

    // 0x141dfa3b3: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v6918;

    // 0x141dfa3cd: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee68 = v6955;

    // 0x141dfa3d1: movzx eax, r8b
    *(bytes<0>*)<sym> = t822;
    *(bytes<0>*)<sym> = t823;

    // 0x141dfa404: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fee17 = t824;
    *(uint8_t*)0x7fff001fee16 = t825;
    *(uint8_t*)0x7fff001fee15 = t826;
    *(uint8_t*)0x7fff001fee14 = t827;
    *(uint8_t*)0x7fff001fee13 = t828;
    *(uint8_t*)0x7fff001fee12 = t829;
    *(uint8_t*)0x7fff001fee11 = t830;
    *(uint64_t*)0x7fff001fee10 = v6772;

    // 0x141dfa4cb: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee7f = t831;
    *(uint8_t*)0x7fff001fee7e = t832;
    *(uint8_t*)0x7fff001fee7d = t833;
    *(uint8_t*)0x7fff001fee7c = t834;
    *(uint8_t*)0x7fff001fee7b = t835;
    *(uint8_t*)0x7fff001fee7a = t836;
    *(uint8_t*)0x7fff001fee79 = t837;
    *(uint64_t*)0x7fff001fee78 = v7725;

    // 0x141dfa512: cmp r12, rax
    *(bytes<0>*)<sym> = t838;

    // 0x141dfa519: and r15d, r8d
    *(bytes<0>*)<sym> = t839;

    // 0x141dfa52d: cmp r11, rax
    *(bytes<0>*)<sym> = t840;

    // 0x141dfa5df: mov edx, r11d
    *(bytes<0>*)<sym> = t841;

    // 0x141dfa5e2: and edx, r9d
    *(bytes<0>*)<sym> = t842;

    // 0x141dfa5e5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fee27 = t843;
    *(uint8_t*)0x7fff001fee26 = t844;
    *(uint8_t*)0x7fff001fee25 = t845;
    *(uint8_t*)0x7fff001fee24 = t846;
    *(uint8_t*)0x7fff001fee23 = t847;
    *(uint8_t*)0x7fff001fee22 = t848;
    *(uint8_t*)0x7fff001fee21 = t849;
    *(uint64_t*)0x7fff001fee20 = v8055;

    // 0x141dfa629: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001feddf = t850;
    *(uint8_t*)0x7fff001fedde = t851;
    *(uint8_t*)0x7fff001feddd = t852;
    *(uint8_t*)0x7fff001feddc = t853;
    *(uint8_t*)0x7fff001feddb = t854;
    *(uint8_t*)0x7fff001fedda = t855;
    *(uint8_t*)0x7fff001fedd9 = t856;
    *(uint64_t*)0x7fff001fedd8 = v7355;

    // 0x141dfa646: cmp r14, rcx
    *(bytes<0>*)<sym> = t857;

    // 0x141dfa65d: movzx edx, r9b
    *(bytes<0>*)<sym> = t858;
    *(bytes<0>*)<sym> = t859;

    // 0x141dfa689: and r8d, edx
    *(bytes<0>*)<sym> = t860;

    // 0x141dfa68c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee7f = t861;
    *(uint8_t*)0x7fff001fee7e = t862;
    *(uint8_t*)0x7fff001fee7d = t863;
    *(uint8_t*)0x7fff001fee7c = t864;
    *(uint8_t*)0x7fff001fee7b = t865;
    *(uint8_t*)0x7fff001fee7a = t866;
    *(uint8_t*)0x7fff001fee79 = t867;
    *(uint64_t*)0x7fff001fee78 = v8246;

    // 0x141dfa69a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fee1f = t868;
    *(uint8_t*)0x7fff001fee1e = t869;
    *(uint8_t*)0x7fff001fee1d = t870;
    *(uint8_t*)0x7fff001fee1c = t871;
    *(uint8_t*)0x7fff001fee1b = t872;
    *(uint8_t*)0x7fff001fee1a = t873;
    *(uint8_t*)0x7fff001fee19 = t874;
    *(uint64_t*)0x7fff001fee18 = v8275;

    // 0x141dfa75f: mov ebx, r11d
    *(bytes<0>*)<sym> = t841;

    // 0x141dfa776: movzx r9d, bl
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x141dfa77a: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001fee2f = t877;
    *(uint8_t*)0x7fff001fee2e = t878;
    *(uint8_t*)0x7fff001fee2d = t879;
    *(uint8_t*)0x7fff001fee2c = t880;
    *(uint8_t*)0x7fff001fee2b = t881;
    *(uint8_t*)0x7fff001fee2a = t882;
    *(uint8_t*)0x7fff001fee29 = t883;
    *(uint64_t*)0x7fff001fee28 = v8542;

    // 0x141dfa798: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fee37 = t884;
    *(uint8_t*)0x7fff001fee36 = t885;
    *(uint8_t*)0x7fff001fee35 = t886;
    *(uint8_t*)0x7fff001fee34 = t887;
    *(uint8_t*)0x7fff001fee33 = t888;
    *(uint8_t*)0x7fff001fee32 = t889;
    *(uint8_t*)0x7fff001fee31 = t890;
    *(uint64_t*)0x7fff001fee30 = v8193;

    // 0x141dfa7cd: cmp r10, rcx
    *(bytes<0>*)<sym> = t891;

    // 0x141dfa7fc: movzx ecx, dl
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x141dfa7ff: and r10d, ecx
    *(bytes<0>*)<sym> = t894;

    // 0x141dfa802: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fee47 = t895;
    *(uint8_t*)0x7fff001fee46 = t896;
    *(uint8_t*)0x7fff001fee45 = t897;
    *(uint8_t*)0x7fff001fee44 = t898;
    *(uint8_t*)0x7fff001fee43 = t899;
    *(uint8_t*)0x7fff001fee42 = t900;
    *(uint8_t*)0x7fff001fee41 = t901;
    *(uint64_t*)0x7fff001fee40 = v8712;

    // 0x141dfa810: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee77 = t902;
    *(uint8_t*)0x7fff001fee76 = t903;
    *(uint8_t*)0x7fff001fee75 = t904;
    *(uint8_t*)0x7fff001fee74 = t905;
    *(uint8_t*)0x7fff001fee73 = t906;
    *(uint8_t*)0x7fff001fee72 = t907;
    *(uint8_t*)0x7fff001fee71 = t908;
    *(uint64_t*)0x7fff001fee70 = v8741;

    // 0x141dfa8d5: mov r14d, r11d
    *(bytes<0>*)<sym> = t841;

    // 0x141dfa8f3: movzx r14d, r14b
    *(bytes<0>*)<sym> = t909;
    *(bytes<0>*)<sym> = t910;

    // 0x141dfa8f7: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fee4f = t911;
    *(uint8_t*)0x7fff001fee4e = t912;
    *(uint8_t*)0x7fff001fee4d = t913;
    *(uint8_t*)0x7fff001fee4c = t914;
    *(uint8_t*)0x7fff001fee4b = t915;
    *(uint8_t*)0x7fff001fee4a = t916;
    *(uint8_t*)0x7fff001fee49 = t917;
    *(uint64_t*)0x7fff001fee48 = v9012;

    // 0x141dfa944: cmp r15, rcx
    *(bytes<0>*)<sym> = t918;

    // 0x141dfa973: movzx ecx, bl
    *(bytes<0>*)<sym> = t919;
    *(bytes<0>*)<sym> = t920;

    // 0x141dfa979: and ebx, ecx
    *(bytes<0>*)<sym> = t921;

    // 0x141dfa9bc: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee6f = t922;
    *(uint8_t*)0x7fff001fee6e = t923;
    *(uint8_t*)0x7fff001fee6d = t924;
    *(uint8_t*)0x7fff001fee6c = t925;
    *(uint8_t*)0x7fff001fee6b = t926;
    *(uint8_t*)0x7fff001fee6a = t927;
    *(uint8_t*)0x7fff001fee69 = t928;
    *(uint64_t*)0x7fff001fee68 = v9270;

    // 0x141dfaa08: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t929;
    *(uint8_t*)0x7fff001fee66 = t930;
    *(uint8_t*)0x7fff001fee65 = t931;
    *(uint8_t*)0x7fff001fee64 = t932;
    *(uint8_t*)0x7fff001fee63 = t933;
    *(uint8_t*)0x7fff001fee62 = t934;
    *(uint8_t*)0x7fff001fee61 = t935;
    *(uint64_t*)0x7fff001fee60 = v9339;

    // 0x141dfaa19: mov esi, r11d
    *(bytes<0>*)<sym> = t841;

    // 0x141dfaa23: movzx r11d, sil
    *(bytes<0>*)<sym> = t936;
    *(bytes<0>*)<sym> = t937;

    // 0x141dfaa27: and r11d, 1
    *(bytes<0>*)<sym> = t938;

    // 0x141dfaa39: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee9f = t922;
    *(uint8_t*)0x7fff001fee9e = t923;
    *(uint8_t*)0x7fff001fee9d = t924;
    *(uint8_t*)0x7fff001fee9c = t925;
    *(uint8_t*)0x7fff001fee9b = t926;
    *(uint8_t*)0x7fff001fee9a = t927;
    *(uint8_t*)0x7fff001fee99 = t928;
    *(uint64_t*)0x7fff001fee98 = v9270;

    // 0x141dfaa3d: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001feea7 = t939;
    *(uint8_t*)0x7fff001feea6 = t940;
    *(uint8_t*)0x7fff001feea5 = t941;
    *(uint8_t*)0x7fff001feea4 = t942;
    *(uint8_t*)0x7fff001feea3 = t943;
    *(uint8_t*)0x7fff001feea2 = t944;
    *(uint8_t*)0x7fff001feea1 = t945;
    *(uint64_t*)0x7fff001feea0 = v9401;

    // 0x141dfaa7a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t946;
    *(uint8_t*)0x7fff001fee5e = t947;
    *(uint8_t*)0x7fff001fee5d = t948;
    *(uint8_t*)0x7fff001fee5c = t949;
    *(uint8_t*)0x7fff001fee5b = t950;
    *(uint8_t*)0x7fff001fee5a = t951;
    *(uint8_t*)0x7fff001fee59 = t952;
    *(uint64_t*)0x7fff001fee58 = v9470;

    // 0x141dfaab8: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001fef27 = t953;
    *(uint8_t*)0x7fff001fef26 = t954;
    *(uint8_t*)0x7fff001fef25 = t955;
    *(uint8_t*)0x7fff001fef24 = t956;
    *(uint8_t*)0x7fff001fef23 = t957;
    *(uint8_t*)0x7fff001fef22 = t958;
    *(uint8_t*)0x7fff001fef21 = t959;
    *(uint64_t*)0x7fff001fef20 = v9567;

    // 0x141dfaaf5: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef8f = t960;
    *(uint8_t*)0x7fff001fef8e = t961;
    *(uint8_t*)0x7fff001fef8d = t962;
    *(uint8_t*)0x7fff001fef8c = t963;
    *(uint8_t*)0x7fff001fef8b = t964;
    *(uint8_t*)0x7fff001fef8a = t965;
    *(uint8_t*)0x7fff001fef89 = t966;
    *(uint64_t*)0x7fff001fef88 = v9638;

    // 0x141dfab40: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = t967;
    *(uint8_t*)0x7fff001ff036 = t968;
    *(uint8_t*)0x7fff001ff035 = t969;
    *(uint8_t*)0x7fff001ff034 = t970;
    *(uint8_t*)0x7fff001ff033 = t971;
    *(uint8_t*)0x7fff001ff032 = t972;
    *(uint8_t*)0x7fff001ff031 = t973;
    *(uint64_t*)0x7fff001ff030 = v9722;

    // 0x141dfabb8: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = t974;
    *(uint8_t*)0x7fff001ff03e = t975;
    *(uint8_t*)0x7fff001ff03d = t976;
    *(uint8_t*)0x7fff001ff03c = t977;
    *(uint8_t*)0x7fff001ff03b = t978;
    *(uint8_t*)0x7fff001ff03a = t979;
    *(uint8_t*)0x7fff001ff039 = t980;
    *(uint64_t*)0x7fff001ff038 = v9857;

    // 0x141dfabd8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff047 = t981;
    *(uint8_t*)0x7fff001ff046 = t982;
    *(uint8_t*)0x7fff001ff045 = t983;
    *(uint8_t*)0x7fff001ff044 = t984;
    *(uint8_t*)0x7fff001ff043 = t985;
    *(uint8_t*)0x7fff001ff042 = t986;
    *(uint8_t*)0x7fff001ff041 = t987;
    *(uint64_t*)0x7fff001ff040 = v9898;

    // 0x140435941: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x43;
    *(uint8_t*)0x7fff001fee91 = 0x59;
    *(uint64_t*)0x7fff001fee90 = 0x140435946;
```
