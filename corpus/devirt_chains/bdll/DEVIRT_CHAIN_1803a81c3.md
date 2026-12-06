# Devirtualized pseudocode — chain bdll_1803a81c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a81c3` |
| seed | `0x32a21a60fe8d5bbd` |
| insns_emulated | `4028` |
| expected_insns | `1731` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x73085ae4c266eb78` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1666 |
| raw mem_writes | 6063 |
| stmts after lifting | 3447 |
| constant-only writes before fold | 1536 |
| constant-only writes after fold  | 1536 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 839 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.30 |

## Final register state (meta.final_regs)

```
   rax = 0x73085ae4c266da6e
   rcx = 0xca2b514e3e3ef434
   rdx = 0x96f4cf70f0a0edf0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x73085ae4c266eb7a
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2831)
    t2 = (v3565 * v2996)
    t3 = (v3567 >> 0x23)
    t4 = (v3620 & v3650)
    t5 = (v3590 & v3650)
    t6 = (v3622 >> 0x24)
    t7 = zext<?>(v3688)
    t8 = (v3592 & v3650)
    t9 = (v3742 << 0x24)
   t10 = (v3744 | v3697)
   t11 = (v3760 - v3751)
   t12 = (v3775 + v3767)
   t13 = (v3852 & v3848)
   t14 = (0x10 + v3850)
   t15 = (v3861 & v3848)
   t16 = (v3874 >> 0x25)
   t17 = zext<?>(v3891)
   t18 = (v3892 << 0x25)
   t19 = (v3900 | v3863)
   t20 = (v3935 - v3907)
   t21 = (v3925 + v3937)
   t22 = (v3955 + v3937)
   t23 = (v3992 + v3984)
   t24 = (v4267 >> 0x26)
   t25 = (v4278 * v4276)
   t26 = extract<127:64>((zext<?>(v4278) * 0xaaeedd4000000000))
   t27 = zext<?>(v4291)
   t28 = zext<?>(v4296)
   t29 = (v4318 & v4305)
   t30 = zext<?>(v4327)
   t31 = zext<?>(v4330)
   t32 = zext<?>(v4338)
   t33 = (v4320 * v4347)
   t34 = extract<127:64>((zext<?>(v4320) * 0xfba18ede1eabbb75))
   t35 = zext<?>(v4358)
   t36 = (v4354 + v4285)
   t37 = zext<?>(v4375)
   t38 = (v4384 >> 0x3c)
   t39 = (v4393 >> 0x3f)
   t40 = concat(extract<63:8>(v4395), (extract<7:0>(v4395) << 0x3))
   t41 = concat(extract<63:8>(v4386), (extract<7:0>(v4386) & 0x7))
   t42 = concat(extract<63:8>(v4386), ((extract<7:0>(v4386) & 0x7) | (extract<7:0>(v4395) << 0x3)))
   t43 = zext<?>(v4425)
   t44 = (v4433 >> 0x27)
   t45 = zext<?>(v4442)
   t46 = -(v4450)
   t47 = (v4477 >> 0x38)
   t48 = zext<?>(v4486)
   t49 = (v4479 >> (zext<64>(((extract<7:0>(v4386) & 0x7) | (extract<7:0>(v4395) << 0x3))) & 0x3f))
   t50 = (v4452 & v4496)
   t51 = (v4505 & v4496)
   t52 = (v4527 - v4367)
   t53 = (v4537 >> 0x27)
   t54 = zext<?>(v4565)
   t55 = zext<?>(v4568)
   t56 = zext<?>(v4577)
   t57 = (v4529 & v4496)
   t58 = zext<?>(v4601)
   t59 = (v4602 << 0x27)
   t60 = (v4610 | v4586)
   t61 = (v4626 ^ v4624)
   t62 = (v4628 * v4624)
   t63 = (v4639 >> 0x3c)
   t64 = (v4648 >> 0x20)
   t65 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t66 = (v4657 ^ v4635)
   t67 = (v4675 ^ v4673)
   t68 = (v4677 * v4673)
   t69 = (v4688 >> 0x3c)
   t70 = (v4697 >> 0x20)
   t71 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
   t72 = (v4671 * v4624)
   t73 = (v4706 ^ v4684)
   t74 = (v4717 * v4673)
   t75 = (v4724 ^ v4713)
   t76 = concat(0x0, ((v4752 == 1) ? 0x1 : 0x0))
   t77 = (v4765 ^ v4763)
   t78 = (v4778 * v4763)
   t79 = (v4789 >> 0x3c)
   t80 = (v4798 >> 0x20)
   t81 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t82 = (v4807 ^ v4785)
   t83 = (v4814 * v4763)
   t84 = (v4821 ^ v4713)
   t85 = concat(0x0, ((v4858 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4862)
   t87 = (v4617 ^ v4872)
   t88 = (v4874 * v4872)
   t89 = (v4885 >> 0x3c)
   t90 = (v4894 >> 0x20)
   t91 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t92 = (v4903 ^ v4881)
   t93 = (v4910 * v4872)
   t94 = zext<?>(v4923)
   t95 = (v4917 ^ v4735)
   t96 = concat(0x0, ((v4953 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4984)
   t98 = (v4259 * v4985)
   t99 = (v4976 + v4992)
  t100 = (v5033 * v4996)
  t101 = (v5053 + v5061)
  t102 = (v5126 * v4996)
  t103 = (v5144 + v5152)
  t104 = (v5166 & v4367)
  t105 = (v5168 + v5168)
  t106 = (v4489 + v4367)
  t107 = (v5183 - v5175)
  t108 = zext<?>(v5195)
  t109 = (v4367 >> 0x26)
  t110 = zext<?>(v5210)
  t111 = (v4489 >> 0x26)
  t112 = zext<?>(v5225)
  t113 = (v5105 ^ v3087)
  t114 = (v5185 & v5298)
  t115 = zext<?>(v5315)
  t116 = (v5187 & v5298)
  t117 = zext<?>(v5339)
  t118 = (v5340 << 0x27)
  t119 = (v5348 | v5324)
  t120 = (v5362 & v5355)
  t121 = (v5355 >> 0x26)
  t122 = (v5371 * v5378)
  t123 = (v5364 * v5384)
  t124 = (v5386 + v5380)
  t125 = (v5413 ^ v5409)
  t126 = (v5415 * v5409)
  t127 = (v5426 >> 0x3c)
  t128 = (v5435 >> 0x20)
  t129 = (v5437 >> (zext<64>(extract<7:0>(v5428)) & 0x3f))
  t130 = (v5453 ^ v5451)
  t131 = (v5457 * v5451)
  t132 = (v5468 >> 0x3c)
  t133 = (v5477 >> 0x20)
  t134 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
  t135 = (v5444 ^ v5422)
  t136 = (v5493 * v5409)
  t137 = (v5486 ^ v5464)
  t138 = (v5504 * v5451)
  t139 = (v5517 ^ v5515)
  t140 = (v5519 * v5515)
  t141 = (v5530 >> 0x3c)
  t142 = (v5539 >> 0x20)
  t143 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
  t144 = (v5548 ^ v5526)
  t145 = (v5555 * v5515)
  t146 = (v5562 ^ v5511)
  t147 = (v5575 ^ v5573)
  t148 = (v5577 * v5573)
  t149 = (v5588 >> 0x3c)
  t150 = (v5597 >> 0x20)
  t151 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
  t152 = (v5613 ^ v5566)
  t153 = (v5606 ^ v5584)
  t154 = (v5622 * v5573)
  t155 = (v5629 ^ v5511)
  t156 = (v5640 ^ v5633)
  t157 = (v5500 ^ v5511)
  t158 = (v5667 + v5649)
  t159 = (v5642 | v5615)
  t160 = concat(0x0, ((v5689 == 1) ? 0x1 : 0x0))
  t161 = (v5695 ^ v5693)
  t162 = (v5697 * v5693)
  t163 = (v5708 >> 0x3c)
  t164 = (v5717 >> 0x20)
  t165 = (v5719 >> (zext<64>(extract<7:0>(v5710)) & 0x3f))
  t166 = (v5726 ^ v5704)
  t167 = (v5733 * v5693)
  t168 = (v5740 ^ v5511)
  t169 = concat(0x0, ((v5759 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5765)
  t171 = (v5669 * v5766)
  t172 = (v5814 - v5784)
  t173 = zext<?>(v5843)
  t174 = (v5841 >> 0xc)
  t175 = (v6479 & v5969)
  t176 = zext<?>(v6511)
  t177 = zext<?>(v6528)
  t178 = (v6537 << 0x24)
  t179 = (v6545 | v6494)
  t180 = (v6561 ^ v6559)
  t181 = (v6563 * v6559)
  t182 = (v6574 >> 0x3c)
  t183 = (v6583 >> 0x20)
  t184 = (v6585 >> (zext<64>(extract<7:0>(v6576)) & 0x3f))
  t185 = (v6592 ^ v6570)
  t186 = (v6599 * v6559)
  t187 = (v6612 ^ v6610)
  t188 = (v6614 * v6610)
  t189 = (v6625 >> 0x3c)
  t190 = (v6634 >> 0x20)
  t191 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
  t192 = (v6643 ^ v6621)
  t193 = (v6650 * v6610)
  t194 = (v6657 ^ v6606)
  t195 = (v6679 - v6681)
  t196 = (v6691 + v6683)
  t197 = (v6705 ^ v6703)
  t198 = (v6707 * v6703)
  t199 = (v6718 >> 0x3c)
  t200 = (v6727 >> 0x20)
  t201 = (v6729 >> (zext<64>(extract<7:0>(v6720)) & 0x3f))
  t202 = (v6736 ^ v6714)
  t203 = (v6743 * v6703)
  t204 = (v6754 * v3022)
  t205 = (v6750 ^ v6606)
  t206 = concat(0x0, ((v6800 == 1) ? 0x1 : 0x0))
  t207 = (v6817 ^ v6815)
  t208 = (v6830 * v6815)
  t209 = (v6841 >> 0x3c)
  t210 = (v6850 >> 0x20)
  t211 = (v6852 >> (zext<64>(extract<7:0>(v6843)) & 0x3f))
  t212 = (v6859 ^ v6837)
  t213 = (v6866 * v6815)
  t214 = (v6873 ^ v6606)
  t215 = concat(0x0, ((v6899 == 1) ? 0x1 : 0x0))
  t216 = (v6909 ^ v6907)
  t217 = (v6911 * v6907)
  t218 = (v6922 >> 0x3c)
  t219 = (v6931 >> 0x20)
  t220 = (v6933 >> (zext<64>(extract<7:0>(v6924)) & 0x3f))
  t221 = (v6940 ^ v6918)
  t222 = (v6947 * v6907)
  t223 = (v6954 ^ v6606)
  t224 = concat(0x0, ((v6973 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6983)
  t226 = (v7015 ^ v7011)
  t227 = (v7017 * v7011)
  t228 = (v7028 >> 0x3c)
  t229 = (v7037 >> 0x20)
  t230 = (v7039 >> (zext<64>(extract<7:0>(v7030)) & 0x3f))
  t231 = (v7046 ^ v7024)
  t232 = (v7062 ^ v7060)
  t233 = (v7064 * v7060)
  t234 = (v7075 >> 0x3c)
  t235 = (v7084 >> 0x20)
  t236 = (v7086 >> (zext<64>(extract<7:0>(v7077)) & 0x3f))
  t237 = (v7053 * v7011)
  t238 = (v7093 ^ v7071)
  t239 = (v7104 * v7060)
  t240 = (v7100 ^ v7111)
  t241 = (v7128 ^ v7121)
  t242 = (v7154 ^ v7152)
  t243 = (v7156 * v7152)
  t244 = (v7167 >> 0x3c)
  t245 = (v7176 >> 0x20)
  t246 = (v7178 >> (zext<64>(extract<7:0>(v7169)) & 0x3f))
  t247 = (v7185 ^ v7163)
  t248 = (v7192 * v7152)
  t249 = (v7199 ^ v7111)
  t250 = (v7210 ^ v7203)
  t251 = (v7236 ^ v7234)
  t252 = (v7240 * v7234)
  t253 = (v7251 >> 0x3c)
  t254 = (v7260 >> 0x20)
  t255 = (v7262 >> (zext<64>(extract<7:0>(v7253)) & 0x3f))
  t256 = (v7269 ^ v7247)
  t257 = (v7289 * v7234)
  t258 = (v7296 ^ v7111)
  t259 = (v7307 ^ v7300)
  t260 = concat(0x0, ((v7314 == 1) ? 0x1 : 0x0))
  t261 = (v7324 ^ v7322)
  t262 = (v7326 * v7322)
  t263 = (v7337 >> 0x3c)
  t264 = (v7346 >> 0x20)
  t265 = (v7348 >> (zext<64>(extract<7:0>(v7339)) & 0x3f))
  t266 = (v7355 ^ v7333)
  t267 = (v7394 * v7322)
  t268 = (v7401 ^ v7111)
  t269 = (v7423 - v6681)
  t270 = (v7445 ^ v7441)
  t271 = (v7447 * v7441)
  t272 = (v7458 >> 0x3c)
  t273 = (v7467 >> 0x20)
  t274 = (v7469 >> (zext<64>(extract<7:0>(v7460)) & 0x3f))
  t275 = (v7483 + v7433)
  t276 = (v7476 ^ v7454)
  t277 = (v7493 * v7441)
  t278 = (v7506 ^ v7504)
  t279 = (v7510 * v7504)
  t280 = (v7521 >> 0x3c)
  t281 = (v7530 >> 0x20)
  t282 = (v7532 >> (zext<64>(extract<7:0>(v7523)) & 0x3f))
  t283 = (v7539 ^ v7517)
  t284 = (v7546 * v7504)
  t285 = (v7500 ^ v7553)
  t286 = (v7443 ^ v7564)
  t287 = (v7566 * v7564)
  t288 = (v7577 >> 0x3c)
  t289 = (v7586 >> 0x20)
  t290 = (v7588 >> (zext<64>(extract<7:0>(v7579)) & 0x3f))
  t291 = (v7602 ^ v7557)
  t292 = (v7595 ^ v7573)
  t293 = (v7611 * v7564)
  t294 = (v7618 ^ v7553)
  t295 = (v7629 ^ v7622)
  t296 = (v7631 | v7604)
  t297 = (v7647 ^ v7645)
  t298 = (v7649 * v7645)
  t299 = (v7660 >> 0x3c)
  t300 = (v7669 >> 0x20)
  t301 = (v7671 >> (zext<64>(extract<7:0>(v7662)) & 0x3f))
  t302 = (v7678 ^ v7656)
  t303 = (v7685 * v7645)
  t304 = (v7692 ^ v7553)
  t305 = (v7703 ^ v7696)
  t306 = concat(0xe8ab2cd2a88d5c, ((v7217 == 1) ? 0x1 : 0x0))
  t307 = concat(0xe8ab2cd2a88d5c, (((v7217 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)))
  t308 = concat(0xe8ab2cd2a88d5c, ((((v7217 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)) & ((v7314 == 1) ? 0x1 : 0x0)))
  t309 = zext<?>(v7729)
  t310 = (v7779 - v7771)
  t311 = (v7705 | v7638)
  t312 = concat(0x0, ((v7818 == 1) ? 0x1 : 0x0))
  t313 = (v7824 ^ v7822)
  t314 = (v7826 * v7822)
  t315 = (v7837 >> 0x3c)
  t316 = (v7846 >> 0x20)
  t317 = (v7848 >> (zext<64>(extract<7:0>(v7839)) & 0x3f))
  t318 = (v7855 ^ v7833)
  t319 = (v7862 * v7822)
  t320 = (v7869 ^ v7553)
  t321 = (v7873 - v7769)
  t322 = (v7925 ^ v7923)
  t323 = (v7927 * v7923)
  t324 = (v7938 >> 0x3c)
  t325 = (v7947 >> 0x20)
  t326 = (v7949 >> (zext<64>(extract<7:0>(v7940)) & 0x3f))
  t327 = (v7963 + v7915)
  t328 = (v7956 ^ v7934)
  t329 = (v7973 * v7923)
  t330 = (v7980 ^ v4713)
  t331 = (v8024 - v7771)
  t332 = (v8050 + v8042)
  t333 = (v7771 + v2792)
  t334 = (v7309 | v7212)
  t335 = (v8127 * v8129)
  t336 = (v8118 | v7130)
  t337 = concat(0x0, ((v8173 == 0) ? 0x1 : 0x0))
  t338 = concat(0x0, (((v8173 == 0) ? 0x1 : 0x0) | 0x1))
  t339 = concat(0x0, ((((v8173 == 0) ? 0x1 : 0x0) | 0x1) & 0x8f))
  t340 = zext<?>(v8193)
  t341 = concat(extract<63:8>(v8194), ~(extract<7:0>(v8191)))
  t342 = concat(extract<63:8>(v8194), (~(extract<7:0>(v8191)) | 0x1))
  t343 = concat(extract<63:8>(v8194), ((~(extract<7:0>(v8191)) | 0x1) | ((v6973 == 0) ? 0x1 : 0x0)))
  t344 = concat(0x0, ((v6899 == 0) ? 0x1 : 0x0))
  t345 = concat(0x0, (((v6899 == 0) ? 0x1 : 0x0) | ((v6800 == 0) ? 0x1 : 0x0)))
  t346 = concat(0x0, ((((v6899 == 0) ? 0x1 : 0x0) | ((v6800 == 0) ? 0x1 : 0x0)) | ((~(extract<7:0>(v8191)) | 0x1) | ((v6973 == 0) ? 0x1 : 0x0))))
  t347 = concat(0x0, (((((v6899 == 0) ? 0x1 : 0x0) | ((v6800 == 0) ? 0x1 : 0x0)) | ((~(extract<7:0>(v8191)) | 0x1) | ((v6973 == 0) ? 0x1 : 0x0))) & ((((v8173 == 0) ? 0x1 : 0x0) | 0x1) & 0x8f)))
  t348 = zext<?>(v8236)
  t349 = (v8239 * v8129)
  t350 = (v8261 * v8257)
  t351 = (v8263 + v8131)
  t352 = (v8275 * v8129)
  t353 = (v8257 * v8125)
  t354 = (v8281 + v8277)
  t355 = (v8401 - v8410)
  t356 = (v8420 + v8412)
  t357 = (v8422 + v8430)
  t358 = (v8446 ^ v8442)
  t359 = (v8448 * v8442)
  t360 = (v8459 >> 0x3c)
  t361 = (v8468 >> 0x20)
  t362 = (v8470 >> (zext<64>(extract<7:0>(v8461)) & 0x3f))
  t363 = zext<?>(v8484)
  t364 = (v8494 ^ v8492)
  t365 = (v8496 * v8492)
  t366 = (v8507 >> 0x3c)
  t367 = (v8516 >> 0x20)
  t368 = (v8518 >> (zext<64>(extract<7:0>(v8509)) & 0x3f))
  t369 = zext<?>(v8532)
  t370 = zext<?>(v8537)
  t371 = zext<?>(v8545)
  t372 = zext<?>(v8550)
  t373 = concat(extract<63:8>(v8558), (extract<7:0>(v8550) ^ 0x50))
  t374 = concat(extract<63:8>(v8558), ((extract<7:0>(v8550) ^ 0x50) + 0x28))
  t375 = zext<?>(v8577)
  t376 = concat(0x0, ((extract<7:0>(v8550) ^ 0x50) + 0x28))
  t377 = concat(extract<63:8>(v8578), 0x0)
  t378 = zext<?>(v8620)
  t379 = concat(extract<63:8>(v8621), (((extract<7:0>(v8550) ^ 0x50) + 0x28) & 0x7))
  t380 = concat(extract<63:8>(v8587), (((extract<7:0>(v8550) ^ 0x50) + 0x28) & 0x7))
  t381 = concat(extract<63:8>(v8558), (((extract<7:0>(v8550) ^ 0x50) + 0x28) >> 0x3))
  t382 = zext<?>(v8644)
  t383 = concat(extract<63:8>(v8645), ((((extract<7:0>(v8550) ^ 0x50) + 0x28) >> 0x3) & 0x7))
  t384 = zext<?>(v8656)
  t385 = concat(extract<63:8>(v8621), 0x0)
  t386 = concat(extract<63:8>(v8587), (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0))
  t387 = concat(extract<63:8>(v8657), (((extract<7:0>(v8550) ^ 0x50) + 0x28) >> 0x3))
  t388 = zext<?>(v8701)
  t389 = concat(extract<63:8>(v8657), 0x0)
  t390 = concat(extract<63:8>(v8657), -((((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)))
  t391 = zext<?>(v8720)
  t392 = concat(extract<63:8>(v8657), (-((((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) << 0x3))
  t393 = concat(extract<63:8>(v8702), ((((extract<7:0>(v8550) ^ 0x50) + 0x28) >> 0x3) & 0x7))
  t394 = concat(extract<63:8>(v8721), (-((((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) & 0x7))
  t395 = concat(extract<63:8>(v8645), 0x1)
  t396 = concat(extract<63:8>(v8645), 0x0)
  t397 = concat(extract<63:8>(v8702), (((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0))
  t398 = concat(extract<63:8>(v8558), ((((extract<7:0>(v8550) ^ 0x50) + 0x28) >> 0x3) + (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)))
  t399 = concat(extract<63:8>(v8558), -(((((extract<7:0>(v8550) ^ 0x50) + 0x28) >> 0x3) + (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0))))
  t400 = concat(extract<63:8>(v8558), ((v8816 == 1) ? 0x1 : 0x0))
  t401 = concat(extract<63:8>(v8558), (((v8816 == 1) ? 0x1 : 0x0) & (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)))
  t402 = concat(extract<63:8>(v8558), ((((v8816 == 1) ? 0x1 : 0x0) & (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) | (((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0)))
  t403 = concat(extract<63:8>(v8645), -(((((v8816 == 1) ? 0x1 : 0x0) & (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) | (((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0))))
  t404 = concat(extract<63:8>(v8645), (-(((((v8816 == 1) ? 0x1 : 0x0) & (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) | (((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0))) << 0x6))
  t405 = concat(extract<63:8>(v8657), ((-((((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f))
  t406 = concat(extract<63:8>(v8657), (((-((((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f) | (-(((((v8816 == 1) ? 0x1 : 0x0) & (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) | (((~(v8787) & ~(v8791)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t407 = concat(0x6d6632, (0xa5 ^ extract<7:0>(v8550)))
  t408 = concat(0x6d6632, ((0xa5 ^ extract<7:0>(v8550)) + 0xc2))
  t409 = zext<?>(v8908)
  t410 = (v9041 + v8110)
  t411 = (v9043 + 0x1b723)
  t412 = -(v9147)
  t413 = (v9299 - v9297)
  t414 = (v9301 + v9309)
  t415 = (v9321 * v9311)
  t416 = (v9288 + v9323)
  t417 = (v9335 - v9327)
  t418 = concat(extract<63:8>(v8551), (extract<7:0>(v8550) ^ 0x34))
  t419 = concat(extract<63:8>(v8551), ((extract<7:0>(v8550) ^ 0x34) + 0xc9))
  t420 = zext<?>(v9360)
  t421 = (v9372 + v9337)
  t422 = (v9297 + v9323)
  t423 = (v9309 - v9402)
  t424 = (v9311 - v9323)
  t425 = (v9498 + v9490)
  t426 = (v9542 ^ v3087)
  t427 = -(v9557)
  t428 = (v9567 - v9550)
  t429 = (v9569 * v9319)
  t430 = (v9592 - v9588)
  t431 = (v9602 * v9604)
  t432 = (v9594 + v9604)
  t433 = (v9606 + v9626)
  t434 = (v9652 ^ v9648)
  t435 = (v9654 * v9648)
  t436 = (v9665 >> 0x3c)
  t437 = (v9674 >> 0x20)
  t438 = (v9676 >> (zext<64>(extract<7:0>(v9667)) & 0x3f))
  t439 = (v9683 ^ v9661)
  t440 = (v9706 * v9648)
  t441 = (v9650 ^ v9717)
  t442 = (v9719 * v9717)
  t443 = (v9730 >> 0x3c)
  t444 = (v9739 >> 0x20)
  t445 = (v9741 >> (zext<64>(extract<7:0>(v9732)) & 0x3f))
  t446 = (v9748 ^ v9726)
  t447 = (v9755 * v9717)
  t448 = (v9762 ^ v9713)
  t449 = (v9773 ^ v9766)
  t450 = (v9782 * v9775)
  t451 = (v9794 + v9784)
  t452 = (v9810 - v9618)
  t453 = (v9858 + v9848)
  t454 = (v9618 + v9550)
  t455 = (v10040 ^ v9766)
  t456 = (v10049 * v10042)
  t457 = (v10055 + v10051)
  t458 = (v10176 - v9550)
  t459 = (v10217 + v10198)
  t460 = (v10247 ^ v9766)
  t461 = (v10256 * v10249)
  t462 = (v10262 + v10239)
  t463 = (v10294 + v10258)
  t464 = (v10296 + v10286)
  t465 = (v10339 * v10341)
  t466 = (v10347 * v10341)
  t467 = (v10353 * v10349)
  t468 = (v10355 + v10343)
  t469 = (v10367 * v10341)
  t470 = (v10349 * v10337)
  t471 = (v10373 + v10369)
  t472 = (v10423 - v10421)
  t473 = (v10425 - v10414)
  t474 = (v10443 + v10441)
  t475 = (v10531 * v10505)
  t476 = (v10567 * v10505)
  t477 = (v10208 - v10626)
  t478 = (v10644 + v10652)
  t479 = (v10698 * v10626)
  t480 = (v10767 ^ v9766)
  t481 = (v10776 * v10769)
  t482 = (v10832 + v10824)
  t483 = (v10887 - v10865)
  t484 = (v10902 + v10894)
  t485 = (v10950 * v10865)
  t486 = zext<?>(v11047)
  t487 = concat(extract<63:8>(v11048), (((v4953 == 1) ? 0x1 : 0x0) & v4869))
  t488 = concat(extract<63:8>(v11048), 0x0)
  t489 = zext<?>(v11066)
  t490 = concat(extract<63:8>(v11048), ((v7217 == 1) ? 0x1 : 0x0))
  t491 = concat(extract<63:8>(v11048), (((v7217 == 1) ? 0x1 : 0x0) & ((v7314 == 1) ? 0x1 : 0x0)))
  t492 = concat(extract<63:8>(v11048), ((((v7217 == 1) ? 0x1 : 0x0) & ((v7314 == 1) ? 0x1 : 0x0)) & ((v7135 == 1) ? 0x1 : 0x0)))
  t493 = zext<?>(v11093)
  t494 = (v11288 - v11286)
  t495 = (v11298 + v11290)
  t496 = -(v11312)
  t497 = (v11322 - v11324)
  t498 = (v11334 + v11326)
  t499 = (v11358 + v11350)
  t500 = (v11388 + v11380)
  t501 = (v11402 + v7984)
  t502 = (v11426 + v11418)
  t503 = (v11286 + v11324)
  t504 = (v11478 + v11470)
  t505 = (v11513 + v7873)
  t506 = (v11569 + v7405)
  t507 = (v11596 * v11119)
  t508 = (v11602 * v11119)
  t509 = (v11608 + v11604)
  t510 = (v11630 + v11622)
  t511 = (v11652 + v11644)
  t512 = (v11674 + v11666)
  t513 = (v11696 + v11688)
  t514 = (v11710 + v11718)
  t515 = (v11598 + v2970)
  t516 = (v11788 + v11780)
  t517 = (v11790 + v9045)
  t518 = (v12008 * v12006)
  t519 = (v12014 >> 0x20)
  t520 = (v12023 >> 0x3c)
  t521 = (v12016 >> (zext<64>(extract<7:0>(v12025)) & 0x3f))
  t522 = (v12032 ^ v12010)
  t523 = (v12039 * v12006)
  t524 = (v12046 ^ v11848)
  t525 = (v12074 * v12050)
  t526 = (v12080 ^ v11848)
  t527 = (v12082 ^ v12076)
  t528 = (v12096 * v12050)
  t529 = (v12102 ^ v12098)
  t530 = (v12050 * v12004)
  t531 = (v12141 - v12137)
  t532 = extract<63:56>(v2059)
  t533 = extract<55:48>(v2059)
  t534 = extract<47:40>(v2059)
  t535 = extract<39:32>(v2059)
  t536 = extract<31:24>(v2059)
  t537 = extract<23:16>(v2059)
  t538 = extract<15:8>(v2059)
  t539 = extract<63:56>(v2050)
  t540 = extract<55:48>(v2050)
  t541 = extract<47:40>(v2050)
  t542 = extract<39:32>(v2050)
  t543 = extract<31:24>(v2050)
  t544 = extract<23:16>(v2050)
  t545 = extract<15:8>(v2050)
  t546 = extract<63:56>(v2056)
  t547 = extract<55:48>(v2056)
  t548 = extract<47:40>(v2056)
  t549 = extract<39:32>(v2056)
  t550 = extract<31:24>(v2056)
  t551 = extract<23:16>(v2056)
  t552 = extract<15:8>(v2056)
  t553 = extract<63:56>(v2048)
  t554 = extract<55:48>(v2048)
  t555 = extract<47:40>(v2048)
  t556 = extract<39:32>(v2048)
  t557 = extract<31:24>(v2048)
  t558 = extract<23:16>(v2048)
  t559 = extract<15:8>(v2048)
  t560 = extract<63:56>(v2049)
  t561 = extract<55:48>(v2049)
  t562 = extract<47:40>(v2049)
  t563 = extract<39:32>(v2049)
  t564 = extract<31:24>(v2049)
  t565 = extract<23:16>(v2049)
  t566 = extract<15:8>(v2049)
  t567 = extract<63:56>(v2055)
  t568 = extract<55:48>(v2055)
  t569 = extract<47:40>(v2055)
  t570 = extract<39:32>(v2055)
  t571 = extract<31:24>(v2055)
  t572 = extract<23:16>(v2055)
  t573 = extract<15:8>(v2055)
  t574 = extract<63:56>(v2054)
  t575 = extract<55:48>(v2054)
  t576 = extract<47:40>(v2054)
  t577 = extract<39:32>(v2054)
  t578 = extract<31:24>(v2054)
  t579 = extract<23:16>(v2054)
  t580 = extract<15:8>(v2054)
  t581 = extract<63:56>(v2051)
  t582 = extract<55:48>(v2051)
  t583 = extract<47:40>(v2051)
  t584 = extract<39:32>(v2051)
  t585 = extract<31:24>(v2051)
  t586 = extract<23:16>(v2051)
  t587 = extract<15:8>(v2051)
  t588 = extract<63:56>(v2247)
  t589 = extract<55:48>(v2247)
  t590 = extract<47:40>(v2247)
  t591 = extract<39:32>(v2247)
  t592 = extract<31:24>(v2247)
  t593 = extract<23:16>(v2247)
  t594 = extract<15:8>(v2247)
  t595 = extract<63:56>(v2058)
  t596 = extract<55:48>(v2058)
  t597 = extract<47:40>(v2058)
  t598 = extract<39:32>(v2058)
  t599 = extract<31:24>(v2058)
  t600 = extract<23:16>(v2058)
  t601 = extract<15:8>(v2058)
  t602 = extract<63:56>(v2053)
  t603 = extract<55:48>(v2053)
  t604 = extract<47:40>(v2053)
  t605 = extract<39:32>(v2053)
  t606 = extract<31:24>(v2053)
  t607 = extract<23:16>(v2053)
  t608 = extract<15:8>(v2053)
  t609 = extract<63:56>(v2057)
  t610 = extract<55:48>(v2057)
  t611 = extract<47:40>(v2057)
  t612 = extract<39:32>(v2057)
  t613 = extract<31:24>(v2057)
  t614 = extract<23:16>(v2057)
  t615 = extract<15:8>(v2057)
  t616 = extract<63:56>(v2805)
  t617 = extract<55:48>(v2805)
  t618 = extract<47:40>(v2805)
  t619 = extract<39:32>(v2805)
  t620 = extract<31:24>(v2805)
  t621 = extract<23:16>(v2805)
  t622 = extract<15:8>(v2805)
  t623 = extract<63:56>(v2818)
  t624 = extract<55:48>(v2818)
  t625 = extract<47:40>(v2818)
  t626 = extract<39:32>(v2818)
  t627 = extract<31:24>(v2818)
  t628 = extract<23:16>(v2818)
  t629 = extract<15:8>(v2818)
  t630 = extract<63:56>(v2831)
  t631 = extract<55:48>(v2831)
  t632 = extract<47:40>(v2831)
  t633 = extract<39:32>(v2831)
  t634 = extract<31:24>(v2831)
  t635 = extract<23:16>(v2831)
  t636 = extract<15:8>(v2831)
  t637 = extract<63:56>(v2983)
  t638 = extract<55:48>(v2983)
  t639 = extract<47:40>(v2983)
  t640 = extract<39:32>(v2983)
  t641 = extract<31:24>(v2983)
  t642 = extract<23:16>(v2983)
  t643 = extract<15:8>(v2983)
  t644 = extract<63:56>(v2996)
  t645 = extract<55:48>(v2996)
  t646 = extract<47:40>(v2996)
  t647 = extract<39:32>(v2996)
  t648 = extract<31:24>(v2996)
  t649 = extract<23:16>(v2996)
  t650 = extract<15:8>(v2996)
  t651 = extract<63:56>(v3022)
  t652 = extract<55:48>(v3022)
  t653 = extract<47:40>(v3022)
  t654 = extract<39:32>(v3022)
  t655 = extract<31:24>(v3022)
  t656 = extract<23:16>(v3022)
  t657 = extract<15:8>(v3022)
  t658 = extract<63:56>(v3035)
  t659 = extract<55:48>(v3035)
  t660 = extract<47:40>(v3035)
  t661 = extract<39:32>(v3035)
  t662 = extract<31:24>(v3035)
  t663 = extract<23:16>(v3035)
  t664 = extract<15:8>(v3035)
  t665 = extract<63:56>(v3061)
  t666 = extract<55:48>(v3061)
  t667 = extract<47:40>(v3061)
  t668 = extract<39:32>(v3061)
  t669 = extract<31:24>(v3061)
  t670 = extract<23:16>(v3061)
  t671 = extract<15:8>(v3061)
  t672 = extract<63:56>(v3074)
  t673 = extract<55:48>(v3074)
  t674 = extract<47:40>(v3074)
  t675 = extract<39:32>(v3074)
  t676 = extract<31:24>(v3074)
  t677 = extract<23:16>(v3074)
  t678 = extract<15:8>(v3074)
  t679 = extract<63:56>(v3087)
  t680 = extract<55:48>(v3087)
  t681 = extract<47:40>(v3087)
  t682 = extract<39:32>(v3087)
  t683 = extract<31:24>(v3087)
  t684 = extract<23:16>(v3087)
  t685 = extract<15:8>(v3087)
  t686 = extract<63:56>(v3102)
  t687 = extract<55:48>(v3102)
  t688 = extract<47:40>(v3102)
  t689 = extract<39:32>(v3102)
  t690 = extract<31:24>(v3102)
  t691 = extract<23:16>(v3102)
  t692 = extract<15:8>(v3102)
  t693 = extract<63:56>(v3592)
  t694 = extract<55:48>(v3592)
  t695 = extract<47:40>(v3592)
  t696 = extract<39:32>(v3592)
  t697 = extract<31:24>(v3592)
  t698 = extract<23:16>(v3592)
  t699 = extract<15:8>(v3592)
  t700 = (v3659 - v3652)
  t701 = (extract<31:0>(v3666) + zext<?>(v3682))
  t702 = extract<63:56>(v3697)
  t703 = extract<55:48>(v3697)
  t704 = extract<47:40>(v3697)
  t705 = extract<39:32>(v3697)
  t706 = extract<31:24>(v3697)
  t707 = extract<23:16>(v3697)
  t708 = extract<15:8>(v3697)
  t709 = extract<63:56>(v3723)
  t710 = extract<55:48>(v3723)
  t711 = extract<47:40>(v3723)
  t712 = extract<39:32>(v3723)
  t713 = extract<31:24>(v3688)
  t714 = extract<23:16>(v3688)
  t715 = extract<15:8>(v3688)
  t716 = extract<63:56>(v3751)
  t717 = extract<55:48>(v3751)
  t718 = extract<47:40>(v3751)
  t719 = extract<39:32>(v3751)
  t720 = extract<31:24>(v3751)
  t721 = extract<23:16>(v3751)
  t722 = extract<15:8>(v3751)
  t723 = extract<63:56>(v3789)
  t724 = extract<55:48>(v3789)
  t725 = extract<47:40>(v3789)
  t726 = extract<39:32>(v3789)
  t727 = extract<31:24>(v3789)
  t728 = extract<23:16>(v3789)
  t729 = extract<15:8>(v3789)
  t730 = (v3863 - v3854)
  t731 = (extract<31:0>(v3876) + zext<?>(v3885))
  t732 = (0x787 * extract<31:0>(v4269))
  t733 = (extract<95:64>((zext<?>(v4278) * 0xaaeedd4000000000)) + v4291)
  t734 = extract<63:56>(v4193)
  t735 = extract<55:48>(v4193)
  t736 = extract<47:40>(v4193)
  t737 = extract<39:32>(v4193)
  t738 = extract<31:24>(v4193)
  t739 = extract<23:16>(v4193)
  t740 = extract<15:8>(v4193)
  t741 = extract<31:0>(v4193)
  t742 = (v4327 << 0xc)
  t743 = (v4330 - extract<31:0>(v4193))
  t744 = (extract<95:64>((zext<?>(v4320) * 0xfba18ede1eabbb75)) + v4338)
  t745 = ((v4358 + v4296) + zext<?>(v4369))
  t746 = (v4375 << 0x19)
  t747 = (extract<31:0>(v4435) | v4425)
  t748 = extract<31:0>(v4416)
  t749 = extract<63:56>(v4507)
  t750 = extract<55:48>(v4507)
  t751 = extract<47:40>(v4507)
  t752 = extract<39:32>(v4507)
  t753 = extract<31:24>(v4507)
  t754 = extract<23:16>(v4507)
  t755 = extract<15:8>(v4507)
  t756 = extract<63:56>(v4539)
  t757 = extract<55:48>(v4539)
  t758 = extract<47:40>(v4539)
  t759 = extract<39:32>(v4539)
  t760 = extract<31:24>(v4539)
  t761 = extract<23:16>(v4539)
  t762 = extract<15:8>(v4539)
  t763 = (v4498 - 0x1)
  t764 = extract<31:0>(v4539)
  t765 = ((v4565 + 0xffffffff) + zext<?>(v4559))
  t766 = (v4568 - v4442)
  t767 = (v4586 - v4514)
  t768 = (v4577 + zext<?>(v4595))
  t769 = (v4728 - v4737)
  t770 = ((v4752 == 1) ? 0x1 : 0x0)
  t771 = extract<31:0>(v4754)
  t772 = extract<63:56>(v4617)
  t773 = extract<55:48>(v4617)
  t774 = extract<47:40>(v4617)
  t775 = extract<39:32>(v4617)
  t776 = extract<31:24>(v4617)
  t777 = extract<23:16>(v4617)
  t778 = extract<15:8>(v4617)
  t779 = extract<63:56>(v4713)
  t780 = extract<55:48>(v4713)
  t781 = extract<47:40>(v4713)
  t782 = extract<39:32>(v4713)
  t783 = extract<31:24>(v4713)
  t784 = extract<23:16>(v4713)
  t785 = extract<15:8>(v4713)
  t786 = (v4825 - v4843)
  t787 = extract<31:0>(v4860)
  t788 = ((v4858 == 1) ? 0x1 : 0x0)
  t789 = (v4862 & extract<31:0>(v4754))
  t790 = (v4931 - v4938)
  t791 = ((v4953 == 1) ? 0x1 : 0x0)
  t792 = extract<31:0>(v4955)
  t793 = (v4923 & extract<31:0>(v4955))
  t794 = extract<63:56>(v4996)
  t795 = extract<55:48>(v4996)
  t796 = extract<47:40>(v4996)
  t797 = extract<39:32>(v4996)
  t798 = extract<31:24>(v4984)
  t799 = extract<23:16>(v4984)
  t800 = extract<15:8>(v4984)
  t801 = (v4375 << 0x1a)
  t802 = (extract<31:0>(v5203) | v5195)
  t803 = (extract<31:0>(v5218) & v5210)
  t804 = extract<63:56>(v5265)
  t805 = extract<55:48>(v5265)
  t806 = extract<47:40>(v5265)
  t807 = extract<39:32>(v5265)
  t808 = extract<31:24>(v5265)
  t809 = extract<23:16>(v5265)
  t810 = extract<15:8>(v5265)
  t811 = (v5300 - v4507)
  t812 = ((v4442 + extract<31:0>(v4539)) + zext<?>(v5309))
  t813 = (v5300 - v5324)
  t814 = (v5315 - (v5225 + zext<?>(v5333)))
  t815 = extract<63:56>(v5390)
  t816 = extract<55:48>(v5390)
  t817 = extract<47:40>(v5390)
  t818 = extract<39:32>(v5390)
  t819 = extract<31:24>(v5390)
  t820 = extract<23:16>(v5390)
  t821 = extract<15:8>(v5390)
  t822 = extract<63:56>(v5649)
  t823 = extract<55:48>(v5649)
  t824 = extract<47:40>(v5649)
  t825 = extract<39:32>(v5649)
  t826 = extract<31:24>(v5649)
  t827 = extract<23:16>(v5649)
  t828 = extract<15:8>(v5649)
  t829 = (v5744 - v5751)
  t830 = (extract<31:0>(v5763) & extract<31:0>(v5691))
  t831 = extract<63:56>(v5766)
  t832 = extract<55:48>(v5766)
  t833 = extract<47:40>(v5766)
  t834 = extract<39:32>(v5766)
  t835 = extract<31:24>(v5765)
  t836 = extract<23:16>(v5765)
  t837 = extract<15:8>(v5765)
  t838 = extract<31:0>(v5841)
  t839 = extract<63:56>(v5887)
  t840 = extract<55:48>(v5887)
  t841 = extract<47:40>(v5887)
  t842 = extract<39:32>(v5887)
  t843 = extract<31:24>(v5887)
  t844 = extract<23:16>(v5887)
  t845 = extract<15:8>(v5887)
  t846 = (v6494 - v3697)
  t847 = (v3688 + zext<?>(v6503))
  t848 = ((v6511 + 0xffffffff) + 0x1)
  t849 = extract<63:56>(v6661)
  t850 = extract<55:48>(v6661)
  t851 = extract<47:40>(v6661)
  t852 = extract<39:32>(v6661)
  t853 = extract<31:24>(v6661)
  t854 = extract<23:16>(v6661)
  t855 = extract<15:8>(v6661)
  t856 = extract<63:56>(v6756)
  t857 = extract<55:48>(v6756)
  t858 = extract<47:40>(v6756)
  t859 = extract<39:32>(v6756)
  t860 = extract<31:24>(v6756)
  t861 = extract<23:16>(v6756)
  t862 = extract<15:8>(v6756)
  t863 = (v6778 - v6785)
  t864 = ((v6800 == 0) ? 0x1 : 0x0)
  t865 = extract<63:56>(v6552)
  t866 = extract<55:48>(v6552)
  t867 = extract<47:40>(v6552)
  t868 = extract<39:32>(v6552)
  t869 = extract<31:24>(v6552)
  t870 = extract<23:16>(v6552)
  t871 = extract<15:8>(v6552)
  t872 = (v6877 - v6884)
  t873 = ((v6899 == 0) ? 0x1 : 0x0)
  t874 = (v6958 - v6965)
  t875 = ((v6973 == 0) ? 0x1 : 0x0)
  t876 = (extract<31:0>(v6977) & extract<31:0>(v6901))
  t877 = extract<63:56>(v7130)
  t878 = extract<55:48>(v7130)
  t879 = extract<47:40>(v7130)
  t880 = extract<39:32>(v7130)
  t881 = extract<31:24>(v7130)
  t882 = extract<23:16>(v7130)
  t883 = extract<15:8>(v7130)
  t884 = extract<63:56>(v7212)
  t885 = extract<55:48>(v7212)
  t886 = extract<47:40>(v7212)
  t887 = extract<39:32>(v7212)
  t888 = extract<31:24>(v7212)
  t889 = extract<23:16>(v7212)
  t890 = extract<15:8>(v7212)
  t891 = extract<31:24>(v7276)
  t892 = extract<23:16>(v7276)
  t893 = extract<15:8>(v7276)
  t894 = extract<31:0>(v7276)
  t895 = extract<63:56>(v7366)
  t896 = extract<55:48>(v7366)
  t897 = extract<47:40>(v7366)
  t898 = extract<39:32>(v7366)
  t899 = extract<31:24>(v7366)
  t900 = extract<23:16>(v7366)
  t901 = extract<15:8>(v7366)
  t902 = extract<63:56>(v7381)
  t903 = extract<55:48>(v7381)
  t904 = extract<47:40>(v7381)
  t905 = extract<39:32>(v7381)
  t906 = extract<31:24>(v7381)
  t907 = extract<23:16>(v7381)
  t908 = extract<15:8>(v7381)
  t909 = extract<63:56>(v7405)
  t910 = extract<55:48>(v7405)
  t911 = extract<47:40>(v7405)
  t912 = extract<39:32>(v7405)
  t913 = extract<31:24>(v7405)
  t914 = extract<23:16>(v7405)
  t915 = extract<15:8>(v7405)
  t916 = ((((v7217 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)) & ((v7314 == 1) ? 0x1 : 0x0))
  t917 = zext<?>(v7728)
  t918 = extract<63:56>(v7873)
  t919 = extract<55:48>(v7873)
  t920 = extract<47:40>(v7873)
  t921 = extract<39:32>(v7873)
  t922 = extract<31:24>(v7873)
  t923 = extract<23:16>(v7873)
  t924 = extract<15:8>(v7873)
  t925 = extract<63:56>(v7984)
  t926 = extract<55:48>(v7984)
  t927 = extract<47:40>(v7984)
  t928 = extract<39:32>(v7984)
  t929 = extract<31:24>(v7984)
  t930 = extract<23:16>(v7984)
  t931 = extract<15:8>(v7984)
  t932 = extract<31:0>(v8191)
  t933 = (((((v6899 == 0) ? 0x1 : 0x0) | ((v6800 == 0) ? 0x1 : 0x0)) | ((~(extract<7:0>(v8191)) | 0x1) | ((v6973 == 0) ? 0x1 : 0x0))) & ((((v8173 == 0) ? 0x1 : 0x0) | 0x1) & 0x8f))
  t934 = zext<?>(v8235)
  t935 = extract<63:56>(v8239)
  t936 = extract<55:48>(v8239)
  t937 = extract<47:40>(v8239)
  t938 = extract<39:32>(v8239)
  t939 = extract<31:24>(v8236)
  t940 = extract<23:16>(v8236)
  t941 = extract<15:8>(v8236)
  t942 = (extract<31:0>(v8455) ^ extract<31:0>(v8477))
  t943 = (0x9bb3a675 * v8484)
  t944 = (extract<31:0>(v8503) ^ extract<31:0>(v8525))
  t945 = (0xaeeb5147 * v8537)
  t946 = (v8545 ^ v8532)
  t947 = extract<31:0>(v8567)
  t948 = extract<63:56>(v8601)
  t949 = extract<55:48>(v8601)
  t950 = extract<47:40>(v8601)
  t951 = extract<39:32>(v8601)
  t952 = extract<31:24>(v8601)
  t953 = extract<23:16>(v8601)
  t954 = extract<15:8>(v8601)
  t955 = extract<31:0>(v8637)
  t956 = -((((extract<7:0>(v8550) ^ 0x50) + 0x28) & 0x7))
  t957 = extract<31:0>(v8693)
  t958 = extract<31:0>(v8712)
  t959 = ((-((((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0)) & 0x7) - ((((extract<7:0>(v8550) ^ 0x50) + 0x28) >> 0x3) & 0x7))
  t960 = (-(((((extract<7:0>(v8550) ^ 0x50) + 0x28) >> 0x3) + (((~(v8685) & ~(v8689)) == 1) ? 0x1 : 0x0))) & 0x7)
  t961 = extract<31:0>(v8856)
  t962 = extract<63:56>(v9045)
  t963 = extract<55:48>(v9045)
  t964 = extract<47:40>(v9045)
  t965 = extract<39:32>(v9045)
  t966 = extract<31:24>(v9045)
  t967 = extract<23:16>(v9045)
  t968 = extract<15:8>(v9045)
  t969 = extract<63:56>(v8297)
  t970 = extract<55:48>(v8297)
  t971 = extract<47:40>(v8297)
  t972 = extract<39:32>(v8297)
  t973 = extract<31:24>(v8297)
  t974 = extract<23:16>(v8297)
  t975 = extract<15:8>(v8297)
  t976 = extract<63:56>(v9265)
  t977 = extract<55:48>(v9265)
  t978 = extract<47:40>(v9265)
  t979 = extract<39:32>(v9265)
  t980 = extract<31:24>(v9265)
  t981 = extract<23:16>(v9265)
  t982 = extract<15:8>(v9265)
  t983 = extract<31:0>(v9352)
  t984 = extract<63:56>(v9512)
  t985 = extract<55:48>(v9512)
  t986 = extract<47:40>(v9512)
  t987 = extract<39:32>(v9512)
  t988 = extract<31:24>(v9512)
  t989 = extract<23:16>(v9512)
  t990 = extract<15:8>(v9512)
  t991 = extract<63:56>(v9569)
  t992 = extract<55:48>(v9569)
  t993 = extract<47:40>(v9569)
  t994 = extract<39:32>(v9569)
  t995 = extract<31:24>(v9569)
  t996 = extract<23:16>(v9569)
  t997 = extract<15:8>(v9569)
  t998 = extract<63:56>(v9904)
  t999 = extract<55:48>(v9904)
  t1000 = extract<47:40>(v9904)
  t1001 = extract<39:32>(v9904)
  t1002 = extract<31:24>(v9904)
  t1003 = extract<23:16>(v9904)
  t1004 = extract<15:8>(v9904)
  t1005 = extract<63:56>(v10318)
  t1006 = extract<55:48>(v10318)
  t1007 = extract<47:40>(v10318)
  t1008 = extract<39:32>(v10318)
  t1009 = extract<31:24>(v10318)
  t1010 = extract<23:16>(v10318)
  t1011 = extract<15:8>(v10318)
  t1012 = extract<63:56>(v10391)
  t1013 = extract<55:48>(v10391)
  t1014 = extract<47:40>(v10391)
  t1015 = extract<39:32>(v10391)
  t1016 = extract<31:24>(v10391)
  t1017 = extract<23:16>(v10391)
  t1018 = extract<15:8>(v10391)
  t1019 = extract<63:56>(v10605)
  t1020 = extract<55:48>(v10605)
  t1021 = extract<47:40>(v10605)
  t1022 = extract<39:32>(v10605)
  t1023 = extract<31:24>(v10605)
  t1024 = extract<23:16>(v10605)
  t1025 = extract<15:8>(v10605)
  t1026 = extract<63:56>(v10738)
  t1027 = extract<55:48>(v10738)
  t1028 = extract<47:40>(v10738)
  t1029 = extract<39:32>(v10738)
  t1030 = extract<31:24>(v10738)
  t1031 = extract<23:16>(v10738)
  t1032 = extract<15:8>(v10738)
  t1033 = extract<63:56>(v10988)
  t1034 = extract<55:48>(v10988)
  t1035 = extract<47:40>(v10988)
  t1036 = extract<39:32>(v10988)
  t1037 = extract<31:24>(v10988)
  t1038 = extract<23:16>(v10988)
  t1039 = extract<15:8>(v10988)
  t1040 = extract<31:0>(v11059)
  t1041 = ((((v7217 == 1) ? 0x1 : 0x0) & ((v7314 == 1) ? 0x1 : 0x0)) & ((v7135 == 1) ? 0x1 : 0x0))
  t1042 = zext<?>(v11092)
  t1043 = extract<63:56>(v11492)
  t1044 = extract<55:48>(v11492)
  t1045 = extract<47:40>(v11492)
  t1046 = extract<39:32>(v11492)
  t1047 = extract<31:24>(v11492)
  t1048 = extract<23:16>(v11492)
  t1049 = extract<15:8>(v11492)
  t1050 = extract<63:56>(v11577)
  t1051 = extract<55:48>(v11577)
  t1052 = extract<47:40>(v11577)
  t1053 = extract<39:32>(v11577)
  t1054 = extract<31:24>(v11577)
  t1055 = extract<23:16>(v11577)
  t1056 = extract<15:8>(v11577)
  t1057 = extract<63:56>(v11854)
  t1058 = extract<55:48>(v11854)
  t1059 = extract<47:40>(v11854)
  t1060 = extract<39:32>(v11854)
  t1061 = extract<31:24>(v11854)
  t1062 = extract<23:16>(v11854)
  t1063 = extract<15:8>(v11854)
  t1064 = extract<63:56>(v11858)
  t1065 = extract<55:48>(v11858)
  t1066 = extract<47:40>(v11858)
  t1067 = extract<39:32>(v11858)
  t1068 = extract<31:24>(v11858)
  t1069 = extract<23:16>(v11858)
  t1070 = extract<15:8>(v11858)
  t1071 = extract<63:56>(v11878)
  t1072 = extract<55:48>(v11878)
  t1073 = extract<47:40>(v11878)
  t1074 = extract<39:32>(v11878)
  t1075 = extract<31:24>(v11878)
  t1076 = extract<23:16>(v11878)
  t1077 = extract<15:8>(v11878)
  t1078 = extract<63:56>(v11874)
  t1079 = extract<55:48>(v11874)
  t1080 = extract<47:40>(v11874)
  t1081 = extract<39:32>(v11874)
  t1082 = extract<31:24>(v11874)
  t1083 = extract<23:16>(v11874)
  t1084 = extract<15:8>(v11874)
  t1085 = extract<63:56>(v11832)
  t1086 = extract<55:48>(v11832)
  t1087 = extract<47:40>(v11832)
  t1088 = extract<39:32>(v11832)
  t1089 = extract<31:24>(v11832)
  t1090 = extract<23:16>(v11832)
  t1091 = extract<15:8>(v11832)
  t1092 = extract<7:0>(v12143)
  t1093 = (0x2 * extract<7:0>(v12143))
  t1094 = (0x3 * extract<7:0>(v12143))
  t1095 = (0x4 * extract<7:0>(v12143))
  t1096 = (0x5 * extract<7:0>(v12143))
  t1097 = (0x6 * extract<7:0>(v12143))
  t1098 = (0x7 * extract<7:0>(v12143))
  t1099 = (0x8 * extract<7:0>(v12143))
  t1100 = (0x9 * extract<7:0>(v12143))
  t1101 = (0xa * extract<7:0>(v12143))
  t1102 = (0xb * extract<7:0>(v12143))
  t1103 = (0xc * extract<7:0>(v12143))
  t1104 = (0xd * extract<7:0>(v12143))
  t1105 = (0xe * extract<7:0>(v12143))
  t1106 = (0xf * extract<7:0>(v12143))
  t1107 = (0x10 * extract<7:0>(v12143))
  t1108 = (0x11 * extract<7:0>(v12143))
  t1109 = (0x12 * extract<7:0>(v12143))
  t1110 = (0x13 * extract<7:0>(v12143))
  t1111 = (0x14 * extract<7:0>(v12143))
  t1112 = (0x15 * extract<7:0>(v12143))
  t1113 = (0x16 * extract<7:0>(v12143))
  t1114 = (0x17 * extract<7:0>(v12143))
  t1115 = (0x18 * extract<7:0>(v12143))
  t1116 = (0x19 * extract<7:0>(v12143))
  t1117 = (0x1a * extract<7:0>(v12143))
  t1118 = (0x1b * extract<7:0>(v12143))
  t1119 = (0x1c * extract<7:0>(v12143))
  t1120 = (0x1d * extract<7:0>(v12143))
  t1121 = (0x1e * extract<7:0>(v12143))
  t1122 = (0x1f * extract<7:0>(v12143))
  t1123 = (0x20 * extract<7:0>(v12143))
  t1124 = (0x21 * extract<7:0>(v12143))
  t1125 = (0x22 * extract<7:0>(v12143))
  t1126 = (0x23 * extract<7:0>(v12143))
  t1127 = (0x24 * extract<7:0>(v12143))
  t1128 = (0x25 * extract<7:0>(v12143))
  t1129 = (0x26 * extract<7:0>(v12143))
  t1130 = (0x27 * extract<7:0>(v12143))
  t1131 = (0x28 * extract<7:0>(v12143))
  t1132 = (0x29 * extract<7:0>(v12143))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a998a8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807235c5: mov rbp, rsp
    rbp = v2770;

    // 0x1807235cf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807235da: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807235e3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1807235ec: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x1807235fb: mov rax, r13
    rax = v2833;

    // 0x1807235fe: sub rax, r10
    rax = t1;

    // 0x180723608: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180723637: mov r11, rdx
    r11 = v2889;

    // 0x18072367d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180723689: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180723695: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1807236b0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1807236bf: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1807236cb: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1807236da: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1807236e9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1807236f8: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180723707: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18072370f: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180723772: mov r15, r9
    r15 = v2856;

    // 0x180723821: sub rcx, rax
    rcx = v3375;

    // 0x180723860: add rsi, rcx
    rsi = v3412;

    // 0x180723863: add rax, r13
    rax = v2833;

    // 0x180723880: add rsi, r9
    rsi = v3461;

    // 0x1807238bc: sub rsi, r10
    rsi = v3528;

    // 0x1807238d6: imul rsi, r8
    rsi = t2;

    // 0x1807238da: mov r8, r9
    r8 = v3461;

    // 0x1807238e0: add r8, r8
    r8 = v3573;

    // 0x1807238e3: lea r11, [r9 + rsi]
    r11 = v3567;

    // 0x1807238e7: mov rdi, r11
    rdi = v3588;

    // 0x1807238ea: sub r11, r8
    r11 = v3588;

    // 0x1807238f1: mov rcx, r9
    rcx = v3461;

    // 0x1807238f8: mov r8, rsi
    r8 = v3567;

    // 0x1807238fb: mov rax, rsi
    rax = v3567;

    // 0x1807238fe: shr rsi, 0x23
    rsi = t3;

    // 0x180723905: add r10, r13
    r10 = v2833;

    // 0x180723916: and r8, rsi
    r8 = t4;

    // 0x180723919: and rdi, rsi
    rdi = t5;

    // 0x18072391c: shr rax, 0x24
    rax = t6;

    // 0x180723927: adc ecx, eax
    rcx = t7;

    // 0x180723929: and r11, rsi
    r11 = t8;

    // 0x180723933: sbb ecx, r9d
    rcx = t7;

    // 0x18072393a: mov rdi, rcx
    rdi = v3723;

    // 0x18072393d: shl rdi, 0x24
    rdi = t9;

    // 0x180723941: or rdi, r11
    rdi = t10;

    // 0x180723951: sub rcx, rdi
    rcx = t11;

    // 0x18072395e: add rsi, rcx
    rsi = t12;

    // 0x180723965: add rsi, rdi
    rsi = v3751;

    // 0x180723968: mov r8, rdi
    r8 = v3751;

    // 0x18072399d: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2831;

    // 0x1807239a4: mov rdx, rbx
    rdx = v3850;

    // 0x1807239a7: and rdx, rax
    rdx = t13;

    // 0x1807239aa: lea rsi, [rbx + 0x10]
    rsi = t14;

    // 0x1807239ae: and rsi, rax
    rsi = t15;

    // 0x1807239b5: mov rax, rbx
    rax = v3850;

    // 0x1807239b8: shr rax, 0x25
    rax = t16;

    // 0x1807239bf: adc eax, 0
    rax = t17;

    // 0x1807239c2: shl rax, 0x25
    rax = t18;

    // 0x1807239c6: or rax, rsi
    rax = t19;

    // 0x1807239e3: mov r9, qword ptr [rbp - 0x98]
    r9 = v3048;

    // 0x1807239ea: mov rdx, r9
    rdx = v3933;

    // 0x1807239ed: sub rdx, rax
    rdx = t20;

    // 0x1807239f0: add rsi, rdx
    rsi = t21;

    // 0x180723a00: add rdi, rdx
    rdi = t22;

    // 0x180723a03: mov r11, qword ptr [rbp - 0x90]
    r11 = v2895;

    // 0x180723a0e: add rax, rsi
    rax = v3907;

    // 0x180723a11: sub rdi, rsi
    rdi = v3962;

    // 0x180723a1e: add rdx, rdi
    rdx = t23;

    // 0x180723a3b: add r8, rdi
    r8 = v3797;

    // 0x180723a3e: add rdi, qword ptr [rcx + r13]
    rdi = v3789;

    // 0x180723a46: sub rdi, r8
    rdi = v4029;

    // 0x180723a49: add r8, rsi
    r8 = v4004;

    // 0x180723a5d: add rcx, rdi
    rcx = v4067;

    // 0x180723a6f: mov rax, qword ptr [rbp - 0x130]
    rax = v2970;

    // 0x180723aaa: sub rcx, rdx
    rcx = v4151;

    // 0x180723aba: add rdx, r13
    rdx = v2833;

    // 0x180723ac1: mov r8, qword ptr [rax + rdx]
    r8 = v3789;

    // 0x180723ad2: mov r10, r15
    r10 = v3201;

    // 0x180723afe: mov rdi, r8
    rdi = v4193;

    // 0x180723b01: shr rdi, 0x26
    rdi = t24;

    // 0x180723b0f: mov rax, rdi
    rax = v4269;

    // 0x180723b12: mul rcx
    rax = t25;
    rdx = t26;

    // 0x180723b15: mov rsi, rax
    rsi = v4280;

    // 0x180723b18: mov rcx, rdx
    rcx = v4281;

    // 0x180723b20: imul eax, edi
    rax = t27;

    // 0x180723b23: add ecx, eax
    rcx = t28;

    // 0x180723b36: mov rax, r8
    rax = v4193;

    // 0x180723b39: and rax, rdx
    rax = t29;

    // 0x180723b3c: mov edi, r8d
    rdi = t30;

    // 0x180723b3f: shl edi, 0xc
    rdi = t31;

    // 0x180723b42: sub edi, r8d
    rdi = t32;

    // 0x180723b4f: mul rdx
    rax = t33;
    rdx = t34;

    // 0x180723b52: mov r15, rax
    r15 = v4349;

    // 0x180723b55: mov r12, rdx
    r12 = v4350;

    // 0x180723b58: add r12d, edi
    r12 = t35;

    // 0x180723b5b: add r15, rsi
    r15 = t36;

    // 0x180723b5e: adc r12d, ecx
    r12 = t37;

    // 0x180723b61: mov rsi, r15
    rsi = v4367;

    // 0x180723b64: shr rsi, 0x3c
    rsi = t38;

    // 0x180723b68: mov rax, r15
    rax = v4367;

    // 0x180723b6b: shr rax, 0x3f
    rax = t39;

    // 0x180723b6f: shl al, 3
    rax = t40;

    // 0x180723b72: and sil, 7
    rsi = t41;

    // 0x180723b76: or sil, al
    rsi = t42;

    // 0x180723b79: mov ecx, r12d
    rcx = t37;

    // 0x180723b7c: shl ecx, 0x19
    rcx = t43;

    // 0x180723b7f: mov r8, r15
    r8 = v4367;

    // 0x180723b82: shr r8, 0x27
    r8 = t44;

    // 0x180723b86: or r8d, ecx
    r8 = t45;

    // 0x180723b89: mov rdx, r15
    rdx = v4367;

    // 0x180723b8c: neg rdx
    rdx = t46;

    // 0x180723b98: mov rdi, r15
    rdi = v4367;

    // 0x180723b9b: shr rdi, cl
    rdi = t47;

    // 0x180723b9e: mov ecx, esi
    rcx = t48;

    // 0x180723ba0: shr rdi, cl
    rdi = t49;

    // 0x180723bad: and rdx, rax
    rdx = t50;

    // 0x180723bb0: mov rcx, rdi
    rcx = v4489;

    // 0x180723bb3: and rcx, rax
    rcx = t51;

    // 0x180723bb6: mov rsi, rcx
    rsi = v4507;

    // 0x180723bbd: mov rcx, rdi
    rcx = v4489;

    // 0x180723bc0: sub rcx, r15
    rcx = t52;

    // 0x180723bc3: mov r10, rdi
    r10 = v4489;

    // 0x180723bc6: shr r10, 0x27
    r10 = t53;

    // 0x180723bd2: mov ebx, r10d
    rbx = t54;

    // 0x180723bd5: adc ebx, -1
    rbx = t55;

    // 0x180723bd8: sub ebx, r8d
    rbx = t56;

    // 0x180723bdb: and rcx, rax
    rcx = t57;

    // 0x180723be1: adc ebx, 0
    rbx = t58;

    // 0x180723be4: shl rbx, 0x27
    rbx = t59;

    // 0x180723be8: or rbx, rcx
    rbx = t60;

    // 0x180723bf5: mov rax, rbx
    rax = v4617;

    // 0x180723bf8: xor rax, r10
    rax = t61;

    // 0x180723bfb: imul rax, r10
    rax = t62;

    // 0x180723bff: mov rcx, rax
    rcx = v4635;

    // 0x180723c02: shr rcx, 0x3c
    rcx = t63;

    // 0x180723c06: mov rdx, rax
    rdx = v4635;

    // 0x180723c09: shr rdx, 0x20
    rdx = t64;

    // 0x180723c0d: shr rdx, cl
    rdx = t65;

    // 0x180723c10: xor rdx, rax
    rdx = t66;

    // 0x180723c13: mov r11, rdx
    r11 = v4664;

    // 0x180723c20: mov rdx, rbx
    rdx = v4617;

    // 0x180723c23: xor rdx, rsi
    rdx = t67;

    // 0x180723c26: imul rdx, rsi
    rdx = t68;

    // 0x180723c2a: mov rcx, rdx
    rcx = v4684;

    // 0x180723c2d: shr rcx, 0x3c
    rcx = t69;

    // 0x180723c31: mov rax, rdx
    rax = v4684;

    // 0x180723c34: shr rax, 0x20
    rax = t70;

    // 0x180723c38: shr rax, cl
    rax = t71;

    // 0x180723c3b: imul r11, r10
    r11 = t72;

    // 0x180723c3f: xor rax, rdx
    rax = t73;

    // 0x180723c42: imul rax, rsi
    rax = t74;

    // 0x180723c46: xor rax, r11
    rax = t75;

    // 0x180723c49: mov r10, r11
    r10 = v4713;

    // 0x180723c5c: sete r14b
    r14 = t76;

    // 0x180723c71: mov rdx, rbx
    rdx = v4617;

    // 0x180723c7b: xor rdx, rax
    rdx = t77;

    // 0x180723c7e: imul rdx, rax
    rdx = t78;

    // 0x180723c82: mov rcx, rdx
    rcx = v4785;

    // 0x180723c85: shr rcx, 0x3c
    rcx = t79;

    // 0x180723c89: mov rsi, rdx
    rsi = v4785;

    // 0x180723c8c: shr rsi, 0x20
    rsi = t80;

    // 0x180723c90: shr rsi, cl
    rsi = t81;

    // 0x180723c93: xor rsi, rdx
    rsi = t82;

    // 0x180723c96: imul rsi, rax
    rsi = t83;

    // 0x180723c9a: xor rsi, r11
    rsi = t84;

    // 0x180723cb3: sete cl
    rcx = t85;

    // 0x180723cb6: mov eax, ecx
    rax = t86;

    // 0x180723cc8: xor rbx, r11
    rbx = t87;

    // 0x180723ccb: imul rbx, r11
    rbx = t88;

    // 0x180723ccf: mov rcx, rbx
    rcx = v4881;

    // 0x180723cd2: shr rcx, 0x3c
    rcx = t89;

    // 0x180723cd6: mov rsi, rbx
    rsi = v4881;

    // 0x180723cd9: shr rsi, 0x20
    rsi = t90;

    // 0x180723cdd: shr rsi, cl
    rsi = t91;

    // 0x180723ce0: xor rsi, rbx
    rsi = t92;

    // 0x180723ce3: imul rsi, r11
    rsi = t93;

    // 0x180723ce7: mov edx, eax
    rdx = t86;

    // 0x180723ce9: and edx, r14d
    rdx = t94;

    // 0x180723cec: xor rsi, r10
    rsi = t95;

    // 0x180723cfe: sete cl
    rcx = t96;

    // 0x180723d07: mov r10, qword ptr [rbp - 0x10]
    r10 = v3203;

    // 0x180723d1b: and edx, ecx
    rdx = t97;

    // 0x180723d1d: imul r9, rdx
    r9 = t98;

    // 0x180723d21: mov rsi, rdx
    rsi = v4985;

    // 0x180723d24: add rax, r9
    rax = t99;

    // 0x180723d27: mov rbx, rax
    rbx = v4998;

    // 0x180723d34: mov r14, qword ptr [rbp - 0x50]
    r14 = v3201;

    // 0x180723d3b: mov r9, qword ptr [rbp - 0x80]
    r9 = v4219;

    // 0x180723d3f: mov rcx, r9
    rcx = v5019;

    // 0x180723d55: mov r13, r10
    r13 = v4964;

    // 0x180723d65: imul rdx, rsi
    rdx = t100;

    // 0x180723d6d: add rcx, rdx
    rcx = t101;

    // 0x180723d70: mov r10, rcx
    r10 = v5076;

    // 0x180723d8d: mov r11, rcx
    r11 = v5097;

    // 0x180723dbd: imul rcx, rsi
    rcx = t102;

    // 0x180723dc1: add rdx, rcx
    rdx = t103;

    // 0x180723dc4: mov rsi, rdx
    rsi = v5156;

    // 0x180723dc7: mov rax, rdi
    rax = v4489;

    // 0x180723dca: and rax, r15
    rax = t104;

    // 0x180723dcd: add rax, rax
    rax = t105;

    // 0x180723dd0: lea rcx, [rdi + r15]
    rcx = t106;

    // 0x180723dd4: mov rdx, rcx
    rdx = v5183;

    // 0x180723dd7: sub rcx, rax
    rcx = t107;

    // 0x180723dda: shl r12d, 0x1a
    r12 = t108;

    // 0x180723dde: shr r15, 0x26
    r15 = t109;

    // 0x180723de2: or r15d, r12d
    r15 = t110;

    // 0x180723de5: shr rdi, 0x26
    rdi = t111;

    // 0x180723de9: and edi, r15d
    rdi = t112;

    // 0x180723dec: mov rax, qword ptr [rbp - 0xd0]
    rax = v3190;

    // 0x180723e06: xor r11, qword ptr [rbp - 0xd8]
    r11 = t113;

    // 0x180723e29: and rdx, rax
    rdx = t114;

    // 0x180723e30: adc r8d, dword ptr [rbp - 0x78]
    r8 = t115;

    // 0x180723e34: and rcx, rax
    rcx = t116;

    // 0x180723e3a: sbb r8d, edi
    r8 = t117;

    // 0x180723e3d: shl r8, 0x27
    r8 = t118;

    // 0x180723e41: or r8, rcx
    r8 = t119;

    // 0x180723e4e: and rax, r8
    rax = t120;

    // 0x180723e51: shr r8, 0x26
    r8 = t121;

    // 0x180723e5f: imul r8, rcx
    r8 = t122;

    // 0x180723e6d: imul rax, rcx
    rax = t123;

    // 0x180723e71: add rax, r8
    rax = t124;

    // 0x180723e85: mov rax, qword ptr [rbp - 0x18]
    rax = v3035;

    // 0x180723e89: mov rsi, rax
    rsi = v5411;

    // 0x180723e8c: xor rsi, rdx
    rsi = t125;

    // 0x180723e8f: imul rsi, rdx
    rsi = t126;

    // 0x180723e93: mov rcx, rsi
    rcx = v5422;

    // 0x180723e96: shr rcx, 0x3c
    rcx = t127;

    // 0x180723e9a: mov r9, rsi
    r9 = v5422;

    // 0x180723e9d: shr r9, 0x20
    r9 = t128;

    // 0x180723ea1: shr r9, cl
    r9 = t129;

    // 0x180723eae: mov r8, rax
    r8 = v5411;

    // 0x180723eb1: mov r10, rax
    r10 = v5411;

    // 0x180723eb4: xor r8, rdi
    r8 = t130;

    // 0x180723eb7: imul r8, rdi
    r8 = t131;

    // 0x180723ebb: mov rcx, r8
    rcx = v5464;

    // 0x180723ebe: shr rcx, 0x3c
    rcx = t132;

    // 0x180723ec2: mov rax, r8
    rax = v5464;

    // 0x180723ec5: shr rax, 0x20
    rax = t133;

    // 0x180723ec9: shr rax, cl
    rax = t134;

    // 0x180723ecc: xor r9, rsi
    r9 = t135;

    // 0x180723ecf: imul r9, rdx
    r9 = t136;

    // 0x180723ed3: xor rax, r8
    rax = t137;

    // 0x180723ed6: imul rax, rdi
    rax = t138;

    // 0x180723ee4: mov rdi, r10
    rdi = v5455;

    // 0x180723ee7: xor rdi, rsi
    rdi = t139;

    // 0x180723eea: imul rdi, rsi
    rdi = t140;

    // 0x180723eee: mov rcx, rdi
    rcx = v5526;

    // 0x180723ef1: shr rcx, 0x3c
    rcx = t141;

    // 0x180723ef5: mov rdx, rdi
    rdx = v5526;

    // 0x180723ef8: shr rdx, 0x20
    rdx = t142;

    // 0x180723efc: shr rdx, cl
    rdx = t143;

    // 0x180723eff: xor rdx, rdi
    rdx = t144;

    // 0x180723f02: imul rdx, rsi
    rdx = t145;

    // 0x180723f06: xor rdx, rax
    rdx = t146;

    // 0x180723f13: mov rdi, r10
    rdi = v5455;

    // 0x180723f16: xor rdi, rsi
    rdi = t147;

    // 0x180723f19: imul rdi, rsi
    rdi = t148;

    // 0x180723f1d: mov rcx, rdi
    rcx = v5584;

    // 0x180723f20: shr rcx, 0x3c
    rcx = t149;

    // 0x180723f24: mov r8, rdi
    r8 = v5584;

    // 0x180723f27: shr r8, 0x20
    r8 = t150;

    // 0x180723f2b: shr r8, cl
    r8 = t151;

    // 0x180723f38: xor rcx, rdx
    rcx = t152;

    // 0x180723f3b: xor r8, rdi
    r8 = t153;

    // 0x180723f3e: imul r8, rsi
    r8 = t154;

    // 0x180723f42: xor r8, rax
    r8 = t155;

    // 0x180723f4f: xor rdi, r8
    rdi = t156;

    // 0x180723f52: xor r9, rax
    r9 = t157;

    // 0x180723f66: add rdx, r9
    rdx = t158;

    // 0x180723f6b: or rdi, rcx
    rdi = t159;

    // 0x180723f6e: sete sil
    rsi = t160;

    // 0x180723f7c: mov r8, r10
    r8 = v5455;

    // 0x180723f7f: xor r8, rdi
    r8 = t161;

    // 0x180723f82: imul r8, rdi
    r8 = t162;

    // 0x180723f86: mov rcx, r8
    rcx = v5704;

    // 0x180723f89: shr rcx, 0x3c
    rcx = t163;

    // 0x180723f8d: mov r9, r8
    r9 = v5704;

    // 0x180723f90: shr r9, 0x20
    r9 = t164;

    // 0x180723f94: shr r9, cl
    r9 = t165;

    // 0x180723f97: xor r9, r8
    r9 = t166;

    // 0x180723f9a: imul r9, rdi
    r9 = t167;

    // 0x180723f9e: xor r9, rax
    r9 = t168;

    // 0x180723fb3: sete al
    rax = t169;

    // 0x180723fb6: and eax, esi
    rax = t170;

    // 0x180723fbc: imul rdx, rax
    rdx = t171;

    // 0x180723fc0: mov r11, r14
    r11 = v5010;

    // 0x180723fc6: mov r12, qword ptr [rbp - 0x90]
    r12 = v2895;

    // 0x180723fd0: mov rsi, rax
    rsi = v5794;

    // 0x180723fe1: sub r9, rdx
    r9 = t172;

    // 0x180723fed: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4193;

    // 0x180723ff4: mov r8d, ebx
    r8 = t173;

    // 0x180723ff7: shr rbx, cl
    rbx = t174;

    // 0x180724024: add r9, rdx
    r9 = v5784;

    // 0x18072402e: mov rax, r8
    rax = v5844;

    // 0x180724035: mov r15, rdi
    r15 = v5876;

    // 0x18072403f: mov r9, r8
    r9 = v5908;

    // 0x180724049: add r9, rax
    r9 = v5934;

    // 0x18072404c: add r9, rbx
    r9 = v5867;

    // 0x18072405a: mov rax, r9
    rax = v5946;

    // 0x18072406a: mov rsi, r9
    rsi = v5946;

    // 0x18072407d: mov rdx, r9
    rdx = v5946;

    // 0x180724084: mov rdi, rdx
    rdi = v6009;

    // 0x1807240f2: mov rsi, r9
    rsi = v5946;

    // 0x1807240fd: mov rdx, rsi
    rdx = v6231;

    // 0x180724103: add rdx, rdx
    rdx = v6240;

    // 0x18072410a: mov rdi, rcx
    rdi = v6255;

    // 0x18072410d: sub rcx, rdx
    rcx = v6255;

    // 0x180724113: mov rdx, r9
    rdx = v5946;

    // 0x18072411a: mov r8, rdx
    r8 = v6276;

    // 0x180724124: mov rdx, rsi
    rdx = v6231;

    // 0x18072414f: or rdx, rcx
    rdx = v6353;

    // 0x18072416c: mov rsi, rax
    rsi = v6390;

    // 0x18072417a: add rax, rsi
    rax = v6440;

    // 0x18072417d: add rax, rdx
    rax = v6420;

    // 0x180724180: mov rcx, rax
    rcx = v6452;

    // 0x180724189: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3592;

    // 0x18072418d: sub rsi, rax
    rsi = v6477;

    // 0x180724194: and rsi, r13
    rsi = t175;

    // 0x18072419b: mov r13, qword ptr [rbp - 0x38]
    r13 = v3723;

    // 0x18072419f: adc r13d, 0
    r13 = t176;

    // 0x1807241a7: adc r13d, -1
    r13 = t177;

    // 0x1807241ab: sub r13d, eax
    r13 = t177;

    // 0x1807241ae: shl r13, 0x24
    r13 = t178;

    // 0x1807241b2: or r13, rsi
    r13 = t179;

    // 0x1807241bf: mov rsi, r13
    rsi = v6552;

    // 0x1807241c2: xor rsi, rdx
    rsi = t180;

    // 0x1807241c5: imul rsi, rdx
    rsi = t181;

    // 0x1807241c9: mov rcx, rsi
    rcx = v6570;

    // 0x1807241cc: shr rcx, 0x3c
    rcx = t182;

    // 0x1807241d0: mov rax, rsi
    rax = v6570;

    // 0x1807241d3: shr rax, 0x20
    rax = t183;

    // 0x1807241d7: shr rax, cl
    rax = t184;

    // 0x1807241da: xor rax, rsi
    rax = t185;

    // 0x1807241dd: imul rax, rdx
    rax = t186;

    // 0x1807241eb: mov rsi, r13
    rsi = v6552;

    // 0x1807241ee: xor rsi, rdx
    rsi = t187;

    // 0x1807241f1: imul rsi, rdx
    rsi = t188;

    // 0x1807241f5: mov rcx, rsi
    rcx = v6621;

    // 0x1807241f8: shr rcx, 0x3c
    rcx = t189;

    // 0x1807241fc: mov rdi, rsi
    rdi = v6621;

    // 0x1807241ff: shr rdi, 0x20
    rdi = t190;

    // 0x180724203: shr rdi, cl
    rdi = t191;

    // 0x180724206: xor rdi, rsi
    rdi = t192;

    // 0x180724209: imul rdi, rdx
    rdi = t193;

    // 0x18072420d: xor rdi, rax
    rdi = t194;

    // 0x180724217: mov rcx, rdi
    rcx = v6661;

    // 0x18072421a: mov r14, qword ptr [rbp - 0x148]
    r14 = v5887;

    // 0x180724221: sub rcx, r14
    rcx = t195;

    // 0x18072422e: add rdx, rcx
    rdx = t196;

    // 0x180724231: mov r9, rdx
    r9 = v6693;

    // 0x18072423e: mov rdi, r13
    rdi = v6552;

    // 0x180724241: xor rdi, rdx
    rdi = t197;

    // 0x180724244: imul rdi, rdx
    rdi = t198;

    // 0x180724248: mov rcx, rdi
    rcx = v6714;

    // 0x18072424b: shr rcx, 0x3c
    rcx = t199;

    // 0x18072424f: mov r8, rdi
    r8 = v6714;

    // 0x180724252: shr r8, 0x20
    r8 = t200;

    // 0x180724256: shr r8, cl
    r8 = t201;

    // 0x180724259: xor r8, rdi
    r8 = t202;

    // 0x18072425c: imul r8, rdx
    r8 = t203;

    // 0x18072426a: imul rcx, qword ptr [rbp - 0x128]
    rcx = t204;

    // 0x180724279: xor r8, rax
    r8 = t205;

    // 0x18072428b: sete dl
    rdx = t206;

    // 0x18072429e: mov r8, r13
    r8 = v6552;

    // 0x1807242a5: xor r8, rdi
    r8 = t207;

    // 0x1807242a8: imul r8, rdi
    r8 = t208;

    // 0x1807242ac: mov rcx, r8
    rcx = v6837;

    // 0x1807242af: shr rcx, 0x3c
    rcx = t209;

    // 0x1807242b3: mov r10, r8
    r10 = v6837;

    // 0x1807242b6: shr r10, 0x20
    r10 = t210;

    // 0x1807242ba: shr r10, cl
    r10 = t211;

    // 0x1807242bd: xor r10, r8
    r10 = t212;

    // 0x1807242c0: imul r10, rdi
    r10 = t213;

    // 0x1807242c4: xor r10, rax
    r10 = t214;

    // 0x1807242d6: sete dil
    rdi = t215;

    // 0x1807242e8: mov r10, r13
    r10 = v6552;

    // 0x1807242eb: xor r10, r8
    r10 = t216;

    // 0x1807242ee: imul r10, r8
    r10 = t217;

    // 0x1807242f2: mov rcx, r10
    rcx = v6918;

    // 0x1807242f5: shr rcx, 0x3c
    rcx = t218;

    // 0x1807242f9: mov rbx, r10
    rbx = v6918;

    // 0x1807242fc: shr rbx, 0x20
    rbx = t219;

    // 0x180724300: shr rbx, cl
    rbx = t220;

    // 0x180724303: xor rbx, r10
    rbx = t221;

    // 0x180724306: imul rbx, r8
    rbx = t222;

    // 0x18072430a: xor rbx, rax
    rbx = t223;

    // 0x18072431f: sete al
    rax = t224;

    // 0x180724326: and eax, edi
    rax = t225;

    // 0x18072432a: mov rsi, rax
    rsi = v6991;

    // 0x18072433b: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2983;

    // 0x180724342: mov rax, rbx
    rax = v7013;

    // 0x180724345: xor rax, rdi
    rax = t226;

    // 0x180724348: imul rax, rdi
    rax = t227;

    // 0x18072434c: mov rcx, rax
    rcx = v7024;

    // 0x18072434f: shr rcx, 0x3c
    rcx = t228;

    // 0x180724353: mov rdx, rax
    rdx = v7024;

    // 0x180724356: shr rdx, 0x20
    rdx = t229;

    // 0x18072435a: shr rdx, cl
    rdx = t230;

    // 0x18072435d: xor rdx, rax
    rdx = t231;

    // 0x18072436a: mov r10, rbx
    r10 = v7013;

    // 0x18072436d: xor r10, r8
    r10 = t232;

    // 0x180724370: imul r10, r8
    r10 = t233;

    // 0x180724374: mov rcx, r10
    rcx = v7071;

    // 0x180724377: shr rcx, 0x3c
    rcx = t234;

    // 0x18072437b: mov rax, r10
    rax = v7071;

    // 0x18072437e: shr rax, 0x20
    rax = t235;

    // 0x180724382: shr rax, cl
    rax = t236;

    // 0x180724385: imul rdx, rdi
    rdx = t237;

    // 0x180724389: xor rax, r10
    rax = t238;

    // 0x18072438c: imul rax, r8
    rax = t239;

    // 0x180724390: mov r8, r9
    r8 = v6701;

    // 0x180724397: xor rdx, rax
    rdx = t240;

    // 0x1807243a4: xor rcx, rdx
    rcx = t241;

    // 0x1807243bf: mov rdi, rbx
    rdi = v7013;

    // 0x1807243c2: xor rdi, rdx
    rdi = t242;

    // 0x1807243c5: imul rdi, rdx
    rdi = t243;

    // 0x1807243c9: mov rcx, rdi
    rcx = v7163;

    // 0x1807243cc: shr rcx, 0x3c
    rcx = t244;

    // 0x1807243d0: mov r10, rdi
    r10 = v7163;

    // 0x1807243d3: shr r10, 0x20
    r10 = t245;

    // 0x1807243d7: shr r10, cl
    r10 = t246;

    // 0x1807243da: xor r10, rdi
    r10 = t247;

    // 0x1807243dd: imul r10, rdx
    r10 = t248;

    // 0x1807243e1: xor r10, rax
    r10 = t249;

    // 0x1807243ee: xor rcx, r10
    rcx = t250;

    // 0x180724406: mov r10, rbx
    r10 = v7013;

    // 0x180724409: mov r11, rbx
    r11 = v7013;

    // 0x18072440c: xor r10, rdx
    r10 = t251;

    // 0x18072440f: imul r10, rdx
    r10 = t252;

    // 0x180724413: mov rcx, r10
    rcx = v7247;

    // 0x180724416: shr rcx, 0x3c
    rcx = t253;

    // 0x18072441a: mov rbx, r10
    rbx = v7247;

    // 0x18072441d: shr rbx, 0x20
    rbx = t254;

    // 0x180724421: shr rbx, cl
    rbx = t255;

    // 0x180724424: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3102;

    // 0x180724432: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5235;

    // 0x18072443c: xor rbx, r10
    rbx = t256;

    // 0x18072443f: imul rbx, rdx
    rbx = t257;

    // 0x180724443: xor rbx, rax
    rbx = t258;

    // 0x180724450: xor r13, rbx
    r13 = t259;

    // 0x180724453: sete dil
    rdi = t260;

    // 0x180724468: mov rbx, r11
    rbx = v7238;

    // 0x18072446b: xor rbx, r10
    rbx = t261;

    // 0x18072446e: imul rbx, r10
    rbx = t262;

    // 0x180724472: mov rcx, rbx
    rcx = v7333;

    // 0x180724475: shr rcx, 0x3c
    rcx = t263;

    // 0x180724479: mov rdx, rbx
    rdx = v7333;

    // 0x18072447c: shr rdx, 0x20
    rdx = t264;

    // 0x180724480: shr rdx, cl
    rdx = t265;

    // 0x180724483: mov rcx, rsi
    rcx = v7278;

    // 0x180724486: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5250;

    // 0x18072448a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5265;

    // 0x180724495: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5283;

    // 0x18072449c: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5390;

    // 0x1807244a7: xor rdx, rbx
    rdx = t266;

    // 0x1807244aa: imul rdx, r10
    rdx = t267;

    // 0x1807244ae: xor rdx, rax
    rdx = t268;

    // 0x1807244b8: mov rbx, rdx
    rbx = v7405;

    // 0x1807244bb: sub rbx, r14
    rbx = t269;

    // 0x1807244be: sub rbx, r8
    rbx = v7425;

    // 0x1807244cb: mov rax, qword ptr [rbp - 0x18]
    rax = v3035;

    // 0x1807244cf: mov r12, rax
    r12 = v7443;

    // 0x1807244d2: xor r12, r15
    r12 = t270;

    // 0x1807244d5: imul r12, r15
    r12 = t271;

    // 0x1807244d9: mov rcx, r12
    rcx = v7454;

    // 0x1807244dc: shr rcx, 0x3c
    rcx = t272;

    // 0x1807244e0: mov rdx, r12
    rdx = v7454;

    // 0x1807244e3: shr rdx, 0x20
    rdx = t273;

    // 0x1807244e7: shr rdx, cl
    rdx = t274;

    // 0x1807244f4: add r10, rbx
    r10 = t275;

    // 0x1807244f7: xor rdx, r12
    rdx = t276;

    // 0x1807244fa: imul rdx, r15
    rdx = t277;

    // 0x180724508: mov r12, rax
    r12 = v7443;

    // 0x18072450b: mov rbx, rax
    rbx = v7443;

    // 0x18072450e: xor r12, r15
    r12 = t278;

    // 0x180724511: imul r12, r15
    r12 = t279;

    // 0x180724515: mov rcx, r12
    rcx = v7517;

    // 0x180724518: shr rcx, 0x3c
    rcx = t280;

    // 0x18072451c: mov rsi, r12
    rsi = v7517;

    // 0x18072451f: shr rsi, 0x20
    rsi = t281;

    // 0x180724523: shr rsi, cl
    rsi = t282;

    // 0x180724526: xor rsi, r12
    rsi = t283;

    // 0x180724529: imul rsi, r15
    rsi = t284;

    // 0x18072452d: xor rdx, rsi
    rdx = t285;

    // 0x18072453a: xor rax, r15
    rax = t286;

    // 0x18072453d: imul rax, r15
    rax = t287;

    // 0x180724541: mov rcx, rax
    rcx = v7573;

    // 0x180724544: shr rcx, 0x3c
    rcx = t288;

    // 0x180724548: mov r12, rax
    r12 = v7573;

    // 0x18072454b: shr r12, 0x20
    r12 = t289;

    // 0x18072454f: shr r12, cl
    r12 = t290;

    // 0x18072455c: xor rcx, rdx
    rcx = t291;

    // 0x18072455f: xor r12, rax
    r12 = t292;

    // 0x180724562: imul r12, r15
    r12 = t293;

    // 0x180724566: xor r12, rsi
    r12 = t294;

    // 0x180724573: xor rdx, r12
    rdx = t295;

    // 0x180724576: or rdx, rcx
    rdx = t296;

    // 0x180724583: mov r15, rbx
    r15 = v7508;

    // 0x180724586: xor r15, rax
    r15 = t297;

    // 0x180724589: imul r15, rax
    r15 = t298;

    // 0x18072458d: mov rcx, r15
    rcx = v7656;

    // 0x180724590: shr rcx, 0x3c
    rcx = t299;

    // 0x180724594: mov r12, r15
    r12 = v7656;

    // 0x180724597: shr r12, 0x20
    r12 = t300;

    // 0x18072459b: shr r12, cl
    r12 = t301;

    // 0x18072459e: xor r12, r15
    r12 = t302;

    // 0x1807245a1: imul r12, rax
    r12 = t303;

    // 0x1807245a5: xor r12, rsi
    r12 = t304;

    // 0x1807245b2: xor rcx, r12
    rcx = t305;

    // 0x1807245b5: mov al, byte ptr [rbp - 0x80]
    rax = t306;

    // 0x1807245b8: and al, byte ptr [rbp - 0x88]
    rax = t307;

    // 0x1807245be: and al, dil
    rax = t308;

    // 0x1807245c1: movzx eax, al
    rax = t309;

    // 0x1807245d2: mov rax, qword ptr [rbp - 0x50]
    rax = v3201;

    // 0x1807245d9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3190;

    // 0x1807245e7: mov rdi, r14
    rdi = v6681;

    // 0x1807245ea: add r11, r14
    r11 = v6681;

    // 0x1807245f7: sub r15, r11
    r15 = t310;

    // 0x180724609: or rcx, rdx
    rcx = t311;

    // 0x18072460c: sete r12b
    r12 = t312;

    // 0x18072461a: mov rax, rbx
    rax = v7508;

    // 0x18072461d: xor rax, rdx
    rax = t313;

    // 0x180724620: imul rax, rdx
    rax = t314;

    // 0x180724624: mov rcx, rax
    rcx = v7833;

    // 0x180724627: shr rcx, 0x3c
    rcx = t315;

    // 0x18072462b: mov rbx, rax
    rbx = v7833;

    // 0x18072462e: shr rbx, 0x20
    rbx = t316;

    // 0x180724632: shr rbx, cl
    rbx = t317;

    // 0x180724635: xor rbx, rax
    rbx = t318;

    // 0x180724638: imul rbx, rdx
    rbx = t319;

    // 0x18072463c: xor rbx, rsi
    rbx = t320;

    // 0x180724646: sub rbx, rdi
    rbx = t321;

    // 0x180724649: sub rbx, r8
    rbx = v7891;

    // 0x18072464c: sub rbx, r10
    rbx = v7899;

    // 0x18072464f: sub rbx, r15
    rbx = v7907;

    // 0x18072465c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4617;

    // 0x180724663: xor rsi, rdx
    rsi = t322;

    // 0x180724666: imul rsi, rdx
    rsi = t323;

    // 0x18072466a: mov rcx, rsi
    rcx = v7934;

    // 0x18072466d: shr rcx, 0x3c
    rcx = t324;

    // 0x180724671: mov r10, rsi
    r10 = v7934;

    // 0x180724674: shr r10, 0x20
    r10 = t325;

    // 0x180724678: shr r10, cl
    r10 = t326;

    // 0x180724685: add rcx, rbx
    rcx = t327;

    // 0x180724688: xor r10, rsi
    r10 = t328;

    // 0x18072468b: imul r10, rdx
    r10 = t329;

    // 0x18072468f: xor r10, qword ptr [rbp - 0xb8]
    r10 = t330;

    // 0x1807246ab: mov rdx, r10
    rdx = v7984;

    // 0x1807246ae: sub rdx, r11
    rdx = t331;

    // 0x1807246b1: sub rdx, r15
    rdx = v8026;

    // 0x1807246b4: sub rdx, rcx
    rdx = v8034;

    // 0x1807246c1: add rsi, rdx
    rsi = t332;

    // 0x1807246c4: add r11, qword ptr [rbp - 0x140]
    r11 = t333;

    // 0x1807246cb: add r11, r15
    r11 = v8060;

    // 0x1807246ce: add r11, rcx
    r11 = v8068;

    // 0x1807246d1: mov rax, qword ptr [rbp - 0x58]
    rax = v4996;

    // 0x1807246dc: mov rdi, rax
    rdi = v8086;

    // 0x1807246e3: add r11, rsi
    r11 = v8076;

    // 0x1807246e6: or r13, qword ptr [rbp - 0x150]
    r13 = t334;

    // 0x1807246fb: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x1807246ff: imul rsi, rax
    rsi = t335;

    // 0x180724703: mov rdx, r12
    rdx = v8002;

    // 0x180724706: or rdx, r14
    rdx = v7789;

    // 0x180724709: mov r14, rdx
    r14 = v8137;

    // 0x18072471e: or r13, qword ptr [rbp - 0x158]
    r13 = t336;

    // 0x180724725: setne dl
    rdx = t337;

    // 0x180724728: or dl, r8b
    rdx = t338;

    // 0x18072472b: and dl, r9b
    rdx = t339;

    // 0x18072472e: mov r9, qword ptr [rbp - 0x78]
    r9 = v6756;

    // 0x180724732: mov ebx, r9d
    rbx = t340;

    // 0x180724735: not bl
    rbx = t341;

    // 0x180724737: or bl, r8b
    rbx = t342;

    // 0x18072473a: or bl, byte ptr [rbp - 1]
    rbx = t343;

    // 0x18072473d: mov r8b, byte ptr [rbp - 2]
    r8 = t344;

    // 0x180724741: or r8b, byte ptr [rbp - 3]
    r8 = t345;

    // 0x180724745: or r8b, bl
    r8 = t346;

    // 0x180724748: and r8b, dl
    r8 = t347;

    // 0x18072474b: movzx r10d, r8b
    r10 = t348;

    // 0x18072474f: or r10, r14
    r10 = v8237;

    // 0x180724756: imul r10, rax
    r10 = t349;

    // 0x180724764: imul rdx, r10
    rdx = t350;

    // 0x180724768: add rdx, rsi
    rdx = t351;

    // 0x180724775: imul rsi, rax
    rsi = t352;

    // 0x180724779: imul r10, rcx
    r10 = t353;

    // 0x18072477d: add r10, rsi
    r10 = t354;

    // 0x180724784: add r10, rdx
    r10 = v8267;

    // 0x180724791: mov rax, qword ptr [rbp - 0x50]
    rax = v3201;

    // 0x1807247c7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3048;

    // 0x1807247e9: mov r12, rax
    r12 = v8307;

    // 0x1807247ec: mov rax, qword ptr [rbp - 0x40]
    rax = v2818;

    // 0x1807247f0: sub rcx, rax
    rcx = t355;

    // 0x1807247fd: add r9, rcx
    r9 = t356;

    // 0x180724804: add r9, rdx
    r9 = t357;

    // 0x180724811: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6552;

    // 0x180724815: mov rbx, rdi
    rbx = v8444;

    // 0x180724818: xor rbx, rsi
    rbx = t358;

    // 0x18072481b: imul rbx, rsi
    rbx = t359;

    // 0x18072481f: mov rcx, rbx
    rcx = v8455;

    // 0x180724822: shr rcx, 0x3c
    rcx = t360;

    // 0x180724826: mov rdx, rbx
    rdx = v8455;

    // 0x180724829: shr rdx, 0x20
    rdx = t361;

    // 0x18072482d: shr rdx, cl
    rdx = t362;

    // 0x180724830: xor ebx, edx
    rbx = t363;

    // 0x18072483c: mov rdx, rdi
    rdx = v8444;

    // 0x18072483f: xor rdx, r8
    rdx = t364;

    // 0x180724842: imul rdx, r8
    rdx = t365;

    // 0x180724846: mov rcx, rdx
    rcx = v8503;

    // 0x180724849: shr rcx, 0x3c
    rcx = t366;

    // 0x18072484d: mov r14, rdx
    r14 = v8503;

    // 0x180724850: shr r14, 0x20
    r14 = t367;

    // 0x180724854: shr r14, cl
    r14 = t368;

    // 0x180724857: imul esi, ebx
    rsi = t369;

    // 0x18072485a: xor edx, r14d
    rdx = t370;

    // 0x18072485d: imul r8d, edx
    r8 = t371;

    // 0x180724861: xor r8d, esi
    r8 = t372;

    // 0x180724864: mov ecx, r8d
    rcx = t372;

    // 0x180724867: xor cl, 0x50
    rcx = t373;

    // 0x18072486a: add cl, 0x28
    rcx = t374;

    // 0x18072486d: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5980;

    // 0x180724874: lea ebx, [rcx + rdx]
    rbx = t375;

    // 0x180724877: or dl, cl
    rdx = t376;

    // 0x180724879: mov r14d, ebx
    r14 = t375;

    // 0x18072487c: sub bl, dl
    rbx = t377;

    // 0x180724883: add rax, r9
    rax = v8410;

    // 0x18072488a: mov r13d, ecx
    r13 = t378;

    // 0x18072488d: and r13b, 7
    r13 = t379;

    // 0x180724891: and r14b, 7
    r14 = t380;

    // 0x180724895: shr cl, 3
    rcx = t381;

    // 0x180724898: mov r15d, ecx
    r15 = t382;

    // 0x18072489b: and r15b, 7
    r15 = t383;

    // 0x18072489f: mov rdi, qword ptr [rbp - 0x168]
    rdi = v6009;

    // 0x1807248a6: lea esi, [rcx + rdi]
    rsi = t384;

    // 0x1807248a9: or cl, dil
    rcx = t381;

    // 0x1807248af: seta r13b
    r13 = t385;

    // 0x1807248b3: and bl, 7
    rbx = t377;

    // 0x1807248b9: seta r14b
    r14 = t386;

    // 0x1807248bd: add sil, r13b
    rsi = t387;

    // 0x1807248c0: mov eax, esi
    rax = t388;

    // 0x1807248c2: sub sil, cl
    rsi = t389;

    // 0x1807248c5: sub sil, r14b
    rsi = t390;

    // 0x1807248c8: mov edx, esi
    rdx = t391;

    // 0x1807248ca: shl sil, 3
    rsi = t392;

    // 0x1807248ce: or sil, bl
    rsi = t392;

    // 0x1807248d1: and al, 7
    rax = t393;

    // 0x1807248d3: and dl, 7
    rdx = t394;

    // 0x1807248d9: seta bl
    rbx = t377;

    // 0x1807248df: sete r15b
    r15 = t395;

    // 0x1807248e3: and r15b, r13b
    r15 = t396;

    // 0x1807248e6: or r15b, bl
    r15 = t396;

    // 0x1807248eb: seta al
    rax = t397;

    // 0x1807248ee: add cl, r14b
    rcx = t398;

    // 0x1807248f1: neg cl
    rcx = t399;

    // 0x1807248f6: sete cl
    rcx = t400;

    // 0x1807248f9: and cl, r14b
    rcx = t401;

    // 0x1807248fc: or cl, al
    rcx = t402;

    // 0x1807248fe: sub r15b, cl
    r15 = t403;

    // 0x180724901: shl r15b, 6
    r15 = t404;

    // 0x180724905: and sil, 0x3f
    rsi = t405;

    // 0x180724909: or sil, r15b
    rsi = t406;

    // 0x18072490c: mov r15, r12
    r15 = v8408;

    // 0x180724918: xor cl, r8b
    rcx = t407;

    // 0x18072491b: add cl, 0xc2
    rcx = t408;

    // 0x18072491e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v5946;

    // 0x180724925: mov r14, r12
    r14 = v8897;

    // 0x18072492b: mov ecx, esi
    rcx = t409;

    // 0x180724930: mov rax, r14
    rax = v8911;

    // 0x180724936: add rax, rax
    rax = v8920;

    // 0x18072493d: mov rdx, rcx
    rdx = v8935;

    // 0x180724940: sub rcx, rax
    rcx = v8935;

    // 0x180724943: mov rax, r14
    rax = v8911;

    // 0x180724946: mov rbx, r14
    rbx = v8911;

    // 0x18072497e: or rbx, rcx
    rbx = v9004;

    // 0x18072498b: lea rdx, [rax + r11]
    rdx = t410;

    // 0x18072498f: add rdx, 0x1b723
    rdx = t411;

    // 0x1807249a2: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1807249b2: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5861;

    // 0x1807249c0: mov rsi, qword ptr [rbp - 0x188]
    rsi = v5876;

    // 0x1807249ce: mov rcx, rax
    rcx = v9064;

    // 0x1807249d9: add rdx, rbx
    rdx = v9105;

    // 0x1807249ea: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8601;

    // 0x1807249ee: sub rcx, rdx
    rcx = t412;

    // 0x1807249f1: add rcx, rsi
    rcx = v9149;

    // 0x1807249f4: add rcx, rbx
    rcx = v9157;

    // 0x1807249f7: sub rax, rdx
    rax = t412;

    // 0x1807249fa: mov r13, qword ptr [rbp - 0x28]
    r13 = v6991;

    // 0x180724a02: add rdx, rax
    rdx = v9147;

    // 0x180724a05: sub rcx, rax
    rcx = v9165;

    // 0x180724a08: add rax, r9
    rax = v8597;

    // 0x180724a0b: mov r14, qword ptr [rbp - 0x20]
    r14 = v7732;

    // 0x180724a13: add rdx, rcx
    rdx = v9187;

    // 0x180724a16: add rax, rcx
    rax = v9213;

    // 0x180724a19: mov r11, qword ptr [rbp - 0x58]
    r11 = v8086;

    // 0x180724a1d: or r11, qword ptr [rbp - 0x18]
    r11 = v8137;

    // 0x180724a2c: add rax, rdx
    rax = v9217;

    // 0x180724a3e: mov r10, r15
    r10 = v8863;

    // 0x180724a44: mov rax, qword ptr [rbp - 0x98]
    rax = v3048;

    // 0x180724a4f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2983;

    // 0x180724a56: sub rsi, rdi
    rsi = t413;

    // 0x180724a63: add rsi, rax
    rsi = t414;

    // 0x180724a66: mov r9, qword ptr [rbp - 0x70]
    r9 = v5766;

    // 0x180724a6a: mov rbx, r9
    rbx = v9319;

    // 0x180724a6d: imul rbx, rsi
    rbx = t415;

    // 0x180724a71: add rcx, rbx
    rcx = t416;

    // 0x180724a74: mov r15, qword ptr [rbp - 0xa0]
    r15 = v8345;

    // 0x180724a7b: sub r15, rcx
    r15 = t417;

    // 0x180724a7e: xor r8b, 0x34
    r8 = t418;

    // 0x180724a82: add r8b, 0xc9
    r8 = t419;

    // 0x180724a86: mov ecx, r8d
    rcx = t420;

    // 0x180724a89: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5946;

    // 0x180724a9d: add rdx, r15
    rdx = t421;

    // 0x180724aa0: mov r15, qword ptr [rbp - 0x10]
    r15 = v5794;

    // 0x180724ab6: add rdi, rbx
    rdi = t422;

    // 0x180724ab9: add rdi, rdx
    rdi = v9394;

    // 0x180724abc: sub rax, rdi
    rax = t423;

    // 0x180724abf: add rcx, rax
    rcx = v9410;

    // 0x180724ac2: add rax, r8
    rax = v9410;

    // 0x180724ac5: sub rsi, rbx
    rsi = t424;

    // 0x180724ac8: sub rsi, rdx
    rsi = v9434;

    // 0x180724acf: sub rax, rcx
    rax = v9426;

    // 0x180724ad2: sub rsi, rcx
    rsi = v9442;

    // 0x180724ad5: add rcx, rdi
    rcx = v9402;

    // 0x180724adc: sub rsi, rax
    rsi = v9462;

    // 0x180724adf: add rcx, rax
    rcx = v9470;

    // 0x180724aec: add rax, rcx
    rax = t425;

    // 0x180724af3: add rax, rsi
    rax = v9500;

    // 0x180724b15: xor rbx, qword ptr [rbp - 0xd8]
    rbx = t426;

    // 0x180724b1c: mov r10, rbx
    r10 = v9550;

    // 0x180724b1f: neg r10
    r10 = t427;

    // 0x180724b22: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2996;

    // 0x180724b26: sub rdi, rbx
    rdi = t428;

    // 0x180724b2d: imul rdi, r9
    rdi = t429;

    // 0x180724b31: mov r8, r10
    r8 = v9559;

    // 0x180724b34: sub r8, rdi
    r8 = t430;

    // 0x180724b41: mov rax, qword ptr [rbp - 0x198]
    rax = v3751;

    // 0x180724b48: imul r11, rax
    r11 = t431;

    // 0x180724b4c: lea r14, [r8 + rax]
    r14 = t432;

    // 0x180724b50: mov rax, r14
    rax = v9610;

    // 0x180724b57: add rdi, rax
    rdi = v9588;

    // 0x180724b5a: sub r8, rax
    r8 = v9594;

    // 0x180724b5d: add r11, r8
    r11 = t433;

    // 0x180724b64: mov rsi, r13
    rsi = v9181;

    // 0x180724b71: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4617;

    // 0x180724b78: mov r12, rdx
    r12 = v9650;

    // 0x180724b7b: xor r12, r9
    r12 = t434;

    // 0x180724b7e: imul r12, r9
    r12 = t435;

    // 0x180724b82: mov rcx, r12
    rcx = v9661;

    // 0x180724b85: shr rcx, 0x3c
    rcx = t436;

    // 0x180724b89: mov r15, r12
    r15 = v9661;

    // 0x180724b8c: shr r15, 0x20
    r15 = t437;

    // 0x180724b90: shr r15, cl
    r15 = t438;

    // 0x180724b93: add rax, r11
    rax = v9642;

    // 0x180724b96: sub r14, rax
    r14 = v9610;

    // 0x180724b99: xor r15, r12
    r15 = t439;

    // 0x180724b9c: imul r15, r9
    r15 = t440;

    // 0x180724baa: xor rdx, r9
    rdx = t441;

    // 0x180724bad: imul rdx, r9
    rdx = t442;

    // 0x180724bb1: mov rcx, rdx
    rcx = v9726;

    // 0x180724bb4: shr rcx, 0x3c
    rcx = t443;

    // 0x180724bb8: mov r13, rdx
    r13 = v9726;

    // 0x180724bbb: shr r13, 0x20
    r13 = t444;

    // 0x180724bbf: shr r13, cl
    r13 = t445;

    // 0x180724bc2: xor r13, rdx
    r13 = t446;

    // 0x180724bc5: imul r13, r9
    r13 = t447;

    // 0x180724bc9: xor r13, r15
    r13 = t448;

    // 0x180724bd6: xor rcx, r13
    rcx = t449;

    // 0x180724be3: imul r9, rcx
    r9 = t450;

    // 0x180724be7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7732;

    // 0x180724bef: sub r8, r14
    r8 = v9626;

    // 0x180724bf2: add r8, r9
    r8 = t451;

    // 0x180724bf5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9569;

    // 0x180724bf9: sub rcx, rdi
    rcx = t452;

    // 0x180724bfc: sub rcx, r14
    rcx = v9812;

    // 0x180724bff: sub rcx, r11
    rcx = v9820;

    // 0x180724c07: sub r8, r11
    r8 = v9802;

    // 0x180724c0a: sub r8, rcx
    r8 = v9840;

    // 0x180724c0d: mov r9, rcx
    r9 = v9836;

    // 0x180724c1a: add rcx, r8
    rcx = t453;

    // 0x180724c1d: add rdi, rbx
    rdi = t454;

    // 0x180724c20: add rdi, r11
    rdi = v9868;

    // 0x180724c23: add rdi, r14
    rdi = v9876;

    // 0x180724c26: add rdi, r9
    rdi = v9884;

    // 0x180724c2e: add rdi, rcx
    rdi = v9892;

    // 0x180724c31: mov rax, qword ptr [rbp - 0x108]
    rax = v2673;

    // 0x180724c3f: mov rcx, rsi
    rcx = v9646;

    // 0x180724c42: or rcx, rdx
    rcx = v9788;

    // 0x180724c45: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3100;

    // 0x180724c4c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8381;

    // 0x180724c50: sub rdx, rdi
    rdx = v9936;

    // 0x180724c53: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5794;

    // 0x180724c6d: sub r8, rdx
    r8 = v9965;

    // 0x180724c78: or rcx, rsi
    rcx = v9946;

    // 0x180724c7b: mov rdi, rcx
    rdi = v9992;

    // 0x180724c7e: mov r15, qword ptr [rbp - 0x120]
    r15 = v3009;

    // 0x180724caf: mov r14, qword ptr [rbp - 0x50]
    r14 = v3201;

    // 0x180724ccd: xor rdi, r13
    rdi = t455;

    // 0x180724cda: imul r11, rdi
    r11 = t456;

    // 0x180724ce8: add rdi, r11
    rdi = t457;

    // 0x180724ceb: mov r11, r8
    r11 = v10015;

    // 0x180724cee: sub r11, r15
    r11 = v10065;

    // 0x180724cf1: add r9, r11
    r9 = v10032;

    // 0x180724cf4: mov r12, qword ptr [rbp - 0x60]
    r12 = v7789;

    // 0x180724cfc: sub r8, r9
    r8 = v10015;

    // 0x180724cff: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8002;

    // 0x180724d0a: sub r11, r9
    r11 = v10067;

    // 0x180724d0d: sub r11, r8
    r11 = v10103;

    // 0x180724d10: add rdi, r11
    rdi = v10057;

    // 0x180724d13: add rdx, r15
    rdx = v10001;

    // 0x180724d16: add rdx, r9
    rdx = v10085;

    // 0x180724d19: add rdx, r8
    rdx = v10099;

    // 0x180724d1c: mov r15, qword ptr [rbp - 0x58]
    r15 = v8086;

    // 0x180724d24: add rdx, rdi
    rdx = v10153;

    // 0x180724d2e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6756;

    // 0x180724d32: sub rdx, rbx
    rdx = t458;

    // 0x180724d39: add rbx, rdx
    rbx = v9550;

    // 0x180724d3c: sub r10, rdx
    r10 = v9559;

    // 0x180724d5a: add r9, r10
    r9 = t459;

    // 0x180724d61: add rbx, r9
    rbx = v10190;

    // 0x180724d64: sub r10, r9
    r10 = v10198;

    // 0x180724d71: xor r9, r13
    r9 = t460;

    // 0x180724d7e: imul r11, r9
    r11 = t461;

    // 0x180724d82: mov r9, qword ptr [rbp - 0x128]
    r9 = v3022;

    // 0x180724d89: add r9, r10
    r9 = t462;

    // 0x180724d90: mov r8, rsi
    r8 = v10097;

    // 0x180724d93: add rbx, r9
    rbx = v10231;

    // 0x180724d96: sub r10, r9
    r10 = v10239;

    // 0x180724da3: add r9, r11
    r9 = t463;

    // 0x180724da6: add r9, r10
    r9 = t464;

    // 0x180724da9: mov rsi, r15
    rsi = v10151;

    // 0x180724db0: add r9, rbx
    r9 = v10278;

    // 0x180724dc8: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v3061;

    // 0x180724dcf: imul r9, r15
    r9 = t465;

    // 0x180724dd3: mov r11, qword ptr [rbp - 0x68]
    r11 = v8239;

    // 0x180724dd7: imul r11, r15
    r11 = t466;

    // 0x180724de5: imul rbx, r11
    rbx = t467;

    // 0x180724de9: add rbx, r9
    rbx = t468;

    // 0x180724df6: imul r9, r15
    r9 = t469;

    // 0x180724dfa: imul r11, rdx
    r11 = t470;

    // 0x180724dfe: add r11, r9
    r11 = t471;

    // 0x180724e05: mov r15, rsi
    r15 = v10312;

    // 0x180724e08: add r11, rbx
    r11 = v10359;

    // 0x180724e12: mov r12, rax
    r12 = v9912;

    // 0x180724e22: mov r11, qword ptr [rbp - 0x98]
    r11 = v3048;

    // 0x180724e29: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3074;

    // 0x180724e30: sub r9, r11
    r9 = t472;

    // 0x180724e33: sub r9, rdx
    r9 = t473;

    // 0x180724e36: mov rbx, r9
    rbx = v10433;

    // 0x180724e43: add r9, rbx
    r9 = t474;

    // 0x180724e46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9235;

    // 0x180724e4a: or rsi, rcx
    rsi = v9992;

    // 0x180724e61: add r9, rsi
    r9 = v10476;

    // 0x180724e6b: mov rdx, rcx
    rdx = v9992;

    // 0x180724e6e: mov r11, qword ptr [rbp - 0x110]
    r11 = v2831;

    // 0x180724e95: add r9, r11
    r9 = v10505;

    // 0x180724ea2: imul rdx, r11
    rdx = t475;

    // 0x180724ea6: add rdx, r10
    rdx = v10533;

    // 0x180724ea9: mov r14, qword ptr [rbp - 0x60]
    r14 = v7789;

    // 0x180724eb1: add r9, rdx
    r9 = v10523;

    // 0x180724eb4: sub r10, rdx
    r10 = v10519;

    // 0x180724ec1: imul rdx, r11
    rdx = t476;

    // 0x180724ec5: add rdx, r10
    rdx = v10569;

    // 0x180724ecc: add r9, r10
    r9 = v10551;

    // 0x180724ecf: sub rdx, r10
    rdx = v10573;

    // 0x180724ed6: add rdx, r9
    rdx = v10585;

    // 0x180724ee0: mov rdx, rcx
    rdx = v9992;

    // 0x180724ee3: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3087;

    // 0x180724f0a: sub rdi, r11
    rdi = t477;

    // 0x180724f17: add rdi, rax
    rdi = t478;

    // 0x180724f1a: add r9, r11
    r9 = v10626;

    // 0x180724f1d: add rdi, r10
    rdi = v10654;

    // 0x180724f24: add r9, rdi
    r9 = v10662;

    // 0x180724f27: sub r10, rdi
    r10 = v10640;

    // 0x180724f34: imul rdx, r11
    rdx = t479;

    // 0x180724f38: add rdx, r10
    rdx = v10700;

    // 0x180724f3f: mov rbx, r8
    rbx = v10276;

    // 0x180724f42: add r9, r10
    r9 = v10682;

    // 0x180724f45: sub rdx, r10
    rdx = v10704;

    // 0x180724f4c: add rdx, r9
    rdx = v10718;

    // 0x180724f57: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9977;

    // 0x180724f5b: add rsi, qword ptr [rbp - 0x30]
    rsi = v9948;

    // 0x180724f69: xor rdx, r13
    rdx = t480;

    // 0x180724f76: imul rax, rdx
    rax = t481;

    // 0x180724f7a: mov r8, qword ptr [rbp - 0x118]
    r8 = v3100;

    // 0x180724f88: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8137;

    // 0x180724f90: sub rsi, r8
    rsi = v10786;

    // 0x180724f93: add rsi, rax
    rsi = v10778;

    // 0x180724f96: add rdx, rdi
    rdx = v10796;

    // 0x180724f99: sub rsi, rdi
    rsi = v10808;

    // 0x180724fa6: add rax, rsi
    rax = t482;

    // 0x180724fad: add rax, rdx
    rax = v10816;

    // 0x180724fb8: mov r8, qword ptr [rbp - 0x138]
    r8 = v3102;

    // 0x180724fe9: mov r10, qword ptr [rbp - 0x50]
    r10 = v3201;

    // 0x180724ff0: sub rcx, r8
    rcx = t483;

    // 0x180724ffd: add rdi, rcx
    rdi = t484;

    // 0x180725000: add rax, r8
    rax = v10865;

    // 0x180725003: add rdi, rdx
    rdi = v10904;

    // 0x18072500a: mov r13, r14
    r13 = v10545;

    // 0x18072500d: add rax, rdi
    rax = v10912;

    // 0x180725010: sub rdx, rdi
    rdx = v10879;

    // 0x18072501d: imul rcx, r8
    rcx = t485;

    // 0x180725021: add rcx, rdx
    rcx = v10952;

    // 0x180725028: add rax, rdx
    rax = v10934;

    // 0x18072502b: sub rcx, rdx
    rcx = v10956;

    // 0x180725032: add rcx, rax
    rcx = v10968;

    // 0x180725035: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3128;

    // 0x18072504d: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3115;

    // 0x18072506f: mov eax, dword ptr [rbp - 0xdc]
    rax = t486;

    // 0x180725075: and al, byte ptr [rbp - 0xe0]
    rax = t487;

    // 0x18072507b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3190;

    // 0x180725082: and al, cl
    rax = t488;

    // 0x180725084: mov esi, eax
    rsi = t489;

    // 0x180725089: mov al, byte ptr [rbp - 0x80]
    rax = t490;

    // 0x18072508c: and al, byte ptr [rbp - 0xb0]
    rax = t491;

    // 0x180725092: and al, byte ptr [rbp - 0x88]
    rax = t492;

    // 0x180725098: movzx eax, al
    rax = t493;

    // 0x1807250ab: or rcx, qword ptr [rbp - 0x10]
    rcx = v5794;

    // 0x1807250af: mov r14, qword ptr [rbp - 0x70]
    r14 = v5766;

    // 0x1807250b3: or rcx, r14
    rcx = v11119;

    // 0x1807250b6: or rcx, rax
    rcx = v11121;

    // 0x1807250b9: or rcx, rbx
    rcx = v11128;

    // 0x1807250bc: or rcx, rdi
    rcx = v11135;

    // 0x1807250bf: mov r10, qword ptr [rbp - 0x28]
    r10 = v6991;

    // 0x1807250c3: or rcx, r10
    rcx = v11142;

    // 0x1807250c6: mov rax, rcx
    rax = v11151;

    // 0x1807250d0: add rdx, r8
    rdx = v11165;

    // 0x1807250d3: add rax, qword ptr [rbp - 0x1d8]
    rax = v2926;

    // 0x1807250ff: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v3141;

    // 0x18072510a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8239;

    // 0x180725120: add rdx, rcx
    rdx = v11221;

    // 0x180725135: add rsi, rcx
    rsi = v11247;

    // 0x18072513c: add rsi, rdx
    rsi = v11237;

    // 0x180725147: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v5649;

    // 0x18072514e: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6661;

    // 0x180725155: sub rcx, rsi
    rcx = t494;

    // 0x180725162: add rax, rcx
    rax = t495;

    // 0x180725169: lea rdx, [rsi + rax]
    rdx = v11286;

    // 0x18072516d: neg rdx
    rdx = t496;

    // 0x180725170: mov r8, rdx
    r8 = v11314;

    // 0x180725173: mov r10, qword ptr [rbp - 0x140]
    r10 = v2792;

    // 0x18072517a: sub r8, r10
    r8 = t497;

    // 0x180725187: add rcx, r8
    rcx = t498;

    // 0x18072518a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7732;

    // 0x180725192: sub rdx, rcx
    rdx = v11314;

    // 0x18072519f: add rdi, rdx
    rdi = t499;

    // 0x1807251a6: sub r8, rcx
    r8 = v11326;

    // 0x1807251a9: sub r8, rdi
    r8 = v11372;

    // 0x1807251b6: add r9, r8
    r9 = t500;

    // 0x1807251bd: sub rdx, r9
    rdx = v11350;

    // 0x1807251c0: add rdx, qword ptr [rbp - 0xb8]
    rdx = t501;

    // 0x1807251c7: sub rdx, rdi
    rdx = v11410;

    // 0x1807251d4: add r8, rdx
    r8 = t502;

    // 0x1807251d7: add rsi, r10
    rsi = t503;

    // 0x1807251da: add rsi, rcx
    rsi = v11436;

    // 0x1807251dd: mov rcx, rsi
    rcx = v11444;

    // 0x1807251e0: add rcx, rax
    rcx = v11452;

    // 0x1807251e3: add rcx, rdi
    rcx = v11454;

    // 0x1807251e6: add rcx, r9
    rcx = v11462;

    // 0x1807251f3: add rax, rcx
    rax = t504;

    // 0x1807251fa: add rax, r8
    rax = v11480;

    // 0x180725212: add rax, qword ptr [rbp - 0xc0]
    rax = t505;

    // 0x180725227: add rcx, rax
    rcx = v11533;

    // 0x180725251: add rax, qword ptr [rbp - 0xc8]
    rax = t506;

    // 0x18072526a: imul rax, r14
    rax = t507;

    // 0x180725278: imul rcx, r14
    rcx = t508;

    // 0x180725286: add rdx, rcx
    rdx = t509;

    // 0x18072528e: sub rcx, rdx
    rcx = v11604;

    // 0x18072529b: add rdi, rcx
    rdi = t510;

    // 0x1807252a3: sub rcx, rdi
    rcx = v11622;

    // 0x1807252b0: add r8, rcx
    r8 = t511;

    // 0x1807252b7: sub rcx, r8
    rcx = v11644;

    // 0x1807252c4: add r9, rcx
    r9 = t512;

    // 0x1807252cb: sub rcx, r9
    rcx = v11666;

    // 0x1807252d8: add r10, rcx
    r10 = t513;

    // 0x1807252df: sub rcx, r10
    rcx = v11688;

    // 0x1807252ec: add rcx, rsi
    rcx = t514;

    // 0x1807252f3: add rax, qword ptr [rbp - 0x130]
    rax = t515;

    // 0x1807252fa: add rax, rdx
    rax = v11732;

    // 0x1807252fd: add rax, rdi
    rax = v11740;

    // 0x180725300: add rax, r8
    rax = v11748;

    // 0x180725303: add rax, r9
    rax = v11756;

    // 0x180725306: add rax, r10
    rax = v11764;

    // 0x180725309: add rax, rcx
    rax = v11772;

    // 0x180725316: add rcx, rax
    rcx = t516;

    // 0x180725319: add rcx, qword ptr [rbp - 0x38]
    rcx = t517;

    // 0x180725324: pop rbp
    rbp = v2057;

    // 0x1803c1b0a: mov rsp, r12
    rsp = v10410;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8297;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9265;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9512;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9904;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10157;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10318;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10391;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10484;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10605;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10738;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10846;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10988;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11267;

    // 0x18009c515: mov rsi, rcx
    rsi = v11846;

    // 0x18009c52c: mov r8, rdx
    r8 = v11848;

    // 0x18009c52f: imul r8, rax
    r8 = t518;

    // 0x18009c533: mov r15, r8
    r15 = v12010;

    // 0x18009c536: shr r15, 0x20
    r15 = t519;

    // 0x18009c53a: mov rcx, r8
    rcx = v12010;

    // 0x18009c53d: shr rcx, 0x3c
    rcx = t520;

    // 0x18009c541: shr r15, cl
    r15 = t521;

    // 0x18009c544: xor r15, r8
    r15 = t522;

    // 0x18009c547: imul r15, rax
    r15 = t523;

    // 0x18009c54b: xor r15, rdx
    r15 = t524;

    // 0x18009c569: imul rax, r15
    rax = t525;

    // 0x18009c577: xor rdi, rdx
    rdi = t526;

    // 0x18009c57a: xor rdi, rax
    rdi = t527;

    // 0x18009c587: imul rax, r15
    rax = t528;

    // 0x18009c595: xor rbx, rax
    rbx = t529;

    // 0x18009c5d5: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18009c5dc: shr r9, 9
    r9 = 0x0;

    // 0x18009c5e0: imul r15, r14
    r15 = t530;

    // 0x18009c5eb: sub rax, r15
    rax = t531;

    // 0x18009c5ee: mov rcx, rdi
    rcx = v12089;

    // 0x18009c5f1: mov rdx, rbx
    rdx = v12104;

    // 0x18009c5f8: pop rbx
    rbx = v11866;

    // 0x18009c5f9: pop rdi
    rdi = v11832;

    // 0x18009c5fa: pop rsi
    rsi = v11874;

    // 0x18009c5fb: pop r12
    r12 = v11868;

    // 0x18009c5fd: pop r13
    r13 = v11878;

    // 0x18009c5ff: pop r14
    r14 = v11858;

    // 0x18009c601: pop r15
    r15 = v11854;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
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
    *(uint8_t*)0x7fff001fee7f = t539;
    *(uint8_t*)0x7fff001fee7e = t540;
    *(uint8_t*)0x7fff001fee7d = t541;
    *(uint8_t*)0x7fff001fee7c = t542;
    *(uint8_t*)0x7fff001fee7b = t543;
    *(uint8_t*)0x7fff001fee7a = t544;
    *(uint8_t*)0x7fff001fee79 = t545;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t546;
    *(uint8_t*)0x7fff001fee26 = t547;
    *(uint8_t*)0x7fff001fee25 = t548;
    *(uint8_t*)0x7fff001fee24 = t549;
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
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
    *(uint8_t*)0x7fff001feebf = t553;
    *(uint8_t*)0x7fff001feebe = t554;
    *(uint8_t*)0x7fff001feebd = t555;
    *(uint8_t*)0x7fff001feebc = t556;
    *(uint8_t*)0x7fff001feebb = t557;
    *(uint8_t*)0x7fff001feeba = t558;
    *(uint8_t*)0x7fff001feeb9 = t559;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t560;
    *(uint8_t*)0x7fff001feec6 = t561;
    *(uint8_t*)0x7fff001feec5 = t562;
    *(uint8_t*)0x7fff001feec4 = t563;
    *(uint8_t*)0x7fff001feec3 = t564;
    *(uint8_t*)0x7fff001feec2 = t565;
    *(uint8_t*)0x7fff001feec1 = t566;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t567;
    *(uint8_t*)0x7fff001feee6 = t568;
    *(uint8_t*)0x7fff001feee5 = t569;
    *(uint8_t*)0x7fff001feee4 = t570;
    *(uint8_t*)0x7fff001feee3 = t571;
    *(uint8_t*)0x7fff001feee2 = t572;
    *(uint8_t*)0x7fff001feee1 = t573;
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
    *(uint8_t*)0x7fff001feeff = t574;
    *(uint8_t*)0x7fff001feefe = t575;
    *(uint8_t*)0x7fff001feefd = t576;
    *(uint8_t*)0x7fff001feefc = t577;
    *(uint8_t*)0x7fff001feefb = t578;
    *(uint8_t*)0x7fff001feefa = t579;
    *(uint8_t*)0x7fff001feef9 = t580;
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
    *(uint8_t*)0x7fff001fef0f = t581;
    *(uint8_t*)0x7fff001fef0e = t582;
    *(uint8_t*)0x7fff001fef0d = t583;
    *(uint8_t*)0x7fff001fef0c = t584;
    *(uint8_t*)0x7fff001fef0b = t585;
    *(uint8_t*)0x7fff001fef0a = t586;
    *(uint8_t*)0x7fff001fef09 = t587;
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
    *(uint8_t*)0x7fff001fef37 = t588;
    *(uint8_t*)0x7fff001fef36 = t589;
    *(uint8_t*)0x7fff001fef35 = t590;
    *(uint8_t*)0x7fff001fef34 = t591;
    *(uint8_t*)0x7fff001fef33 = t592;
    *(uint8_t*)0x7fff001fef32 = t593;
    *(uint8_t*)0x7fff001fef31 = t594;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t595;
    *(uint8_t*)0x7fff001fef66 = t596;
    *(uint8_t*)0x7fff001fef65 = t597;
    *(uint8_t*)0x7fff001fef64 = t598;
    *(uint8_t*)0x7fff001fef63 = t599;
    *(uint8_t*)0x7fff001fef62 = t600;
    *(uint8_t*)0x7fff001fef61 = t601;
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
    *(uint8_t*)0x7fff001fef7f = t602;
    *(uint8_t*)0x7fff001fef7e = t603;
    *(uint8_t*)0x7fff001fef7d = t604;
    *(uint8_t*)0x7fff001fef7c = t605;
    *(uint8_t*)0x7fff001fef7b = t606;
    *(uint8_t*)0x7fff001fef7a = t607;
    *(uint8_t*)0x7fff001fef79 = t608;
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
    *(uint8_t*)0x7fff001fefbf = t609;
    *(uint8_t*)0x7fff001fefbe = t610;
    *(uint8_t*)0x7fff001fefbd = t611;
    *(uint8_t*)0x7fff001fefbc = t612;
    *(uint8_t*)0x7fff001fefbb = t613;
    *(uint8_t*)0x7fff001fefba = t614;
    *(uint8_t*)0x7fff001fefb9 = t615;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a81da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a998b9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a998ca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807235c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t609;
    *(uint8_t*)0x7fff001fee36 = t610;
    *(uint8_t*)0x7fff001fee35 = t611;
    *(uint8_t*)0x7fff001fee34 = t612;
    *(uint8_t*)0x7fff001fee33 = t613;
    *(uint8_t*)0x7fff001fee32 = t614;
    *(uint8_t*)0x7fff001fee31 = t615;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807235d3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x97;
    *(uint8_t*)0x7fff001fecf6 = 0x74;
    *(uint8_t*)0x7fff001fecf5 = 0xf;
    *(uint8_t*)0x7fff001fecf4 = 0xe7;
    *(uint8_t*)0x7fff001fecf3 = 0x8;
    *(uint8_t*)0x7fff001fecf2 = 0x8c;
    *(uint8_t*)0x7fff001fecf1 = 0x91;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x1807235df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t616;
    *(uint8_t*)0x7fff001fee06 = t617;
    *(uint8_t*)0x7fff001fee05 = t618;
    *(uint8_t*)0x7fff001fee04 = t619;
    *(uint8_t*)0x7fff001fee03 = t620;
    *(uint8_t*)0x7fff001fee02 = t621;
    *(uint8_t*)0x7fff001fee01 = t622;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1807235e8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t623;
    *(uint8_t*)0x7fff001fedf6 = t624;
    *(uint8_t*)0x7fff001fedf5 = t625;
    *(uint8_t*)0x7fff001fedf4 = t626;
    *(uint8_t*)0x7fff001fedf3 = t627;
    *(uint8_t*)0x7fff001fedf2 = t628;
    *(uint8_t*)0x7fff001fedf1 = t629;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x180723601: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t630;
    *(uint8_t*)0x7fff001fed26 = t631;
    *(uint8_t*)0x7fff001fed25 = t632;
    *(uint8_t*)0x7fff001fed24 = t633;
    *(uint8_t*)0x7fff001fed23 = t634;
    *(uint8_t*)0x7fff001fed22 = t635;
    *(uint8_t*)0x7fff001fed21 = t636;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x18072361a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd0ee24cf593dfe1b;

    // 0x18072362d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd0ee24cf593dfe1c;

    // 0x180723647: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x6d;
    *(uint8_t*)0x7fff001fec6e = 0x5f;
    *(uint8_t*)0x7fff001fec6d = 0x71;
    *(uint8_t*)0x7fff001fec6c = 0xa6;
    *(uint8_t*)0x7fff001fec6b = 0xa0;
    *(uint8_t*)0x7fff001fec6a = 0xec;
    *(uint8_t*)0x7fff001fec69 = 0x80;
    *(uint64_t*)0x7fff001fec68 = v2899;

    // 0x18072365d: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v2926;

    // 0x180723668: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v2945;

    // 0x180723682: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v2970;

    // 0x18072368e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t637;
    *(uint8_t*)0x7fff001fed3e = t638;
    *(uint8_t*)0x7fff001fed3d = t639;
    *(uint8_t*)0x7fff001fed3c = t640;
    *(uint8_t*)0x7fff001fed3b = t641;
    *(uint8_t*)0x7fff001fed3a = t642;
    *(uint8_t*)0x7fff001fed39 = t643;
    *(uint64_t*)0x7fff001fed38 = v2983;

    // 0x18072369d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t644;
    *(uint8_t*)0x7fff001fedee = t645;
    *(uint8_t*)0x7fff001feded = t646;
    *(uint8_t*)0x7fff001fedec = t647;
    *(uint8_t*)0x7fff001fedeb = t648;
    *(uint8_t*)0x7fff001fedea = t649;
    *(uint8_t*)0x7fff001fede9 = t650;
    *(uint64_t*)0x7fff001fede8 = v2996;

    // 0x1807236a9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3009;

    // 0x1807236b8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t651;
    *(uint8_t*)0x7fff001fed0e = t652;
    *(uint8_t*)0x7fff001fed0d = t653;
    *(uint8_t*)0x7fff001fed0c = t654;
    *(uint8_t*)0x7fff001fed0b = t655;
    *(uint8_t*)0x7fff001fed0a = t656;
    *(uint8_t*)0x7fff001fed09 = t657;
    *(uint64_t*)0x7fff001fed08 = v3022;

    // 0x1807236c7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v3035;

    // 0x1807236d3: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3048;

    // 0x1807236e2: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t665;
    *(uint8_t*)0x7fff001fec8e = t666;
    *(uint8_t*)0x7fff001fec8d = t667;
    *(uint8_t*)0x7fff001fec8c = t668;
    *(uint8_t*)0x7fff001fec8b = t669;
    *(uint8_t*)0x7fff001fec8a = t670;
    *(uint8_t*)0x7fff001fec89 = t671;
    *(uint64_t*)0x7fff001fec88 = v3061;

    // 0x1807236f1: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t672;
    *(uint8_t*)0x7fff001fec86 = t673;
    *(uint8_t*)0x7fff001fec85 = t674;
    *(uint8_t*)0x7fff001fec84 = t675;
    *(uint8_t*)0x7fff001fec83 = t676;
    *(uint8_t*)0x7fff001fec82 = t677;
    *(uint8_t*)0x7fff001fec81 = t678;
    *(uint64_t*)0x7fff001fec80 = v3074;

    // 0x180723700: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t679;
    *(uint8_t*)0x7fff001fed5e = t680;
    *(uint8_t*)0x7fff001fed5d = t681;
    *(uint8_t*)0x7fff001fed5c = t682;
    *(uint8_t*)0x7fff001fed5b = t683;
    *(uint8_t*)0x7fff001fed5a = t684;
    *(uint8_t*)0x7fff001fed59 = t685;
    *(uint64_t*)0x7fff001fed58 = v3087;

    // 0x180723717: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t686;
    *(uint8_t*)0x7fff001fecfe = t687;
    *(uint8_t*)0x7fff001fecfd = t688;
    *(uint8_t*)0x7fff001fecfc = t689;
    *(uint8_t*)0x7fff001fecfb = t690;
    *(uint8_t*)0x7fff001fecfa = t691;
    *(uint8_t*)0x7fff001fecf9 = t692;
    *(uint64_t*)0x7fff001fecf8 = v3102;

    // 0x180723726: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3115;

    // 0x180723735: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3128;

    // 0x180723744: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3141;

    // 0x18072374b: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x18072375e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb4c4045423c3fc0a;

    // 0x1807237a6: mov qword ptr [rcx + r13], rdx
    *(uint64_t*)0x7fff001fec40 = v3240;

    // 0x1807237e5: mov qword ptr [rcx + r13], rdx
    *(uint64_t*)0x7fff001fec40 = v3301;

    // 0x180723806: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2895;

    // 0x180723855: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3100;

    // 0x180723883: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fec40 = v3469;

    // 0x1807238b8: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3203;

    // 0x1807238ed: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t693;
    *(uint8_t*)0x7fff001fee0e = t694;
    *(uint8_t*)0x7fff001fee0d = t695;
    *(uint8_t*)0x7fff001fee0c = t696;
    *(uint8_t*)0x7fff001fee0b = t697;
    *(uint8_t*)0x7fff001fee0a = t698;
    *(uint8_t*)0x7fff001fee09 = t699;
    *(uint64_t*)0x7fff001fee08 = v3592;

    // 0x180723924: cmp rdi, r8
    *(bytes<0>*)<sym> = t700;

    // 0x180723927: adc ecx, eax
    *(bytes<0>*)<sym> = t701;

    // 0x18072392c: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t702;
    *(uint8_t*)0x7fff001fee16 = t703;
    *(uint8_t*)0x7fff001fee15 = t704;
    *(uint8_t*)0x7fff001fee14 = t705;
    *(uint8_t*)0x7fff001fee13 = t706;
    *(uint8_t*)0x7fff001fee12 = t707;
    *(uint8_t*)0x7fff001fee11 = t708;
    *(uint64_t*)0x7fff001fee10 = v3697;

    // 0x180723930: cmp rdi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x180723936: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t709;
    *(uint8_t*)0x7fff001fedfe = t710;
    *(uint8_t*)0x7fff001fedfd = t711;
    *(uint8_t*)0x7fff001fedfc = t712;
    *(uint8_t*)0x7fff001fedfb = t713;
    *(uint8_t*)0x7fff001fedfa = t714;
    *(uint8_t*)0x7fff001fedf9 = t715;
    *(uint64_t*)0x7fff001fedf8 = v3723;

    // 0x18072396b: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t716;
    *(uint8_t*)0x7fff001fec9e = t717;
    *(uint8_t*)0x7fff001fec9d = t718;
    *(uint8_t*)0x7fff001fec9c = t719;
    *(uint8_t*)0x7fff001fec9b = t720;
    *(uint8_t*)0x7fff001fec9a = t721;
    *(uint8_t*)0x7fff001fec99 = t722;
    *(uint64_t*)0x7fff001fec98 = v3751;

    // 0x180723972: mov qword ptr [rdx + r10], rsi
    *(uint8_t*)0x7fff001fec47 = t723;
    *(uint8_t*)0x7fff001fec46 = t724;
    *(uint8_t*)0x7fff001fec45 = t725;
    *(uint8_t*)0x7fff001fec44 = t726;
    *(uint8_t*)0x7fff001fec43 = t727;
    *(uint8_t*)0x7fff001fec42 = t728;
    *(uint8_t*)0x7fff001fec41 = t729;
    *(uint64_t*)0x7fff001fec40 = v3789;

    // 0x1807239bc: cmp rsi, rdx
    *(bytes<0>*)<sym> = t730;

    // 0x1807239bf: adc eax, 0
    *(bytes<0>*)<sym> = t731;

    // 0x180723a64: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3190;

    // 0x180723a6b: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4071;

    // 0x180723ad5: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x42;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0xde;
    *(uint8_t*)0x7fff001fede4 = 0x3;
    *(uint8_t*)0x7fff001fede3 = 0x6d;
    *(uint8_t*)0x7fff001fede2 = 0x66;
    *(uint8_t*)0x7fff001fede1 = 0x32;
    *(uint64_t*)0x7fff001fede0 = v3201;

    // 0x180723ae3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xfc;
    *(uint64_t*)0x7fff001fedb0 = v4219;

    // 0x180723aea: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x180723b20: imul eax, edi
    *(bytes<0>*)<sym> = t732;

    // 0x180723b23: add ecx, eax
    *(bytes<0>*)<sym> = t733;

    // 0x180723b2f: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t734;
    *(uint8_t*)0x7fff001fedae = t735;
    *(uint8_t*)0x7fff001fedad = t736;
    *(uint8_t*)0x7fff001fedac = t737;
    *(uint8_t*)0x7fff001fedab = t738;
    *(uint8_t*)0x7fff001fedaa = t739;
    *(uint8_t*)0x7fff001feda9 = t740;
    *(uint64_t*)0x7fff001feda8 = v4193;

    // 0x180723b3c: mov edi, r8d
    *(bytes<0>*)<sym> = t741;

    // 0x180723b3f: shl edi, 0xc
    *(bytes<0>*)<sym> = t742;

    // 0x180723b42: sub edi, r8d
    *(bytes<0>*)<sym> = t743;

    // 0x180723b58: add r12d, edi
    *(bytes<0>*)<sym> = t744;

    // 0x180723b5e: adc r12d, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x180723b7c: shl ecx, 0x19
    *(bytes<0>*)<sym> = t746;

    // 0x180723b86: or r8d, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x180723b9e: mov ecx, esi
    *(bytes<0>*)<sym> = t748;

    // 0x180723bb9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t749;
    *(uint8_t*)0x7fff001fedc6 = t750;
    *(uint8_t*)0x7fff001fedc5 = t751;
    *(uint8_t*)0x7fff001fedc4 = t752;
    *(uint8_t*)0x7fff001fedc3 = t753;
    *(uint8_t*)0x7fff001fedc2 = t754;
    *(uint8_t*)0x7fff001fedc1 = t755;
    *(uint64_t*)0x7fff001fedc0 = v4507;

    // 0x180723bca: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t756;
    *(uint8_t*)0x7fff001fedbe = t757;
    *(uint8_t*)0x7fff001fedbd = t758;
    *(uint8_t*)0x7fff001fedbc = t759;
    *(uint8_t*)0x7fff001fedbb = t760;
    *(uint8_t*)0x7fff001fedba = t761;
    *(uint8_t*)0x7fff001fedb9 = t762;
    *(uint64_t*)0x7fff001fedb8 = v4539;

    // 0x180723bce: cmp rdx, 1
    *(bytes<0>*)<sym> = t763;

    // 0x180723bd2: mov ebx, r10d
    *(bytes<0>*)<sym> = t764;

    // 0x180723bd5: adc ebx, -1
    *(bytes<0>*)<sym> = t765;

    // 0x180723bd8: sub ebx, r8d
    *(bytes<0>*)<sym> = t766;

    // 0x180723bde: cmp rcx, rsi
    *(bytes<0>*)<sym> = t767;

    // 0x180723be1: adc ebx, 0
    *(bytes<0>*)<sym> = t768;

    // 0x180723c59: cmp rax, rcx
    *(bytes<0>*)<sym> = t769;

    // 0x180723c60: mov dword ptr [rbp - 0xe4], r14d
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t770;
    *(uint32_t*)0x7fff001fed4c = t771;

    // 0x180723c74: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t772;
    *(uint8_t*)0x7fff001fed36 = t773;
    *(uint8_t*)0x7fff001fed35 = t774;
    *(uint8_t*)0x7fff001fed34 = t775;
    *(uint8_t*)0x7fff001fed33 = t776;
    *(uint8_t*)0x7fff001fed32 = t777;
    *(uint8_t*)0x7fff001fed31 = t778;
    *(uint64_t*)0x7fff001fed30 = v4617;

    // 0x180723c9d: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t779;
    *(uint8_t*)0x7fff001fed7e = t780;
    *(uint8_t*)0x7fff001fed7d = t781;
    *(uint8_t*)0x7fff001fed7c = t782;
    *(uint8_t*)0x7fff001fed7b = t783;
    *(uint8_t*)0x7fff001fed7a = t784;
    *(uint8_t*)0x7fff001fed79 = t785;
    *(uint64_t*)0x7fff001fed78 = v4713;

    // 0x180723cb0: cmp rsi, rax
    *(bytes<0>*)<sym> = t786;

    // 0x180723cb6: mov eax, ecx
    *(bytes<0>*)<sym> = t787;

    // 0x180723cb8: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t788;
    *(uint32_t*)0x7fff001fed50 = t787;

    // 0x180723ce9: and edx, r14d
    *(bytes<0>*)<sym> = t789;

    // 0x180723cfb: cmp rsi, rax
    *(bytes<0>*)<sym> = t790;

    // 0x180723d01: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t791;
    *(uint32_t*)0x7fff001fed54 = t792;

    // 0x180723d1b: and edx, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x180723d69: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t794;
    *(uint8_t*)0x7fff001fedde = t795;
    *(uint8_t*)0x7fff001feddd = t796;
    *(uint8_t*)0x7fff001feddc = t797;
    *(uint8_t*)0x7fff001feddb = t798;
    *(uint8_t*)0x7fff001fedda = t799;
    *(uint8_t*)0x7fff001fedd9 = t800;
    *(uint64_t*)0x7fff001fedd8 = v4996;

    // 0x180723dda: shl r12d, 0x1a
    *(bytes<0>*)<sym> = t801;

    // 0x180723de2: or r15d, r12d
    *(bytes<0>*)<sym> = t802;

    // 0x180723de9: and edi, r15d
    *(bytes<0>*)<sym> = t803;

    // 0x180723df7: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5235;

    // 0x180723e02: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5250;

    // 0x180723e0d: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t804;
    *(uint8_t*)0x7fff001fed76 = t805;
    *(uint8_t*)0x7fff001fed75 = t806;
    *(uint8_t*)0x7fff001fed74 = t807;
    *(uint8_t*)0x7fff001fed73 = t808;
    *(uint8_t*)0x7fff001fed72 = t809;
    *(uint8_t*)0x7fff001fed71 = t810;
    *(uint64_t*)0x7fff001fed70 = v5265;

    // 0x180723e18: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v5283;

    // 0x180723e2c: cmp rdx, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t811;

    // 0x180723e30: adc r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t812;

    // 0x180723e37: cmp rdx, rcx
    *(bytes<0>*)<sym> = t813;

    // 0x180723e3a: sbb r8d, edi
    *(bytes<0>*)<sym> = t814;

    // 0x180723e74: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t815;
    *(uint8_t*)0x7fff001fed8e = t816;
    *(uint8_t*)0x7fff001fed8d = t817;
    *(uint8_t*)0x7fff001fed8c = t818;
    *(uint8_t*)0x7fff001fed8b = t819;
    *(uint8_t*)0x7fff001fed8a = t820;
    *(uint8_t*)0x7fff001fed89 = t821;
    *(uint64_t*)0x7fff001fed88 = v5390;

    // 0x180723f55: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t822;
    *(uint8_t*)0x7fff001fec96 = t823;
    *(uint8_t*)0x7fff001fec95 = t824;
    *(uint8_t*)0x7fff001fec94 = t825;
    *(uint8_t*)0x7fff001fec93 = t826;
    *(uint8_t*)0x7fff001fec92 = t827;
    *(uint8_t*)0x7fff001fec91 = t828;
    *(uint64_t*)0x7fff001fec90 = v5649;

    // 0x180723fab: cmp r9, rax
    *(bytes<0>*)<sym> = t829;

    // 0x180723fb6: and eax, esi
    *(bytes<0>*)<sym> = t830;

    // 0x180723fb8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t831;
    *(uint8_t*)0x7fff001fedc6 = t832;
    *(uint8_t*)0x7fff001fedc5 = t833;
    *(uint8_t*)0x7fff001fedc4 = t834;
    *(uint8_t*)0x7fff001fedc3 = t835;
    *(uint8_t*)0x7fff001fedc2 = t836;
    *(uint8_t*)0x7fff001fedc1 = t837;
    *(uint64_t*)0x7fff001fedc0 = v5766;

    // 0x180723fd3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5794;

    // 0x180723ff4: mov r8d, ebx
    *(bytes<0>*)<sym> = t838;

    // 0x180724027: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t839;
    *(uint8_t*)0x7fff001fecee = t840;
    *(uint8_t*)0x7fff001feced = t841;
    *(uint8_t*)0x7fff001fecec = t842;
    *(uint8_t*)0x7fff001feceb = t843;
    *(uint8_t*)0x7fff001fecea = t844;
    *(uint8_t*)0x7fff001fece9 = t845;
    *(uint64_t*)0x7fff001fece8 = v5887;

    // 0x180724038: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5876;

    // 0x180724071: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5980;

    // 0x180724087: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6009;

    // 0x180724094: cmp dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072409b: cmp cl, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1807240b2: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807240c2: cmp dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807240cd: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1807240eb: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5946;

    // 0x18072411d: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6276;

    // 0x18072412f: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6305;

    // 0x18072413d: cmp rdi, rax
    *(bytes<0>*)<sym> = v6267;

    // 0x180724146: cmp rdi, rcx
    *(bytes<0>*)<sym> = v6267;

    // 0x180724157: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x8c;

    // 0x18072415e: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5861;

    // 0x180724197: cmp rsi, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t846;

    // 0x18072419f: adc r13d, 0
    *(bytes<0>*)<sym> = t847;

    // 0x1807241a3: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1807241a7: adc r13d, -1
    *(bytes<0>*)<sym> = t848;

    // 0x180724210: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t849;
    *(uint8_t*)0x7fff001feca6 = t850;
    *(uint8_t*)0x7fff001feca5 = t851;
    *(uint8_t*)0x7fff001feca4 = t852;
    *(uint8_t*)0x7fff001feca3 = t853;
    *(uint8_t*)0x7fff001feca2 = t854;
    *(uint8_t*)0x7fff001feca1 = t855;
    *(uint64_t*)0x7fff001feca0 = v6661;

    // 0x180724272: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t856;
    *(uint8_t*)0x7fff001fedbe = t857;
    *(uint8_t*)0x7fff001fedbd = t858;
    *(uint8_t*)0x7fff001fedbc = t859;
    *(uint8_t*)0x7fff001fedbb = t860;
    *(uint8_t*)0x7fff001fedba = t861;
    *(uint8_t*)0x7fff001fedb9 = t862;
    *(uint64_t*)0x7fff001fedb8 = v6756;

    // 0x180724288: cmp r8, rdi
    *(bytes<0>*)<sym> = t863;

    // 0x18072428e: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t864;
    *(uint8_t*)0x7fff001fee2d = t864;

    // 0x1807242a1: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t865;
    *(uint8_t*)0x7fff001fedfe = t866;
    *(uint8_t*)0x7fff001fedfd = t867;
    *(uint8_t*)0x7fff001fedfc = t868;
    *(uint8_t*)0x7fff001fedfb = t869;
    *(uint8_t*)0x7fff001fedfa = t870;
    *(uint8_t*)0x7fff001fedf9 = t871;
    *(uint64_t*)0x7fff001fedf8 = v6552;

    // 0x1807242d3: cmp r10, rcx
    *(bytes<0>*)<sym> = t872;

    // 0x1807242da: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t873;
    *(uint8_t*)0x7fff001fee2e = t873;

    // 0x180724317: cmp rbx, rax
    *(bytes<0>*)<sym> = t874;

    // 0x180724322: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t875;
    *(uint8_t*)0x7fff001fee2f = t875;

    // 0x180724326: and eax, edi
    *(bytes<0>*)<sym> = t876;

    // 0x18072432d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6991;

    // 0x1807243a7: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t877;
    *(uint8_t*)0x7fff001fecde = t878;
    *(uint8_t*)0x7fff001fecdd = t879;
    *(uint8_t*)0x7fff001fecdc = t880;
    *(uint8_t*)0x7fff001fecdb = t881;
    *(uint8_t*)0x7fff001fecda = t882;
    *(uint8_t*)0x7fff001fecd9 = t883;
    *(uint64_t*)0x7fff001fecd8 = v7130;

    // 0x1807243f1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t884;
    *(uint8_t*)0x7fff001fece6 = t885;
    *(uint8_t*)0x7fff001fece5 = t886;
    *(uint8_t*)0x7fff001fece4 = t887;
    *(uint8_t*)0x7fff001fece3 = t888;
    *(uint8_t*)0x7fff001fece2 = t889;
    *(uint8_t*)0x7fff001fece1 = t890;
    *(uint64_t*)0x7fff001fece0 = v7212;

    // 0x180724439: mov dword ptr [rdi + rsi], ecx
    *(uint8_t*)0x7fff001fec43 = t891;
    *(uint8_t*)0x7fff001fec42 = t892;
    *(uint8_t*)0x7fff001fec41 = t893;
    *(uint32_t*)0x7fff001fec40 = t894;

    // 0x180724491: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001fec47 = t895;
    *(uint8_t*)0x7fff001fec46 = t896;
    *(uint8_t*)0x7fff001fec45 = t897;
    *(uint8_t*)0x7fff001fec44 = t898;
    *(uint8_t*)0x7fff001fec43 = t899;
    *(uint8_t*)0x7fff001fec42 = t900;
    *(uint8_t*)0x7fff001fec41 = t901;
    *(uint64_t*)0x7fff001fec40 = v7366;

    // 0x1807244a3: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001fec47 = t902;
    *(uint8_t*)0x7fff001fec46 = t903;
    *(uint8_t*)0x7fff001fec45 = t904;
    *(uint8_t*)0x7fff001fec44 = t905;
    *(uint8_t*)0x7fff001fec43 = t906;
    *(uint8_t*)0x7fff001fec42 = t907;
    *(uint8_t*)0x7fff001fec41 = t908;
    *(uint64_t*)0x7fff001fec40 = v7381;

    // 0x1807244b1: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t909;
    *(uint8_t*)0x7fff001fed6e = t910;
    *(uint8_t*)0x7fff001fed6d = t911;
    *(uint8_t*)0x7fff001fed6c = t912;
    *(uint8_t*)0x7fff001fed6b = t913;
    *(uint8_t*)0x7fff001fed6a = t914;
    *(uint8_t*)0x7fff001fed69 = t915;
    *(uint64_t*)0x7fff001fed68 = v7405;

    // 0x1807245c1: movzx eax, al
    *(bytes<0>*)<sym> = t916;
    *(bytes<0>*)<sym> = t917;

    // 0x1807245ca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7732;

    // 0x180724602: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7789;

    // 0x18072463f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t918;
    *(uint8_t*)0x7fff001fed76 = t919;
    *(uint8_t*)0x7fff001fed75 = t920;
    *(uint8_t*)0x7fff001fed74 = t921;
    *(uint8_t*)0x7fff001fed73 = t922;
    *(uint8_t*)0x7fff001fed72 = t923;
    *(uint8_t*)0x7fff001fed71 = t924;
    *(uint64_t*)0x7fff001fed70 = v7873;

    // 0x180724696: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t925;
    *(uint8_t*)0x7fff001fed7e = t926;
    *(uint8_t*)0x7fff001fed7d = t927;
    *(uint8_t*)0x7fff001fed7c = t928;
    *(uint8_t*)0x7fff001fed7b = t929;
    *(uint8_t*)0x7fff001fed7a = t930;
    *(uint8_t*)0x7fff001fed79 = t931;
    *(uint64_t*)0x7fff001fed78 = v7984;

    // 0x1807246a4: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8002;

    // 0x1807246df: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8086;

    // 0x18072470c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8137;

    // 0x180724732: mov ebx, r9d
    *(bytes<0>*)<sym> = t932;

    // 0x18072474b: movzx r10d, r8b
    *(bytes<0>*)<sym> = t933;
    *(bytes<0>*)<sym> = t934;

    // 0x180724752: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t935;
    *(uint8_t*)0x7fff001fedce = t936;
    *(uint8_t*)0x7fff001fedcd = t937;
    *(uint8_t*)0x7fff001fedcc = t938;
    *(uint8_t*)0x7fff001fedcb = t939;
    *(uint8_t*)0x7fff001fedca = t940;
    *(uint8_t*)0x7fff001fedc9 = t941;
    *(uint64_t*)0x7fff001fedc8 = v8239;

    // 0x1807247c0: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xe;
    *(uint8_t*)0x7fff001fed96 = 0x68;
    *(uint8_t*)0x7fff001fed95 = 0xf;
    *(uint8_t*)0x7fff001fed94 = 0x85;
    *(uint8_t*)0x7fff001fed93 = 0x3e;
    *(uint8_t*)0x7fff001fed92 = 0xd8;
    *(uint8_t*)0x7fff001fed91 = 0xbc;
    *(uint64_t*)0x7fff001fed90 = v8345;

    // 0x1807247d8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8381;

    // 0x180724830: xor ebx, edx
    *(bytes<0>*)<sym> = t942;

    // 0x180724857: imul esi, ebx
    *(bytes<0>*)<sym> = t943;

    // 0x18072485a: xor edx, r14d
    *(bytes<0>*)<sym> = t944;

    // 0x18072485d: imul r8d, edx
    *(bytes<0>*)<sym> = t945;

    // 0x180724861: xor r8d, esi
    *(bytes<0>*)<sym> = t946;

    // 0x180724874: lea ebx, [rcx + rdx]
    *(bytes<0>*)<sym> = t947;

    // 0x180724886: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t948;
    *(uint8_t*)0x7fff001fedf6 = t949;
    *(uint8_t*)0x7fff001fedf5 = t950;
    *(uint8_t*)0x7fff001fedf4 = t951;
    *(uint8_t*)0x7fff001fedf3 = t952;
    *(uint8_t*)0x7fff001fedf2 = t953;
    *(uint8_t*)0x7fff001fedf1 = t954;
    *(uint64_t*)0x7fff001fedf0 = v8601;

    // 0x18072488a: mov r13d, ecx
    *(bytes<0>*)<sym> = t947;

    // 0x180724898: mov r15d, ecx
    *(bytes<0>*)<sym> = t955;

    // 0x1807248a6: lea esi, [rcx + rdi]
    *(bytes<0>*)<sym> = t955;

    // 0x1807248ac: cmp r13b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807248b6: cmp bl, r14b
    *(bytes<0>*)<sym> = t956;

    // 0x1807248c0: mov eax, esi
    *(bytes<0>*)<sym> = t957;

    // 0x1807248c8: mov edx, esi
    *(bytes<0>*)<sym> = t958;

    // 0x1807248d6: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807248e9: cmp dl, al
    *(bytes<0>*)<sym> = t959;

    // 0x1807248f3: test cl, 7
    *(bytes<0>*)<sym> = t960;

    // 0x18072492b: mov ecx, esi
    *(bytes<0>*)<sym> = t961;

    // 0x180724968: cmp rdx, rax
    *(bytes<0>*)<sym> = v8974;

    // 0x180724974: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8974;

    // 0x180724996: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t962;
    *(uint8_t*)0x7fff001fedfe = t963;
    *(uint8_t*)0x7fff001fedfd = t964;
    *(uint8_t*)0x7fff001fedfc = t965;
    *(uint8_t*)0x7fff001fedfb = t966;
    *(uint8_t*)0x7fff001fedfa = t967;
    *(uint8_t*)0x7fff001fedf9 = t968;
    *(uint64_t*)0x7fff001fedf8 = v9045;

    // 0x1807249a9: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t962;
    *(uint8_t*)0x7fff001fee46 = t963;
    *(uint8_t*)0x7fff001fee45 = t964;
    *(uint8_t*)0x7fff001fee44 = t965;
    *(uint8_t*)0x7fff001fee43 = t966;
    *(uint8_t*)0x7fff001fee42 = t967;
    *(uint8_t*)0x7fff001fee41 = t968;
    *(uint64_t*)0x7fff001fee40 = v9045;

    // 0x1807249ad: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t969;
    *(uint8_t*)0x7fff001fee4e = t970;
    *(uint8_t*)0x7fff001fee4d = t971;
    *(uint8_t*)0x7fff001fee4c = t972;
    *(uint8_t*)0x7fff001fee4b = t973;
    *(uint8_t*)0x7fff001fee4a = t974;
    *(uint8_t*)0x7fff001fee49 = t975;
    *(uint64_t*)0x7fff001fee48 = v8297;

    // 0x180724a28: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9235;

    // 0x180724a2f: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t976;
    *(uint8_t*)0x7fff001fee7e = t977;
    *(uint8_t*)0x7fff001fee7d = t978;
    *(uint8_t*)0x7fff001fee7c = t979;
    *(uint8_t*)0x7fff001fee7b = t980;
    *(uint8_t*)0x7fff001fee7a = t981;
    *(uint8_t*)0x7fff001fee79 = t982;
    *(uint64_t*)0x7fff001fee78 = v9265;

    // 0x180724a86: mov ecx, r8d
    *(bytes<0>*)<sym> = t983;

    // 0x180724af6: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t984;
    *(uint8_t*)0x7fff001feebe = t985;
    *(uint8_t*)0x7fff001feebd = t986;
    *(uint8_t*)0x7fff001feebc = t987;
    *(uint8_t*)0x7fff001feebb = t988;
    *(uint8_t*)0x7fff001feeba = t989;
    *(uint8_t*)0x7fff001feeb9 = t990;
    *(uint64_t*)0x7fff001feeb8 = v9512;

    // 0x180724b29: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t991;
    *(uint8_t*)0x7fff001fedee = t992;
    *(uint8_t*)0x7fff001feded = t993;
    *(uint8_t*)0x7fff001fedec = t994;
    *(uint8_t*)0x7fff001fedeb = t995;
    *(uint8_t*)0x7fff001fedea = t996;
    *(uint8_t*)0x7fff001fede9 = t997;
    *(uint64_t*)0x7fff001fede8 = v9569;

    // 0x180724c38: mov qword ptr [rax + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t998;
    *(uint8_t*)0x7fff001feec6 = t999;
    *(uint8_t*)0x7fff001feec5 = t1000;
    *(uint8_t*)0x7fff001feec4 = t1001;
    *(uint8_t*)0x7fff001feec3 = t1002;
    *(uint8_t*)0x7fff001feec2 = t1003;
    *(uint8_t*)0x7fff001feec1 = t1004;
    *(uint64_t*)0x7fff001feec0 = v9904;

    // 0x180724c5b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9948;

    // 0x180724c74: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9977;

    // 0x180724d27: mov qword ptr [rax + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10157;

    // 0x180724db3: mov qword ptr [rax + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t1005;
    *(uint8_t*)0x7fff001feee6 = t1006;
    *(uint8_t*)0x7fff001feee5 = t1007;
    *(uint8_t*)0x7fff001feee4 = t1008;
    *(uint8_t*)0x7fff001feee3 = t1009;
    *(uint8_t*)0x7fff001feee2 = t1010;
    *(uint8_t*)0x7fff001feee1 = t1011;
    *(uint64_t*)0x7fff001feee0 = v10318;

    // 0x180724e0b: mov qword ptr [rax + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t1012;
    *(uint8_t*)0x7fff001fef0e = t1013;
    *(uint8_t*)0x7fff001fef0d = t1014;
    *(uint8_t*)0x7fff001fef0c = t1015;
    *(uint8_t*)0x7fff001fef0b = t1016;
    *(uint8_t*)0x7fff001fef0a = t1017;
    *(uint8_t*)0x7fff001fef09 = t1018;
    *(uint64_t*)0x7fff001fef08 = v10391;

    // 0x180724e64: mov qword ptr [rax + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v10484;

    // 0x180724ed9: mov qword ptr [rax + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t1019;
    *(uint8_t*)0x7fff001fef66 = t1020;
    *(uint8_t*)0x7fff001fef65 = t1021;
    *(uint8_t*)0x7fff001fef64 = t1022;
    *(uint8_t*)0x7fff001fef63 = t1023;
    *(uint8_t*)0x7fff001fef62 = t1024;
    *(uint8_t*)0x7fff001fef61 = t1025;
    *(uint64_t*)0x7fff001fef60 = v10605;

    // 0x180724f4f: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t1026;
    *(uint8_t*)0x7fff001fef7e = t1027;
    *(uint8_t*)0x7fff001fef7d = t1028;
    *(uint8_t*)0x7fff001fef7c = t1029;
    *(uint8_t*)0x7fff001fef7b = t1030;
    *(uint8_t*)0x7fff001fef7a = t1031;
    *(uint8_t*)0x7fff001fef79 = t1032;
    *(uint64_t*)0x7fff001fef78 = v10738;

    // 0x180724fb0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10846;

    // 0x180725067: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1033;
    *(uint8_t*)0x7fff001fefbe = t1034;
    *(uint8_t*)0x7fff001fefbd = t1035;
    *(uint8_t*)0x7fff001fefbc = t1036;
    *(uint8_t*)0x7fff001fefbb = t1037;
    *(uint8_t*)0x7fff001fefba = t1038;
    *(uint8_t*)0x7fff001fefb9 = t1039;
    *(uint64_t*)0x7fff001fefb8 = v10988;

    // 0x18072506f: mov eax, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t792;

    // 0x180725084: mov esi, eax
    *(bytes<0>*)<sym> = t1040;

    // 0x180725098: movzx eax, al
    *(bytes<0>*)<sym> = t1041;
    *(bytes<0>*)<sym> = t1042;

    // 0x1807250e1: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v11177;

    // 0x1807250e9: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v11185;

    // 0x18072513f: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v11267;

    // 0x1807251fd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1043;
    *(uint8_t*)0x7fff001fefde = t1044;
    *(uint8_t*)0x7fff001fefdd = t1045;
    *(uint8_t*)0x7fff001fefdc = t1046;
    *(uint8_t*)0x7fff001fefdb = t1047;
    *(uint8_t*)0x7fff001fefda = t1048;
    *(uint8_t*)0x7fff001fefd9 = t1049;
    *(uint64_t*)0x7fff001fefd8 = v11492;

    // 0x18072522a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11535;

    // 0x18072523c: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v11554;

    // 0x180725258: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1050;
    *(uint8_t*)0x7fff001feff6 = t1051;
    *(uint8_t*)0x7fff001feff5 = t1052;
    *(uint8_t*)0x7fff001feff4 = t1053;
    *(uint8_t*)0x7fff001feff3 = t1054;
    *(uint8_t*)0x7fff001feff2 = t1055;
    *(uint8_t*)0x7fff001feff1 = t1056;
    *(uint64_t*)0x7fff001feff0 = v11577;

    // 0x1803c1b0d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1b12;

    // 0x1803c1b1a: call 0x18009c506
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x1803c1b1f;

    // 0x18009c506: push r15
    *(uint8_t*)0x7fff001feff7 = t1057;
    *(uint8_t*)0x7fff001feff6 = t1058;
    *(uint8_t*)0x7fff001feff5 = t1059;
    *(uint8_t*)0x7fff001feff4 = t1060;
    *(uint8_t*)0x7fff001feff3 = t1061;
    *(uint8_t*)0x7fff001feff2 = t1062;
    *(uint8_t*)0x7fff001feff1 = t1063;
    *(uint64_t*)0x7fff001feff0 = v11854;

    // 0x18009c508: push r14
    *(uint8_t*)0x7fff001fefef = t1064;
    *(uint8_t*)0x7fff001fefee = t1065;
    *(uint8_t*)0x7fff001fefed = t1066;
    *(uint8_t*)0x7fff001fefec = t1067;
    *(uint8_t*)0x7fff001fefeb = t1068;
    *(uint8_t*)0x7fff001fefea = t1069;
    *(uint8_t*)0x7fff001fefe9 = t1070;
    *(uint64_t*)0x7fff001fefe8 = v11858;

    // 0x18009c50a: push r13
    *(uint8_t*)0x7fff001fefe7 = t1071;
    *(uint8_t*)0x7fff001fefe6 = t1072;
    *(uint8_t*)0x7fff001fefe5 = t1073;
    *(uint8_t*)0x7fff001fefe4 = t1074;
    *(uint8_t*)0x7fff001fefe3 = t1075;
    *(uint8_t*)0x7fff001fefe2 = t1076;
    *(uint8_t*)0x7fff001fefe1 = t1077;
    *(uint64_t*)0x7fff001fefe0 = v11878;

    // 0x18009c50c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11868;

    // 0x18009c50e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1078;
    *(uint8_t*)0x7fff001fefd6 = t1079;
    *(uint8_t*)0x7fff001fefd5 = t1080;
    *(uint8_t*)0x7fff001fefd4 = t1081;
    *(uint8_t*)0x7fff001fefd3 = t1082;
    *(uint8_t*)0x7fff001fefd2 = t1083;
    *(uint8_t*)0x7fff001fefd1 = t1084;
    *(uint64_t*)0x7fff001fefd0 = v11874;

    // 0x18009c50f: push rdi
    *(uint8_t*)0x7fff001fefcf = t1085;
    *(uint8_t*)0x7fff001fefce = t1086;
    *(uint8_t*)0x7fff001fefcd = t1087;
    *(uint8_t*)0x7fff001fefcc = t1088;
    *(uint8_t*)0x7fff001fefcb = t1089;
    *(uint8_t*)0x7fff001fefca = t1090;
    *(uint8_t*)0x7fff001fefc9 = t1091;
    *(uint64_t*)0x7fff001fefc8 = v11832;

    // 0x18009c510: push rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint64_t*)0x7fff001fefc0 = v11866;

    // 0x18009c555: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18009c598: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x73085ae4c266da6e: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1092;
    *(uint8_t*)0x73085ae4c266da6e = t1092;

    // 0x73085ae4c266da70: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1093;
    *(uint8_t*)0x73085ae4c266da6e = t1093;

    // 0x73085ae4c266da72: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1094;
    *(uint8_t*)0x73085ae4c266da6e = t1094;

    // 0x73085ae4c266da74: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1095;
    *(uint8_t*)0x73085ae4c266da6e = t1095;

    // 0x73085ae4c266da76: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1096;
    *(uint8_t*)0x73085ae4c266da6e = t1096;

    // 0x73085ae4c266da78: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1097;
    *(uint8_t*)0x73085ae4c266da6e = t1097;

    // 0x73085ae4c266da7a: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1098;
    *(uint8_t*)0x73085ae4c266da6e = t1098;

    // 0x73085ae4c266da7c: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1099;
    *(uint8_t*)0x73085ae4c266da6e = t1099;

    // 0x73085ae4c266da7e: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1100;
    *(uint8_t*)0x73085ae4c266da6e = t1100;

    // 0x73085ae4c266da80: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1101;
    *(uint8_t*)0x73085ae4c266da6e = t1101;

    // 0x73085ae4c266da82: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1102;
    *(uint8_t*)0x73085ae4c266da6e = t1102;

    // 0x73085ae4c266da84: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1103;
    *(uint8_t*)0x73085ae4c266da6e = t1103;

    // 0x73085ae4c266da86: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1104;
    *(uint8_t*)0x73085ae4c266da6e = t1104;

    // 0x73085ae4c266da88: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1105;
    *(uint8_t*)0x73085ae4c266da6e = t1105;

    // 0x73085ae4c266da8a: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1106;
    *(uint8_t*)0x73085ae4c266da6e = t1106;

    // 0x73085ae4c266da8c: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1107;
    *(uint8_t*)0x73085ae4c266da6e = t1107;

    // 0x73085ae4c266da8e: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1108;
    *(uint8_t*)0x73085ae4c266da6e = t1108;

    // 0x73085ae4c266da90: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1109;
    *(uint8_t*)0x73085ae4c266da6e = t1109;

    // 0x73085ae4c266da92: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1110;
    *(uint8_t*)0x73085ae4c266da6e = t1110;

    // 0x73085ae4c266da94: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1111;
    *(uint8_t*)0x73085ae4c266da6e = t1111;

    // 0x73085ae4c266da96: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1112;
    *(uint8_t*)0x73085ae4c266da6e = t1112;

    // 0x73085ae4c266da98: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1113;
    *(uint8_t*)0x73085ae4c266da6e = t1113;

    // 0x73085ae4c266da9a: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1114;
    *(uint8_t*)0x73085ae4c266da6e = t1114;

    // 0x73085ae4c266da9c: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1115;
    *(uint8_t*)0x73085ae4c266da6e = t1115;

    // 0x73085ae4c266da9e: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1116;
    *(uint8_t*)0x73085ae4c266da6e = t1116;

    // 0x73085ae4c266daa0: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1117;
    *(uint8_t*)0x73085ae4c266da6e = t1117;

    // 0x73085ae4c266daa2: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1118;
    *(uint8_t*)0x73085ae4c266da6e = t1118;

    // 0x73085ae4c266daa4: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1119;
    *(uint8_t*)0x73085ae4c266da6e = t1119;

    // 0x73085ae4c266daa6: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1120;
    *(uint8_t*)0x73085ae4c266da6e = t1120;

    // 0x73085ae4c266daa8: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1121;
    *(uint8_t*)0x73085ae4c266da6e = t1121;

    // 0x73085ae4c266daaa: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1122;
    *(uint8_t*)0x73085ae4c266da6e = t1122;

    // 0x73085ae4c266daac: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1123;
    *(uint8_t*)0x73085ae4c266da6e = t1123;

    // 0x73085ae4c266daae: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1124;
    *(uint8_t*)0x73085ae4c266da6e = t1124;

    // 0x73085ae4c266dab0: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1125;
    *(uint8_t*)0x73085ae4c266da6e = t1125;

    // 0x73085ae4c266dab2: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1126;
    *(uint8_t*)0x73085ae4c266da6e = t1126;

    // 0x73085ae4c266dab4: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1127;
    *(uint8_t*)0x73085ae4c266da6e = t1127;

    // 0x73085ae4c266dab6: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1128;
    *(uint8_t*)0x73085ae4c266da6e = t1128;

    // 0x73085ae4c266dab8: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1129;
    *(uint8_t*)0x73085ae4c266da6e = t1129;

    // 0x73085ae4c266daba: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1130;
    *(uint8_t*)0x73085ae4c266da6e = t1130;

    // 0x73085ae4c266dabc: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1131;
    *(uint8_t*)0x73085ae4c266da6e = t1131;

    // 0x73085ae4c266dabe: add byte ptr [rax], al
    *(uint8_t*)0x73085ae4c266da6e = t1132;
    *(uint8_t*)0x73085ae4c266da6e = t1132;
```
