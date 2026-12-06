# Devirtualized pseudocode — chain driver_1403cbeab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cbeab` |
| seed | `0xd64c04f2ae41f9f` |
| insns_emulated | `1755` |
| expected_insns | `1694` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14048d0b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1544 |
| raw mem_writes | 1922 |
| stmts after lifting | 3466 |
| constant-only writes before fold | 1641 |
| constant-only writes after fold  | 1641 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 1217 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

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
    t1 = zext<?>(v2848)
    t2 = zext<?>(v2851)
    t3 = zext<?>(v2859)
    t4 = zext<?>(v2862)
    t5 = (v2870 >> 0x1d)
    t6 = zext<?>(v2890)
    t7 = zext<?>(v2893)
    t8 = zext<?>(v2909)
    t9 = zext<?>(v2918)
   t10 = (v2910 << 0x1d)
   t11 = (v2863 | v2926)
   t12 = (v2940 >> 0x3a)
   t13 = concat(extract<63:8>(v2942), (extract<7:0>(v2942) + zext<?>(v2951)))
   t14 = zext<?>(v2966)
   t15 = (v2967 << 0x3a)
   t16 = (v2976 & v2933)
   t17 = (v2978 | v2969)
   t18 = (v3003 - v2985)
   t19 = (v2985 - v2992)
   t20 = (v3688 ^ v3686)
   t21 = (v3690 * v3686)
   t22 = (v3701 >> 0x3c)
   t23 = (v3710 >> 0x20)
   t24 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t25 = (v3728 ^ v3726)
   t26 = (v3730 * v3726)
   t27 = (v3741 >> 0x3c)
   t28 = (v3750 >> 0x20)
   t29 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t30 = (v3719 ^ v3697)
   t31 = (v3766 * v3686)
   t32 = (v3759 ^ v3737)
   t33 = (v3777 * v3726)
   t34 = (v3784 ^ v3773)
   t35 = (v3795 ^ v3788)
   t36 = (v3806 ^ v3804)
   t37 = (v3808 * v3804)
   t38 = (v3819 >> 0x3c)
   t39 = (v3828 >> 0x20)
   t40 = (v3830 >> (zext<64>(extract<7:0>(v3821)) & 0x3f))
   t41 = (v3837 ^ v3815)
   t42 = (v3844 * v3804)
   t43 = (v3851 ^ v3773)
   t44 = (v3862 ^ v3855)
   t45 = (v3873 ^ v3871)
   t46 = (v3886 * v3871)
   t47 = (v3897 >> 0x3c)
   t48 = (v3906 >> 0x20)
   t49 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t50 = (v3864 | v3797)
   t51 = (v3915 ^ v3893)
   t52 = (v3929 * v3871)
   t53 = (v3936 ^ v3773)
   t54 = (v3947 ^ v3940)
   t55 = (v3949 | v3922)
   t56 = concat(0x0, ((v4004 == 1) ? 0x1 : 0x0))
   t57 = (v4012 ^ v4010)
   t58 = (v4014 * v4010)
   t59 = (v4025 >> 0x3c)
   t60 = (v4034 >> 0x20)
   t61 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t62 = zext<?>(v4052)
   t63 = (v4043 ^ v4021)
   t64 = (v4071 * v4010)
   t65 = (v4078 ^ v3773)
   t66 = (v4108 - v4100)
   t67 = (v4118 + v4110)
   t68 = (v4120 * v4053)
   t69 = concat(extract<63:8>(v3552), 0x1)
   t70 = (v4128 + v4100)
   t71 = (v4352 - v4144)
   t72 = (v4567 - v4144)
   t73 = (v4569 - v4375)
   t74 = (v4589 ^ v4585)
   t75 = (v4591 * v4585)
   t76 = (v4602 >> 0x3c)
   t77 = (v4611 >> 0x20)
   t78 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t79 = (v4627 + v4577)
   t80 = (v4620 ^ v4598)
   t81 = (v4637 * v4585)
   t82 = (v4650 ^ v4648)
   t83 = (v4652 * v4648)
   t84 = (v4663 >> 0x3c)
   t85 = (v4672 >> 0x20)
   t86 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t87 = (v4681 ^ v4659)
   t88 = (v4688 * v4648)
   t89 = (v4644 ^ v4695)
   t90 = (v4708 ^ v4706)
   t91 = (v4710 * v4706)
   t92 = (v4721 >> 0x3c)
   t93 = (v4730 >> 0x20)
   t94 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t95 = (v4746 ^ v4699)
   t96 = (v4739 ^ v4717)
   t97 = (v4755 * v4706)
   t98 = (v4762 ^ v4695)
   t99 = (v4773 ^ v4766)
  t100 = (v4775 | v4748)
  t101 = (v4587 ^ v4789)
  t102 = (v4791 * v4789)
  t103 = (v4802 >> 0x3c)
  t104 = (v4811 >> 0x20)
  t105 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
  t106 = (v4820 ^ v4798)
  t107 = (v4827 * v4789)
  t108 = (v4834 ^ v4695)
  t109 = (v4845 ^ v4838)
  t110 = (v4144 + v4375)
  t111 = (v4890 - v4882)
  t112 = (v4847 | v4782)
  t113 = concat(0x0, ((v4918 == 0) ? 0x1 : 0x0))
  t114 = (v4350 - v4931)
  t115 = (v4144 + v3526)
  t116 = (v4947 + v4375)
  t117 = (v4979 + v4971)
  t118 = (v5036 - v5029)
  t119 = (v5046 + v5038)
  t120 = (v5058 + v5135)
  t121 = (v5208 - v3580)
  t122 = (v5218 | v4053)
  t123 = (v5240 * v5220)
  t124 = (v5248 + v5252)
  t125 = (v5279 * v5275)
  t126 = (v5281 - v5273)
  t127 = (v5248 - v5256)
  t128 = (v5309 + v5301)
  t129 = (v5332 | v5220)
  t130 = (v5348 * v5210)
  t131 = (v5355 + v3580)
  t132 = (v5275 * v5380)
  t133 = (v5382 + v5273)
  t134 = (v5468 - v5460)
  t135 = (v5480 + v5470)
  t136 = (v5496 + v5490)
  t137 = (v5648 + v4082)
  t138 = (v5650 * v4053)
  t139 = (v5672 + v5658)
  t140 = (v5699 * v5220)
  t141 = (v5705 + v5713)
  t142 = (v5701 + v5456)
  t143 = (v5727 + v5256)
  t144 = (v5759 + v5751)
  t145 = (v5761 + v5006)
  t146 = (v6773 ^ v6769)
  t147 = (v6775 * v6769)
  t148 = (v6786 >> 0x3c)
  t149 = (v6795 >> 0x20)
  t150 = (v6797 >> (zext<64>(extract<7:0>(v6788)) & 0x3f))
  t151 = (v6804 ^ v6782)
  t152 = (v6822 * v6769)
  t153 = (v6835 ^ v6833)
  t154 = (v6837 * v6833)
  t155 = (v6848 >> 0x3c)
  t156 = (v6857 >> 0x20)
  t157 = (v6859 >> (zext<64>(extract<7:0>(v6850)) & 0x3f))
  t158 = (v6866 ^ v6844)
  t159 = (v6873 * v6833)
  t160 = (v6829 ^ v6880)
  t161 = (v6893 ^ v6891)
  t162 = (v6895 * v6891)
  t163 = (v6906 >> 0x3c)
  t164 = (v6915 >> 0x20)
  t165 = (v6917 >> (zext<64>(extract<7:0>(v6908)) & 0x3f))
  t166 = (v6931 ^ v6884)
  t167 = (v6924 ^ v6902)
  t168 = (v6940 * v6891)
  t169 = (v6947 ^ v6880)
  t170 = (v6958 ^ v6951)
  t171 = (v6960 | v6933)
  t172 = concat(extract<63:8>(v6951), ((v7003 == 1) ? 0x1 : 0x0))
  t173 = (v7009 ^ v7007)
  t174 = (v7011 * v7007)
  t175 = (v7022 >> 0x3c)
  t176 = (v7031 >> 0x20)
  t177 = (v7033 >> (zext<64>(extract<7:0>(v7024)) & 0x3f))
  t178 = (v7040 ^ v7018)
  t179 = (v7077 * v7007)
  t180 = (v7084 ^ v6880)
  t181 = concat(0x0, ((v7117 == 1) ? 0x1 : 0x0))
  t182 = (v7132 ^ v7130)
  t183 = (v7134 * v7130)
  t184 = (v7145 >> 0x3c)
  t185 = (v7154 >> 0x20)
  t186 = (v7156 >> (zext<64>(extract<7:0>(v7147)) & 0x3f))
  t187 = (v7163 ^ v7141)
  t188 = (v7170 * v7130)
  t189 = (v7177 ^ v6880)
  t190 = (v7206 + v7198)
  t191 = (v7228 + v7220)
  t192 = (v7270 - v7272)
  t193 = (v7298 + v7272)
  t194 = zext<?>(v7336)
  t195 = (v7341 - v7337)
  t196 = (v7343 + v7351)
  t197 = (v7181 + v7216)
  t198 = (v7461 - v7252)
  t199 = (v7477 + v7469)
  t200 = (v7524 + v7218)
  t201 = (v7595 + v7242)
  t202 = zext<?>(v7709)
  t203 = zext<?>(v7770)
  t204 = zext<?>(v7861)
  t205 = zext<?>(v7922)
  t206 = zext<?>(v7953)
  t207 = zext<?>(v7984)
  t208 = zext<?>(v8165)
  t209 = zext<?>(v8256)
  t210 = zext<?>(v8317)
  t211 = zext<?>(v8408)
  t212 = (v8461 + v8459)
  t213 = (v8482 + v8459)
  t214 = (v8463 + 0x140003dc3)
  t215 = (v8511 + v8503)
  t216 = concat(v7965, v7966, v7967, v7968, v7969, v7970, v7971, v7972)
  t217 = concat(0x0, (((~(v8578) & ~(v8582)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8588)
  t219 = zext<?>(v8591)
  t220 = zext<?>(v8599)
  t221 = zext<?>(v8602)
  t222 = (v8610 >> 0x1d)
  t223 = zext<?>(v8630)
  t224 = zext<?>(v8633)
  t225 = zext<?>(v8649)
  t226 = zext<?>(v8658)
  t227 = (v8650 << 0x1d)
  t228 = (v8603 | v8666)
  t229 = (v8680 >> 0x3a)
  t230 = concat(extract<63:8>(v8682), (extract<7:0>(v8682) + zext<?>(v8691)))
  t231 = zext<?>(v8706)
  t232 = (v8707 << 0x3a)
  t233 = (v8716 & v8673)
  t234 = (v8718 | v8709)
  t235 = zext<?>(v8734)
  t236 = zext<?>(v8737)
  t237 = (v8745 - v8725)
  t238 = (v8725 - v8732)
  t239 = (v8747 * v8738)
  t240 = (v8763 + v8755)
  t241 = (v8788 ^ v8551)
  t242 = (v8801 + v8547)
  t243 = -(v8808)
  t244 = (v8810 + v8535)
  t245 = (v8818 + 0xffffffffffffff48)
  t246 = (v8828 + v8820)
  t247 = (v8830 * v8767)
  t248 = (v8846 + v8801)
  t249 = (v8862 + v8854)
  t250 = (v8864 + v8842)
  t251 = (v8838 ^ v8880)
  t252 = (v8882 * v8880)
  t253 = (v8893 >> 0x3c)
  t254 = (v8902 >> 0x20)
  t255 = (v8904 >> (zext<64>(extract<7:0>(v8895)) & 0x3f))
  t256 = (v8918 ^ v8551)
  t257 = (v8942 + v8920)
  t258 = (v8911 ^ v8889)
  t259 = (v8958 * v8880)
  t260 = (v8969 ^ v8971)
  t261 = (v8973 * v8971)
  t262 = (v8984 >> 0x3c)
  t263 = (v8993 >> 0x20)
  t264 = (v8995 >> (zext<64>(extract<7:0>(v8986)) & 0x3f))
  t265 = (v9002 ^ v8980)
  t266 = (v9009 * v8971)
  t267 = (v8965 ^ v9016)
  t268 = (v9027 ^ v9029)
  t269 = (v9031 * v9029)
  t270 = (v9042 >> 0x3c)
  t271 = (v9051 >> 0x20)
  t272 = (v9053 >> (zext<64>(extract<7:0>(v9044)) & 0x3f))
  t273 = (v9067 + v9020)
  t274 = (v9060 ^ v9038)
  t275 = (v9077 * v9029)
  t276 = (v9084 ^ v9016)
  t277 = (v9095 ^ v9108)
  t278 = (v9110 * v9108)
  t279 = (v9121 >> 0x3c)
  t280 = (v9130 >> 0x20)
  t281 = (v9132 >> (zext<64>(extract<7:0>(v9123)) & 0x3f))
  t282 = (v9146 ^ v9088)
  t283 = (v9139 ^ v9117)
  t284 = (v9155 * v9108)
  t285 = (v9162 ^ v9016)
  t286 = (v9173 ^ v9166)
  t287 = (v8780 * v8584)
  t288 = (v8872 * v8584)
  t289 = (v9175 | v9148)
  t290 = concat(0x0, ((v9213 == 1) ? 0x1 : 0x0))
  t291 = (v9217 ^ v9219)
  t292 = (v9221 * v9219)
  t293 = (v9232 >> 0x3c)
  t294 = (v9241 >> 0x20)
  t295 = (v9243 >> (zext<64>(extract<7:0>(v9234)) & 0x3f))
  t296 = (v9250 ^ v9228)
  t297 = (v9359 * v9219)
  t298 = (v9366 ^ v9016)
  t299 = concat(0x0, ((v9392 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v9396)
  t301 = (v9397 * v9069)
  t302 = concat(0x0, (((~(v9421) & ~(v9425)) == 1) ? 0x1 : 0x0))
  t303 = (v9431 ^ v9429)
  t304 = (v9433 * v9429)
  t305 = (v9444 >> 0x3c)
  t306 = (v9453 >> 0x20)
  t307 = (v9455 >> (zext<64>(extract<7:0>(v9446)) & 0x3f))
  t308 = (v9471 ^ v9469)
  t309 = (v9473 * v9469)
  t310 = (v9484 >> 0x3c)
  t311 = (v9493 >> 0x20)
  t312 = (v9495 >> (zext<64>(extract<7:0>(v9486)) & 0x3f))
  t313 = (v9462 ^ v9440)
  t314 = (v9509 * v9429)
  t315 = (v9502 ^ v9480)
  t316 = (v9520 * v9469)
  t317 = (v9527 ^ v9516)
  t318 = (v9538 ^ v9531)
  t319 = (v9549 ^ v9547)
  t320 = (v9551 * v9547)
  t321 = (v9562 >> 0x3c)
  t322 = (v9571 >> 0x20)
  t323 = (v9573 >> (zext<64>(extract<7:0>(v9564)) & 0x3f))
  t324 = (v9580 ^ v9558)
  t325 = (v9587 * v9547)
  t326 = (v9594 ^ v9516)
  t327 = (v9605 ^ v9598)
  t328 = (v9616 ^ v9614)
  t329 = (v9629 * v9614)
  t330 = (v9640 >> 0x3c)
  t331 = (v9649 >> 0x20)
  t332 = (v9651 >> (zext<64>(extract<7:0>(v9642)) & 0x3f))
  t333 = (v9607 | v9540)
  t334 = (v9658 ^ v9636)
  t335 = (v9672 * v9614)
  t336 = (v9679 ^ v9516)
  t337 = (v9690 ^ v9683)
  t338 = zext<?>(v9699)
  t339 = zext<?>(v9702)
  t340 = zext<?>(v9711)
  t341 = (v9725 - v9404)
  t342 = (v9727 * v9712)
  t343 = (v9692 | v9665)
  t344 = concat(0x0, ((v9751 == 1) ? 0x1 : 0x0))
  t345 = (v9759 ^ v9757)
  t346 = (v9761 * v9757)
  t347 = (v9772 >> 0x3c)
  t348 = (v9781 >> 0x20)
  t349 = (v9783 >> (zext<64>(extract<7:0>(v9774)) & 0x3f))
  t350 = zext<?>(v9799)
  t351 = (v9790 ^ v9768)
  t352 = (v9818 * v9757)
  t353 = (v9825 ^ v9516)
  t354 = (v9735 + v9404)
  t355 = (v9855 - v9847)
  t356 = (v9865 + v9857)
  t357 = (v9867 * v9800)
  t358 = concat(extract<63:8>(v9294), (((~(v9883) & ~(v9887)) == 1) ? 0x1 : 0x0))
  t359 = (v9875 + v9847)
  t360 = (v9901 ^ v9903)
  t361 = (v9905 * v9903)
  t362 = (v9916 >> 0x3c)
  t363 = (v9925 >> 0x20)
  t364 = (v9927 >> (zext<64>(extract<7:0>(v9918)) & 0x3f))
  t365 = (v9934 ^ v9912)
  t366 = (v9948 ^ v9952)
  t367 = (v9954 * v9952)
  t368 = (v9965 >> 0x3c)
  t369 = (v9974 >> 0x20)
  t370 = (v9976 >> (zext<64>(extract<7:0>(v9967)) & 0x3f))
  t371 = (v9941 * v9903)
  t372 = (v9983 ^ v9961)
  t373 = (v9994 * v9952)
  t374 = (v9990 ^ v10001)
  t375 = (v10012 ^ v10014)
  t376 = (v10016 * v10014)
  t377 = (v10027 >> 0x3c)
  t378 = (v10036 >> 0x20)
  t379 = (v10038 >> (zext<64>(extract<7:0>(v10029)) & 0x3f))
  t380 = (v10052 ^ v10005)
  t381 = (v10045 ^ v10023)
  t382 = (v10061 * v10014)
  t383 = (v10068 ^ v10001)
  t384 = (v10079 ^ v10072)
  t385 = zext<?>(v10088)
  t386 = concat(extract<63:8>(v10089), (extract<7:0>(v9417) & (((~(v9883) & ~(v9887)) == 1) ? 0x1 : 0x0)))
  t387 = (v10100 - v9891)
  t388 = zext<?>(v10111)
  t389 = (v10102 * v10112)
  t390 = (v10081 | v10054)
  t391 = concat(extract<63:8>(v10072), ((v10134 == 1) ? 0x1 : 0x0))
  t392 = (v10140 ^ v10142)
  t393 = (v10144 * v10142)
  t394 = (v10155 >> 0x3c)
  t395 = (v10164 >> 0x20)
  t396 = (v10166 >> (zext<64>(extract<7:0>(v10157)) & 0x3f))
  t397 = (v10173 ^ v10151)
  t398 = (v10180 * v10142)
  t399 = concat(extract<63:8>(v10072), (((v10134 == 1) ? 0x1 : 0x0) & (((~(v9883) & ~(v9887)) == 1) ? 0x1 : 0x0)))
  t400 = (v10187 ^ v10001)
  t401 = concat(0x0, ((v10220 == 1) ? 0x1 : 0x0))
  t402 = (v10226 ^ v10228)
  t403 = (v10230 * v10228)
  t404 = (v10241 >> 0x3c)
  t405 = (v10250 >> 0x20)
  t406 = (v10252 >> (zext<64>(extract<7:0>(v10243)) & 0x3f))
  t407 = zext<?>(v10267)
  t408 = zext<?>(v10270)
  t409 = (v10259 ^ v10237)
  t410 = (v10291 * v10228)
  t411 = (v10298 ^ v10001)
  t412 = (v10320 - v9891)
  t413 = (v10322 - v10125)
  t414 = (v10380 + v10330)
  t415 = concat(extract<63:8>(v10607), (extract<7:0>(v8737) & (((~(v8578) & ~(v8582)) == 1) ? 0x1 : 0x0)))
  t416 = zext<?>(v10618)
  t417 = (v10382 * v10278)
  t418 = concat(extract<63:8>(v10619), ((((~(v8578) & ~(v8582)) == 1) ? 0x1 : 0x0) & extract<7:0>(v10625)))
  t419 = (v9891 + v10125)
  t420 = (v10634 + v10621)
  t421 = (v10644 - v10636)
  t422 = zext<?>(v10655)
  t423 = (v10646 * v10656)
  t424 = zext<?>(v10679)
  t425 = zext<?>(v10682)
  t426 = (v10636 + v10658)
  t427 = (v10098 - v10690)
  t428 = (v9891 + v9268)
  t429 = (v10706 + v10125)
  t430 = (v10714 + v10621)
  t431 = (v10722 + v10658)
  t432 = (v10738 + v10730)
  t433 = (v10698 * v10683)
  t434 = (v10740 + v10748)
  t435 = (v10786 ^ v9417)
  t436 = (v10795 - v10788)
  t437 = (v10805 + v10797)
  t438 = (v10815 + v10788)
  t439 = (v10825 ^ v9417)
  t440 = (v10847 ^ v9417)
  t441 = zext<?>(v10867)
  t442 = concat(extract<63:8>(v10868), ~(extract<7:0>(v10827)))
  t443 = concat(extract<63:8>(v10868), (~(extract<7:0>(v10827)) | ((v8557 == 1) ? 0x1 : 0x0)))
  t444 = zext<?>(v10880)
  t445 = zext<?>(v10883)
  t446 = (v10884 | v10752)
  t447 = (v10807 * v10891)
  t448 = (v10817 + v10898)
  t449 = (v10938 * v10891)
  t450 = (v10981 | v9800)
  t451 = (v10992 | v10112)
  t452 = (v11003 * v10983)
  t453 = (v11011 + v11015)
  t454 = (v11017 * v10994)
  t455 = (v11056 * v10656)
  t456 = (v11011 - v11019)
  t457 = (v11072 + v11064)
  t458 = (v11074 * v10656)
  t459 = (v10656 | v11086)
  t460 = (v11088 | v10990)
  t461 = (v11095 | v10983)
  t462 = (v11102 | v11109)
  t463 = (v11111 * v10973)
  t464 = (v11149 * v11058)
  t465 = (v11160 - v11060)
  t466 = (v11176 * v11109)
  t467 = (v11184 + v11194)
  t468 = (v11221 + v11219)
  t469 = (v11231 - v11223)
  t470 = (v11243 + v11233)
  t471 = (v11245 * v10891)
  t472 = (v11257 + v11241)
  t473 = (v11259 + v11253)
  t474 = (v11288 - v11290)
  t475 = (v11300 + v11292)
  t476 = (v11086 * v11302)
  t477 = (v11292 - v11310)
  t478 = (v11322 + v11314)
  t479 = (v11324 + v10302)
  t480 = (v11332 * v10990)
  t481 = (v11302 - v11310)
  t482 = (v11310 + v11290)
  t483 = (v11344 - v11340)
  t484 = (v11352 + v11340)
  t485 = (v11376 + v11368)
  t486 = (v11360 * v11192)
  t487 = (v11378 + v11386)
  t488 = (v11411 + v9829)
  t489 = (v11413 * v9800)
  t490 = (v11286 + v11219)
  t491 = (v11433 + v11425)
  t492 = (v11435 + v11421)
  t493 = (v11462 * v10983)
  t494 = (v11064 - v11082)
  t495 = (v11468 + v11476)
  t496 = (v11478 * v11192)
  t497 = (v11464 + v11219)
  t498 = (v11490 + v11019)
  t499 = (v11498 + v11082)
  t500 = (v11506 + v11486)
  t501 = (v11522 + v11514)
  t502 = (v11524 + v10765)
  t503 = extract<63:56>(v2048)
  t504 = extract<55:48>(v2048)
  t505 = extract<47:40>(v2048)
  t506 = extract<39:32>(v2048)
  t507 = extract<31:24>(v2048)
  t508 = extract<23:16>(v2048)
  t509 = extract<15:8>(v2048)
  t510 = extract<63:56>(v2050)
  t511 = extract<55:48>(v2050)
  t512 = extract<47:40>(v2050)
  t513 = extract<39:32>(v2050)
  t514 = extract<31:24>(v2050)
  t515 = extract<23:16>(v2050)
  t516 = extract<15:8>(v2050)
  t517 = extract<63:56>(v2054)
  t518 = extract<55:48>(v2054)
  t519 = extract<47:40>(v2054)
  t520 = extract<39:32>(v2054)
  t521 = extract<31:24>(v2054)
  t522 = extract<23:16>(v2054)
  t523 = extract<15:8>(v2054)
  t524 = extract<63:56>(v2058)
  t525 = extract<55:48>(v2058)
  t526 = extract<47:40>(v2058)
  t527 = extract<39:32>(v2058)
  t528 = extract<31:24>(v2058)
  t529 = extract<23:16>(v2058)
  t530 = extract<15:8>(v2058)
  t531 = extract<63:56>(v2056)
  t532 = extract<55:48>(v2056)
  t533 = extract<47:40>(v2056)
  t534 = extract<39:32>(v2056)
  t535 = extract<31:24>(v2056)
  t536 = extract<23:16>(v2056)
  t537 = extract<15:8>(v2056)
  t538 = extract<63:56>(v2051)
  t539 = extract<55:48>(v2051)
  t540 = extract<47:40>(v2051)
  t541 = extract<39:32>(v2051)
  t542 = extract<31:24>(v2051)
  t543 = extract<23:16>(v2051)
  t544 = extract<15:8>(v2051)
  t545 = extract<63:56>(v2053)
  t546 = extract<55:48>(v2053)
  t547 = extract<47:40>(v2053)
  t548 = extract<39:32>(v2053)
  t549 = extract<31:24>(v2053)
  t550 = extract<23:16>(v2053)
  t551 = extract<15:8>(v2053)
  t552 = extract<63:56>(v2055)
  t553 = extract<55:48>(v2055)
  t554 = extract<47:40>(v2055)
  t555 = extract<39:32>(v2055)
  t556 = extract<31:24>(v2055)
  t557 = extract<23:16>(v2055)
  t558 = extract<15:8>(v2055)
  t559 = extract<63:56>(v2057)
  t560 = extract<55:48>(v2057)
  t561 = extract<47:40>(v2057)
  t562 = extract<39:32>(v2057)
  t563 = extract<31:24>(v2057)
  t564 = extract<23:16>(v2057)
  t565 = extract<15:8>(v2057)
  t566 = extract<63:56>(v2403)
  t567 = extract<55:48>(v2403)
  t568 = extract<47:40>(v2403)
  t569 = extract<39:32>(v2403)
  t570 = extract<31:24>(v2403)
  t571 = extract<23:16>(v2403)
  t572 = extract<15:8>(v2403)
  t573 = extract<63:56>(v2059)
  t574 = extract<55:48>(v2059)
  t575 = extract<47:40>(v2059)
  t576 = extract<39:32>(v2059)
  t577 = extract<31:24>(v2059)
  t578 = extract<23:16>(v2059)
  t579 = extract<15:8>(v2059)
  t580 = extract<63:56>(v2049)
  t581 = extract<55:48>(v2049)
  t582 = extract<47:40>(v2049)
  t583 = extract<39:32>(v2049)
  t584 = extract<31:24>(v2049)
  t585 = extract<23:16>(v2049)
  t586 = extract<15:8>(v2049)
  t587 = extract<31:0>(v2805)
  t588 = (v2848 & 0x1fffffff)
  t589 = extract<31:0>((0x18 + v2805))
  t590 = (v2859 & 0x1fffffff)
  t591 = extract<63:56>(v2805)
  t592 = extract<55:48>(v2805)
  t593 = extract<47:40>(v2805)
  t594 = extract<39:32>(v2805)
  t595 = extract<31:24>(v2805)
  t596 = extract<23:16>(v2805)
  t597 = extract<15:8>(v2805)
  t598 = extract<31:0>(v2883)
  t599 = (v2890 & 0x1fffffff)
  t600 = (v2862 - v2851)
  t601 = (extract<31:0>(v2883) + zext<?>(v2903))
  t602 = (0x1fffffff & v2909)
  t603 = (v2918 - v2893)
  t604 = (extract<7:0>(v2942) + zext<?>(v2951))
  t605 = zext<?>(v2965)
  t606 = extract<63:56>(v3539)
  t607 = extract<55:48>(v3539)
  t608 = extract<47:40>(v3539)
  t609 = extract<39:32>(v3539)
  t610 = extract<31:24>(v3539)
  t611 = extract<23:16>(v3539)
  t612 = extract<15:8>(v3539)
  t613 = extract<63:56>(v3554)
  t614 = extract<55:48>(v3554)
  t615 = extract<47:40>(v3554)
  t616 = extract<39:32>(v3554)
  t617 = extract<31:24>(v3554)
  t618 = extract<23:16>(v3554)
  t619 = extract<15:8>(v3554)
  t620 = extract<63:56>(v3567)
  t621 = extract<55:48>(v3567)
  t622 = extract<47:40>(v3567)
  t623 = extract<39:32>(v3567)
  t624 = extract<31:24>(v3567)
  t625 = extract<23:16>(v3567)
  t626 = extract<15:8>(v3567)
  t627 = extract<63:56>(v3552)
  t628 = extract<55:48>(v3552)
  t629 = extract<47:40>(v3552)
  t630 = extract<39:32>(v3552)
  t631 = extract<31:24>(v3552)
  t632 = extract<23:16>(v3552)
  t633 = extract<15:8>(v3552)
  t634 = (extract<31:0>(v4050) & 0x1)
  t635 = extract<63:56>(v4053)
  t636 = extract<55:48>(v4053)
  t637 = extract<47:40>(v4053)
  t638 = extract<39:32>(v4053)
  t639 = extract<31:24>(v4052)
  t640 = extract<23:16>(v4052)
  t641 = extract<15:8>(v4052)
  t642 = extract<63:56>(v4082)
  t643 = extract<55:48>(v4082)
  t644 = extract<47:40>(v4082)
  t645 = extract<39:32>(v4082)
  t646 = extract<31:24>(v4082)
  t647 = extract<23:16>(v4082)
  t648 = extract<15:8>(v4082)
  t649 = extract<63:56>(v5006)
  t650 = extract<55:48>(v5006)
  t651 = extract<47:40>(v5006)
  t652 = extract<39:32>(v5006)
  t653 = extract<31:24>(v5006)
  t654 = extract<23:16>(v5006)
  t655 = extract<15:8>(v5006)
  t656 = extract<63:56>(v5014)
  t657 = extract<55:48>(v5014)
  t658 = extract<47:40>(v5014)
  t659 = extract<39:32>(v5014)
  t660 = extract<31:24>(v5014)
  t661 = extract<23:16>(v5014)
  t662 = extract<15:8>(v5014)
  t663 = extract<63:56>(v5139)
  t664 = extract<55:48>(v5139)
  t665 = extract<47:40>(v5139)
  t666 = extract<39:32>(v5139)
  t667 = extract<31:24>(v5139)
  t668 = extract<23:16>(v5139)
  t669 = extract<15:8>(v5139)
  t670 = extract<63:56>(v5187)
  t671 = extract<55:48>(v5187)
  t672 = extract<47:40>(v5187)
  t673 = extract<39:32>(v5187)
  t674 = extract<31:24>(v5187)
  t675 = extract<23:16>(v5187)
  t676 = extract<15:8>(v5187)
  t677 = extract<63:56>(v5256)
  t678 = extract<55:48>(v5256)
  t679 = extract<47:40>(v5256)
  t680 = extract<39:32>(v5256)
  t681 = extract<31:24>(v5256)
  t682 = extract<23:16>(v5256)
  t683 = extract<15:8>(v5256)
  t684 = extract<63:56>(v5359)
  t685 = extract<55:48>(v5359)
  t686 = extract<47:40>(v5359)
  t687 = extract<39:32>(v5359)
  t688 = extract<31:24>(v5359)
  t689 = extract<23:16>(v5359)
  t690 = extract<15:8>(v5359)
  t691 = extract<63:56>(v5435)
  t692 = extract<55:48>(v5435)
  t693 = extract<47:40>(v5435)
  t694 = extract<39:32>(v5435)
  t695 = extract<31:24>(v5435)
  t696 = extract<23:16>(v5435)
  t697 = extract<15:8>(v5435)
  t698 = extract<63:56>(v5504)
  t699 = extract<55:48>(v5504)
  t700 = extract<47:40>(v5504)
  t701 = extract<39:32>(v5504)
  t702 = extract<31:24>(v5504)
  t703 = extract<23:16>(v5504)
  t704 = extract<15:8>(v5504)
  t705 = extract<63:56>(v5680)
  t706 = extract<55:48>(v5680)
  t707 = extract<47:40>(v5680)
  t708 = extract<39:32>(v5680)
  t709 = extract<31:24>(v5680)
  t710 = extract<23:16>(v5680)
  t711 = extract<15:8>(v5680)
  t712 = extract<63:56>(v5785)
  t713 = extract<55:48>(v5785)
  t714 = extract<47:40>(v5785)
  t715 = extract<39:32>(v5785)
  t716 = extract<31:24>(v5785)
  t717 = extract<23:16>(v5785)
  t718 = extract<15:8>(v5785)
  t719 = extract<63:56>(v5812)
  t720 = extract<55:48>(v5812)
  t721 = extract<47:40>(v5812)
  t722 = extract<39:32>(v5812)
  t723 = extract<31:24>(v5812)
  t724 = extract<23:16>(v5812)
  t725 = extract<15:8>(v5812)
  t726 = extract<63:56>(v5827)
  t727 = extract<55:48>(v5827)
  t728 = extract<47:40>(v5827)
  t729 = extract<39:32>(v5827)
  t730 = extract<31:24>(v5827)
  t731 = extract<23:16>(v5827)
  t732 = extract<15:8>(v5827)
  t733 = extract<63:56>(v5929)
  t734 = extract<55:48>(v5929)
  t735 = extract<47:40>(v5929)
  t736 = extract<39:32>(v5929)
  t737 = extract<31:24>(v5929)
  t738 = extract<23:16>(v5929)
  t739 = extract<15:8>(v5929)
  t740 = extract<63:56>(v5946)
  t741 = extract<55:48>(v5946)
  t742 = extract<47:40>(v5946)
  t743 = extract<39:32>(v5946)
  t744 = extract<31:24>(v5946)
  t745 = extract<23:16>(v5946)
  t746 = extract<15:8>(v5946)
  t747 = (v7095 - v7102)
  t748 = extract<63:56>(v7242)
  t749 = extract<55:48>(v7242)
  t750 = extract<47:40>(v7242)
  t751 = extract<39:32>(v7242)
  t752 = extract<31:24>(v7242)
  t753 = extract<23:16>(v7242)
  t754 = extract<15:8>(v7242)
  t755 = extract<63:56>(v7302)
  t756 = extract<55:48>(v7302)
  t757 = extract<47:40>(v7302)
  t758 = extract<39:32>(v7302)
  t759 = extract<31:24>(v7302)
  t760 = extract<23:16>(v7302)
  t761 = extract<15:8>(v7302)
  t762 = (extract<31:0>(v7334) * 0x48245f87)
  t763 = extract<63:56>(v7374)
  t764 = extract<55:48>(v7374)
  t765 = extract<47:40>(v7374)
  t766 = extract<39:32>(v7374)
  t767 = extract<31:24>(v7336)
  t768 = extract<23:16>(v7336)
  t769 = extract<15:8>(v7336)
  t770 = extract<63:56>(v7532)
  t771 = extract<55:48>(v7532)
  t772 = extract<47:40>(v7532)
  t773 = extract<39:32>(v7532)
  t774 = extract<31:24>(v7532)
  t775 = extract<23:16>(v7532)
  t776 = extract<15:8>(v7532)
  t777 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5513, v5514, v5515, v5516, v5517, v5518, v5519, v5520)
  t778 = concat(v7416, v7417, v7418, v7419, v7420, v7421, v7422, v7423, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t779 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t780 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t781 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7383, v7384, v7385, v7386, v7387, v7388, v7389, v7390)
  t782 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t783 = concat(v7324, v7325, v7326, v7327, v7328, v7329, v7330, v7331, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t784 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t785 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5196, v5197, v5198, v5199, v5200, v5201, v5202, v5203)
  t786 = concat(v5161, v5162, v5163, v5164, v5165, v5166, v5167, v5168, v7313, v7314, v7315, v7316, v7317, v7318, v7319, v7320)
  t787 = extract<63:56>(v8463)
  t788 = extract<55:48>(v8463)
  t789 = extract<47:40>(v8463)
  t790 = extract<39:32>(v8463)
  t791 = extract<31:24>(v8463)
  t792 = extract<23:16>(v8463)
  t793 = extract<15:8>(v8463)
  t794 = extract<63:56>(v8484)
  t795 = extract<55:48>(v8484)
  t796 = extract<47:40>(v8484)
  t797 = extract<39:32>(v8484)
  t798 = extract<31:24>(v8484)
  t799 = extract<23:16>(v8484)
  t800 = extract<15:8>(v8484)
  t801 = extract<63:56>(v7619)
  t802 = extract<55:48>(v7619)
  t803 = extract<47:40>(v7619)
  t804 = extract<39:32>(v7619)
  t805 = extract<31:24>(v7619)
  t806 = extract<23:16>(v7619)
  t807 = extract<15:8>(v7619)
  t808 = (v8551 - v8553)
  t809 = ((v8557 == 1) ? 0x1 : 0x0)
  t810 = (v8551 - v8567)
  t811 = extract<31:0>(v8545)
  t812 = (v8588 & 0x1fffffff)
  t813 = extract<31:0>((0x18 + v8545))
  t814 = (v8599 & 0x1fffffff)
  t815 = extract<63:56>(v8545)
  t816 = extract<55:48>(v8545)
  t817 = extract<47:40>(v8545)
  t818 = extract<39:32>(v8545)
  t819 = extract<31:24>(v8545)
  t820 = extract<23:16>(v8545)
  t821 = extract<15:8>(v8545)
  t822 = extract<31:0>(v8623)
  t823 = (v8630 & 0x1fffffff)
  t824 = (v8602 - v8591)
  t825 = (extract<31:0>(v8623) + zext<?>(v8643))
  t826 = (0x1fffffff & v8649)
  t827 = (v8658 - v8633)
  t828 = (extract<7:0>(v8682) + zext<?>(v8691))
  t829 = zext<?>(v8705)
  t830 = extract<31:0>(v8549)
  t831 = (v8734 >> 0x1f)
  t832 = extract<63:56>(v8738)
  t833 = extract<55:48>(v8738)
  t834 = extract<47:40>(v8738)
  t835 = extract<39:32>(v8738)
  t836 = extract<31:24>(v8737)
  t837 = extract<23:16>(v8737)
  t838 = extract<15:8>(v8737)
  t839 = extract<63:56>(v8551)
  t840 = extract<55:48>(v8551)
  t841 = extract<47:40>(v8551)
  t842 = extract<39:32>(v8551)
  t843 = extract<31:24>(v8551)
  t844 = extract<23:16>(v8551)
  t845 = extract<15:8>(v8551)
  t846 = extract<63:56>(v9268)
  t847 = extract<55:48>(v9268)
  t848 = extract<47:40>(v9268)
  t849 = extract<39:32>(v9268)
  t850 = extract<31:24>(v9268)
  t851 = extract<23:16>(v9268)
  t852 = extract<15:8>(v9268)
  t853 = extract<63:56>(v9281)
  t854 = extract<55:48>(v9281)
  t855 = extract<47:40>(v9281)
  t856 = extract<39:32>(v9281)
  t857 = extract<31:24>(v9281)
  t858 = extract<23:16>(v9281)
  t859 = extract<15:8>(v9281)
  t860 = extract<63:56>(v9309)
  t861 = extract<55:48>(v9309)
  t862 = extract<47:40>(v9309)
  t863 = extract<39:32>(v9309)
  t864 = extract<31:24>(v9309)
  t865 = extract<23:16>(v9309)
  t866 = extract<15:8>(v9309)
  t867 = extract<63:56>(v8950)
  t868 = extract<55:48>(v8950)
  t869 = extract<47:40>(v8950)
  t870 = extract<39:32>(v8950)
  t871 = extract<31:24>(v8950)
  t872 = extract<23:16>(v8950)
  t873 = extract<15:8>(v8950)
  t874 = (v9370 - v9377)
  t875 = (extract<31:0>(v9394) & extract<31:0>(v9215))
  t876 = (v9417 - v9408)
  t877 = extract<63:56>(v9294)
  t878 = extract<55:48>(v9294)
  t879 = extract<47:40>(v9294)
  t880 = extract<39:32>(v9294)
  t881 = extract<31:24>(v9294)
  t882 = extract<23:16>(v9294)
  t883 = extract<15:8>(v9294)
  t884 = extract<31:0>(v9417)
  t885 = (v9699 & extract<31:0>(v9427))
  t886 = extract<7:0>(v9702)
  t887 = zext<?>(v9710)
  t888 = extract<63:56>(v9712)
  t889 = extract<55:48>(v9712)
  t890 = extract<47:40>(v9712)
  t891 = extract<39:32>(v9712)
  t892 = extract<31:24>(v9711)
  t893 = extract<23:16>(v9711)
  t894 = extract<15:8>(v9711)
  t895 = (extract<31:0>(v9797) & extract<31:0>(v9427))
  t896 = extract<63:56>(v9800)
  t897 = extract<55:48>(v9800)
  t898 = extract<47:40>(v9800)
  t899 = extract<39:32>(v9800)
  t900 = extract<31:24>(v9799)
  t901 = extract<23:16>(v9799)
  t902 = extract<15:8>(v9799)
  t903 = extract<63:56>(v9829)
  t904 = extract<55:48>(v9829)
  t905 = extract<47:40>(v9829)
  t906 = extract<39:32>(v9829)
  t907 = extract<31:24>(v9829)
  t908 = extract<23:16>(v9829)
  t909 = extract<15:8>(v9829)
  t910 = (v9417 - v9879)
  t911 = (extract<7:0>(v9417) & (((~(v9883) & ~(v9887)) == 1) ? 0x1 : 0x0))
  t912 = zext<?>(v10110)
  t913 = extract<63:56>(v10112)
  t914 = extract<55:48>(v10112)
  t915 = extract<47:40>(v10112)
  t916 = extract<39:32>(v10112)
  t917 = extract<31:24>(v10111)
  t918 = extract<23:16>(v10111)
  t919 = extract<15:8>(v10111)
  t920 = (v10198 - v10205)
  t921 = (((v10134 == 1) ? 0x1 : 0x0) & (((~(v9883) & ~(v9887)) == 1) ? 0x1 : 0x0))
  t922 = zext<?>(v10266)
  t923 = (extract<31:0>(v10224) & v10267)
  t924 = extract<63:56>(v10271)
  t925 = extract<55:48>(v10271)
  t926 = extract<47:40>(v10271)
  t927 = extract<39:32>(v10271)
  t928 = extract<31:24>(v10270)
  t929 = extract<23:16>(v10270)
  t930 = extract<15:8>(v10270)
  t931 = extract<63:56>(v10302)
  t932 = extract<55:48>(v10302)
  t933 = extract<47:40>(v10302)
  t934 = extract<39:32>(v10302)
  t935 = extract<31:24>(v10302)
  t936 = extract<23:16>(v10302)
  t937 = extract<15:8>(v10302)
  t938 = extract<31:0>(v10609)
  t939 = ((((~(v8578) & ~(v8582)) == 1) ? 0x1 : 0x0) & extract<7:0>(v10625))
  t940 = zext<?>(v10654)
  t941 = (extract<7:0>(v8737) & (((~(v8578) & ~(v8582)) == 1) ? 0x1 : 0x0))
  t942 = zext<?>(v10678)
  t943 = (v10679 & 0x1)
  t944 = extract<63:56>(v10683)
  t945 = extract<55:48>(v10683)
  t946 = extract<47:40>(v10683)
  t947 = extract<39:32>(v10683)
  t948 = extract<31:24>(v10682)
  t949 = extract<23:16>(v10682)
  t950 = extract<15:8>(v10682)
  t951 = extract<63:56>(v10765)
  t952 = extract<55:48>(v10765)
  t953 = extract<47:40>(v10765)
  t954 = extract<39:32>(v10765)
  t955 = extract<31:24>(v10765)
  t956 = extract<23:16>(v10765)
  t957 = extract<15:8>(v10765)
  t958 = extract<63:56>(v10829)
  t959 = extract<55:48>(v10829)
  t960 = extract<47:40>(v10829)
  t961 = extract<39:32>(v10829)
  t962 = extract<31:24>(v10829)
  t963 = extract<23:16>(v10829)
  t964 = extract<15:8>(v10829)
  t965 = extract<63:56>(v10849)
  t966 = extract<55:48>(v10849)
  t967 = extract<47:40>(v10849)
  t968 = extract<39:32>(v10849)
  t969 = extract<31:24>(v10849)
  t970 = extract<23:16>(v10849)
  t971 = extract<15:8>(v10849)
  t972 = extract<31:0>(v10827)
  t973 = (~(extract<7:0>(v10827)) | ((v8557 == 1) ? 0x1 : 0x0))
  t974 = zext<?>(v10879)
  t975 = (v10880 & 0x1)
  t976 = extract<63:56>(v10773)
  t977 = extract<55:48>(v10773)
  t978 = extract<47:40>(v10773)
  t979 = extract<39:32>(v10773)
  t980 = extract<31:24>(v10773)
  t981 = extract<23:16>(v10773)
  t982 = extract<15:8>(v10773)
  t983 = extract<63:56>(v10902)
  t984 = extract<55:48>(v10902)
  t985 = extract<47:40>(v10902)
  t986 = extract<39:32>(v10902)
  t987 = extract<31:24>(v10902)
  t988 = extract<23:16>(v10902)
  t989 = extract<15:8>(v10902)
  t990 = extract<63:56>(v10950)
  t991 = extract<55:48>(v10950)
  t992 = extract<47:40>(v10950)
  t993 = extract<39:32>(v10950)
  t994 = extract<31:24>(v10950)
  t995 = extract<23:16>(v10950)
  t996 = extract<15:8>(v10950)
  t997 = extract<63:56>(v11019)
  t998 = extract<55:48>(v11019)
  t999 = extract<47:40>(v11019)
  t1000 = extract<39:32>(v11019)
  t1001 = extract<31:24>(v11019)
  t1002 = extract<23:16>(v11019)
  t1003 = extract<15:8>(v11019)
  t1004 = extract<63:56>(v11122)
  t1005 = extract<55:48>(v11122)
  t1006 = extract<47:40>(v11122)
  t1007 = extract<39:32>(v11122)
  t1008 = extract<31:24>(v11122)
  t1009 = extract<23:16>(v11122)
  t1010 = extract<15:8>(v11122)
  t1011 = extract<63:56>(v11198)
  t1012 = extract<55:48>(v11198)
  t1013 = extract<47:40>(v11198)
  t1014 = extract<39:32>(v11198)
  t1015 = extract<31:24>(v11198)
  t1016 = extract<23:16>(v11198)
  t1017 = extract<15:8>(v11198)
  t1018 = extract<63:56>(v11267)
  t1019 = extract<55:48>(v11267)
  t1020 = extract<47:40>(v11267)
  t1021 = extract<39:32>(v11267)
  t1022 = extract<31:24>(v11267)
  t1023 = extract<23:16>(v11267)
  t1024 = extract<15:8>(v11267)
  t1025 = extract<63:56>(v11390)
  t1026 = extract<55:48>(v11390)
  t1027 = extract<47:40>(v11390)
  t1028 = extract<39:32>(v11390)
  t1029 = extract<31:24>(v11390)
  t1030 = extract<23:16>(v11390)
  t1031 = extract<15:8>(v11390)
  t1032 = extract<63:56>(v11443)
  t1033 = extract<55:48>(v11443)
  t1034 = extract<47:40>(v11443)
  t1035 = extract<39:32>(v11443)
  t1036 = extract<31:24>(v11443)
  t1037 = extract<23:16>(v11443)
  t1038 = extract<15:8>(v11443)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423778b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142320641: mov rbp, rsp
    rbp = v2783;

    // 0x14232064b: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142320653: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14232065b: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142320663: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x142320695: mov esi, r8d
    rsi = t1;

    // 0x142320698: and esi, edx
    rsi = t2;

    // 0x14232069a: lea eax, [r8 + 0x18]
    rax = t3;

    // 0x14232069e: and eax, edx
    rax = t4;

    // 0x1423206a0: mov rdi, r8
    rdi = v2805;

    // 0x1423206aa: shr rdi, 0x1d
    rdi = t5;

    // 0x1423206ae: mov ebx, edi
    rbx = t6;

    // 0x1423206b0: and ebx, edx
    rbx = t7;

    // 0x1423206b4: adc edi, 0
    rdi = t8;

    // 0x1423206b7: and edx, edi
    rdx = t9;

    // 0x1423206b9: shl rdi, 0x1d
    rdi = t10;

    // 0x1423206bd: or rax, rdi
    rax = t11;

    // 0x1423206c0: mov rsi, r8
    rsi = v2805;

    // 0x1423206c3: shr rsi, 0x3a
    rsi = t12;

    // 0x1423206c9: adc sil, 0
    rsi = t13;

    // 0x1423206cd: movzx edx, sil
    rdx = t14;

    // 0x1423206d1: shl rdx, 0x3a
    rdx = t15;

    // 0x1423206df: and rsi, rax
    rsi = t16;

    // 0x1423206e2: or rsi, rdx
    rsi = t17;

    // 0x1423206f9: sub rdx, rsi
    rdx = t18;

    // 0x1423206fc: sub rsi, rax
    rsi = t19;

    // 0x142320703: mov r9, rdi
    r9 = v2996;

    // 0x14232070a: add rdx, rsi
    rdx = v3013;

    // 0x14232073d: mov r8, r10
    r8 = v2809;

    // 0x142320740: mov rbx, r10
    rbx = v2809;

    // 0x14232075a: add rsi, rdi
    rsi = v3122;

    // 0x142320767: xor r8, r9
    r8 = v3138;

    // 0x14232076e: mov rcx, r8
    rcx = v3147;

    // 0x142320775: mov r10, r8
    r10 = v3147;

    // 0x14232078c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1423207b2: mov r9, rbx
    r9 = v3098;

    // 0x1423207bf: xor r9, r11
    r9 = v3229;

    // 0x1423207c6: mov rcx, r9
    rcx = v3238;

    // 0x1423207cd: mov r8, r9
    r8 = v3238;

    // 0x1423207e1: mov r14, rbx
    r14 = v3098;

    // 0x1423207ee: xor r14, r15
    r14 = v3287;

    // 0x1423207f5: mov rcx, r14
    rcx = v3296;

    // 0x1423207fc: mov r11, r14
    r11 = v3296;

    // 0x14232081d: mov r10, rbx
    r10 = v3098;

    // 0x14232082e: xor r10, r14
    r10 = v3366;

    // 0x142320835: mov rcx, r10
    rcx = v3375;

    // 0x14232083c: mov r15, r10
    r15 = v3375;

    // 0x142320880: mov r11, rbx
    r11 = v3098;

    // 0x14232088d: xor r11, r14
    r11 = v3477;

    // 0x142320894: mov rcx, r11
    rcx = v3486;

    // 0x14232089b: mov r15, r11
    r15 = v3486;

    // 0x1423208a9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1423208b1: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1423208ba: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x1423208bf: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423208cb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423208da: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142320924: mov r13, qword ptr [rbp - 0x68]
    r13 = v2811;

    // 0x142320938: mov r8, rbx
    r8 = v3552;

    // 0x14232093b: xor r8, rdi
    r8 = t20;

    // 0x14232093e: imul r8, rdi
    r8 = t21;

    // 0x142320942: mov rcx, r8
    rcx = v3697;

    // 0x142320945: shr rcx, 0x3c
    rcx = t22;

    // 0x142320949: mov rsi, r8
    rsi = v3697;

    // 0x14232094c: shr rsi, 0x20
    rsi = t23;

    // 0x142320950: shr rsi, cl
    rsi = t24;

    // 0x14232095d: mov r10, rbx
    r10 = v3552;

    // 0x142320960: xor r10, r9
    r10 = t25;

    // 0x142320963: imul r10, r9
    r10 = t26;

    // 0x142320967: mov rcx, r10
    rcx = v3737;

    // 0x14232096a: shr rcx, 0x3c
    rcx = t27;

    // 0x14232096e: mov r11, r10
    r11 = v3737;

    // 0x142320971: shr r11, 0x20
    r11 = t28;

    // 0x142320975: shr r11, cl
    r11 = t29;

    // 0x142320978: xor rsi, r8
    rsi = t30;

    // 0x14232097b: imul rsi, rdi
    rsi = t31;

    // 0x14232097f: xor r11, r10
    r11 = t32;

    // 0x142320982: imul r11, r9
    r11 = t33;

    // 0x142320986: xor r11, rsi
    r11 = t34;

    // 0x142320993: xor rdi, r11
    rdi = t35;

    // 0x1423209a0: mov r9, rbx
    r9 = v3552;

    // 0x1423209a3: xor r9, r8
    r9 = t36;

    // 0x1423209a6: imul r9, r8
    r9 = t37;

    // 0x1423209aa: mov rcx, r9
    rcx = v3815;

    // 0x1423209ad: shr rcx, 0x3c
    rcx = t38;

    // 0x1423209b1: mov r10, r9
    r10 = v3815;

    // 0x1423209b4: shr r10, 0x20
    r10 = t39;

    // 0x1423209b8: shr r10, cl
    r10 = t40;

    // 0x1423209bb: xor r10, r9
    r10 = t41;

    // 0x1423209be: imul r10, r8
    r10 = t42;

    // 0x1423209c2: xor r10, rsi
    r10 = t43;

    // 0x1423209cf: xor r8, r10
    r8 = t44;

    // 0x1423209dc: mov r10, rbx
    r10 = v3552;

    // 0x1423209e3: xor r10, r9
    r10 = t45;

    // 0x1423209e6: imul r10, r9
    r10 = t46;

    // 0x1423209ea: mov rcx, r10
    rcx = v3893;

    // 0x1423209ed: shr rcx, 0x3c
    rcx = t47;

    // 0x1423209f1: mov r11, r10
    r11 = v3893;

    // 0x1423209f4: shr r11, 0x20
    r11 = t48;

    // 0x1423209f8: shr r11, cl
    r11 = t49;

    // 0x1423209fb: or r8, rdi
    r8 = t50;

    // 0x1423209fe: xor r11, r10
    r11 = t51;

    // 0x142320a01: imul r11, r9
    r11 = t52;

    // 0x142320a05: xor r11, rsi
    r11 = t53;

    // 0x142320a12: xor rcx, r11
    rcx = t54;

    // 0x142320a2f: sub rdi, rax
    rdi = v3978;

    // 0x142320a32: imul rdi, r9
    rdi = v3980;

    // 0x142320a39: or rcx, r8
    rcx = t55;

    // 0x142320a3c: sete r9b
    r9 = t56;

    // 0x142320a40: mov r10, r9
    r10 = v4006;

    // 0x142320a4d: mov r9, rbx
    r9 = v3552;

    // 0x142320a50: xor r9, r8
    r9 = t57;

    // 0x142320a53: imul r9, r8
    r9 = t58;

    // 0x142320a57: mov rcx, r9
    rcx = v4021;

    // 0x142320a5a: shr rcx, 0x3c
    rcx = t59;

    // 0x142320a5e: mov r11, r9
    r11 = v4021;

    // 0x142320a61: shr r11, 0x20
    r11 = t60;

    // 0x142320a65: shr r11, cl
    r11 = t61;

    // 0x142320a68: mov rcx, r10
    rcx = v4008;

    // 0x142320a6b: and ecx, edx
    rcx = t62;

    // 0x142320a71: xor r11, r9
    r11 = t63;

    // 0x142320a74: imul r11, r8
    r11 = t64;

    // 0x142320a78: xor r11, rsi
    r11 = t65;

    // 0x142320a82: add rdi, rax
    rdi = v3988;

    // 0x142320a85: mov rax, r11
    rax = v4082;

    // 0x142320a88: sub rax, rdi
    rax = t66;

    // 0x142320a95: add r10, rax
    r10 = t67;

    // 0x142320a98: imul r10, rcx
    r10 = t68;

    // 0x142320aa9: seta bl
    rbx = t69;

    // 0x142320aac: add r10, rdi
    r10 = t70;

    // 0x142320aaf: mov rax, qword ptr [rbp - 0x10]
    rax = v3098;

    // 0x142320ab3: mov r8, rax
    r8 = v4152;

    // 0x142320ac0: xor r8, rdi
    r8 = v4156;

    // 0x142320ac7: mov rcx, r8
    rcx = v4165;

    // 0x142320ace: mov rsi, r8
    rsi = v4165;

    // 0x142320adb: mov r8, rax
    r8 = v4152;

    // 0x142320ade: mov rdx, rax
    rdx = v4152;

    // 0x142320aeb: xor r8, r9
    r8 = v4205;

    // 0x142320af2: mov rcx, r8
    rcx = v4214;

    // 0x142320af9: mov r15, r8
    r15 = v4214;

    // 0x142320b11: mov rdi, rax
    rdi = v4152;

    // 0x142320b1e: xor rdi, r8
    rdi = v4267;

    // 0x142320b25: mov rcx, rdi
    rcx = v4276;

    // 0x142320b2c: mov r9, rdi
    r9 = v4276;

    // 0x142320b33: shr r9, cl
    r9 = v4291;

    // 0x142320b6a: mov r14, r12
    r14 = v4350;

    // 0x142320b6d: sub r14, r10
    r14 = t71;

    // 0x142320b78: imul r14, rax
    r14 = v4354;

    // 0x142320b83: mov rdi, rdx
    rdi = v4203;

    // 0x142320b86: mov rax, rdx
    rax = v4203;

    // 0x142320b93: xor rax, r8
    rax = v4392;

    // 0x142320b9a: mov rcx, rax
    rcx = v4401;

    // 0x142320ba1: mov rsi, rax
    rsi = v4401;

    // 0x142320bca: mov rdx, rcx
    rdx = v4472;

    // 0x142320bcd: mov rax, rdi
    rax = v4388;

    // 0x142320bda: xor rax, rsi
    rax = v4478;

    // 0x142320be1: mov rcx, rax
    rcx = v4487;

    // 0x142320be8: mov rdi, rax
    rdi = v4487;

    // 0x142320bf8: mov r8, rdx
    r8 = v4518;

    // 0x142320c0d: mov rax, rdi
    rax = v4549;

    // 0x142320c10: sub rax, r10
    rax = t72;

    // 0x142320c13: sub rax, r14
    rax = t73;

    // 0x142320c20: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3554;

    // 0x142320c24: mov rbx, rsi
    rbx = v4587;

    // 0x142320c27: xor rbx, r9
    rbx = t74;

    // 0x142320c2a: imul rbx, r9
    rbx = t75;

    // 0x142320c2e: mov rcx, rbx
    rcx = v4598;

    // 0x142320c31: shr rcx, 0x3c
    rcx = t76;

    // 0x142320c35: mov r15, rbx
    r15 = v4598;

    // 0x142320c38: shr r15, 0x20
    r15 = t77;

    // 0x142320c3c: shr r15, cl
    r15 = t78;

    // 0x142320c49: add r11, rax
    r11 = t79;

    // 0x142320c4c: xor r15, rbx
    r15 = t80;

    // 0x142320c4f: imul r15, r9
    r15 = t81;

    // 0x142320c5d: mov rbx, rsi
    rbx = v4587;

    // 0x142320c60: xor rbx, rax
    rbx = t82;

    // 0x142320c63: imul rbx, rax
    rbx = t83;

    // 0x142320c67: mov rcx, rbx
    rcx = v4659;

    // 0x142320c6a: shr rcx, 0x3c
    rcx = t84;

    // 0x142320c6e: mov r9, rbx
    r9 = v4659;

    // 0x142320c71: shr r9, 0x20
    r9 = t85;

    // 0x142320c75: shr r9, cl
    r9 = t86;

    // 0x142320c78: xor r9, rbx
    r9 = t87;

    // 0x142320c7b: imul r9, rax
    r9 = t88;

    // 0x142320c7f: xor r15, r9
    r15 = t89;

    // 0x142320c8c: mov rax, rsi
    rax = v4587;

    // 0x142320c8f: xor rax, rdi
    rax = t90;

    // 0x142320c92: imul rax, rdi
    rax = t91;

    // 0x142320c96: mov rcx, rax
    rcx = v4717;

    // 0x142320c99: shr rcx, 0x3c
    rcx = t92;

    // 0x142320c9d: mov rbx, rax
    rbx = v4717;

    // 0x142320ca0: shr rbx, 0x20
    rbx = t93;

    // 0x142320ca4: shr rbx, cl
    rbx = t94;

    // 0x142320cb1: xor rcx, r15
    rcx = t95;

    // 0x142320cb4: xor rbx, rax
    rbx = t96;

    // 0x142320cb7: imul rbx, rdi
    rbx = t97;

    // 0x142320cbb: xor rbx, r9
    rbx = t98;

    // 0x142320cc8: xor rdx, rbx
    rdx = t99;

    // 0x142320ccb: or rdx, rcx
    rdx = t100;

    // 0x142320cd8: xor rsi, rdi
    rsi = t101;

    // 0x142320cdb: imul rsi, rdi
    rsi = t102;

    // 0x142320cdf: mov rcx, rsi
    rcx = v4798;

    // 0x142320ce2: shr rcx, 0x3c
    rcx = t103;

    // 0x142320ce6: mov r15, rsi
    r15 = v4798;

    // 0x142320ce9: shr r15, 0x20
    r15 = t104;

    // 0x142320ced: shr r15, cl
    r15 = t105;

    // 0x142320cf0: xor r15, rsi
    r15 = t106;

    // 0x142320cf3: imul r15, rdi
    r15 = t107;

    // 0x142320cf7: xor r15, r9
    r15 = t108;

    // 0x142320d04: xor rcx, r15
    rcx = t109;

    // 0x142320d07: mov r9, qword ptr [rbp - 0x28]
    r9 = v2996;

    // 0x142320d0b: mov rax, qword ptr [rbp - 0x18]
    rax = v2844;

    // 0x142320d18: mov r8, r13
    r8 = v3674;

    // 0x142320d1e: lea rdi, [r10 + r14]
    rdi = t110;

    // 0x142320d22: add rdi, r11
    rdi = v4880;

    // 0x142320d2f: sub rax, rdi
    rax = t111;

    // 0x142320d3c: or rcx, rdx
    rcx = t112;

    // 0x142320d3f: setne bl
    rbx = t113;

    // 0x142320d48: add rdi, rax
    rdi = v4882;

    // 0x142320d4b: sub r12, rdi
    r12 = t114;

    // 0x142320d4e: add r10, qword ptr [rbp - 0x58]
    r10 = t115;

    // 0x142320d52: add r10, r14
    r10 = t116;

    // 0x142320d55: add r10, r11
    r10 = v4955;

    // 0x142320d58: add r10, rax
    r10 = v4963;

    // 0x142320d65: add rax, r10
    rax = t117;

    // 0x142320d6c: mov r10, rcx
    r10 = v4924;

    // 0x142320d73: add rax, r12
    rax = v4981;

    // 0x142320d76: mov r9, rax
    r9 = v5006;

    // 0x142320d8a: mov rax, qword ptr [rbp - 0x20]
    rax = v3539;

    // 0x142320d8e: sub rax, rcx
    rax = t118;

    // 0x142320d9b: add rdx, rax
    rdx = t119;

    // 0x142320db5: mov rcx, r13
    rcx = v3674;

    // 0x142320de0: or rdi, r10
    rdi = v5121;

    // 0x142320de3: imul rdx, rdi
    rdx = v5048;

    // 0x142320de7: add rax, rdx
    rax = t120;

    // 0x142320dea: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x142320df5: mov rax, qword ptr [rbp - 0x80]
    rax = v3552;

    // 0x142320df9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3593;

    // 0x142320e00: sub rax, rcx
    rax = v5171;

    // 0x142320e03: imul rax, rdi
    rax = v5175;

    // 0x142320e07: add rax, rcx
    rax = v5183;

    // 0x142320e12: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2805;

    // 0x142320e19: sub r10, qword ptr [rbp - 0x50]
    r10 = t121;

    // 0x142320e1d: mov r13, qword ptr [rbp - 0x88]
    r13 = v3965;

    // 0x142320e24: or r13, qword ptr [rbp - 0x48]
    r13 = t122;

    // 0x142320e28: mov r12, qword ptr [rbp - 0x70]
    r12 = v4518;

    // 0x142320e2c: mov rax, r12
    rax = v5227;

    // 0x142320e2f: or rax, qword ptr [rbp - 0x40]
    rax = v4362;

    // 0x142320e44: imul rbx, r13
    rbx = t123;

    // 0x142320e52: lea rdx, [rbx + rsi]
    rdx = t124;

    // 0x142320e56: imul rdx, rax
    rdx = v5254;

    // 0x142320e5e: mov r11, rax
    r11 = v5231;

    // 0x142320e61: mov r8, qword ptr [rbp - 0x38]
    r8 = v3554;

    // 0x142320e65: imul r11, r8
    r11 = v5273;

    // 0x142320e73: imul r14, r11
    r14 = t125;

    // 0x142320e77: sub r14, r8
    r14 = t126;

    // 0x142320e7a: lea rax, [r14 + r9]
    rax = v5285;

    // 0x142320e7e: mov rsi, r9
    rsi = v5206;

    // 0x142320e85: sub rbx, rdx
    rbx = t127;

    // 0x142320e92: add rdx, rbx
    rdx = t128;

    // 0x142320e99: mov r9, qword ptr [rbp - 0x40]
    r9 = v4362;

    // 0x142320e9d: or r15, r9
    r15 = v5323;

    // 0x142320ea0: or r15, r12
    r15 = v5325;

    // 0x142320ea3: or r15, r13
    r15 = t129;

    // 0x142320ea6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4924;

    // 0x142320eaa: or r15, rcx
    r15 = v5339;

    // 0x142320ead: imul r15, r10
    r15 = t130;

    // 0x142320eb1: add r15, qword ptr [rbp - 0x50]
    r15 = t131;

    // 0x142320eb5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2673;

    // 0x142320eca: imul r11, r15
    r11 = t132;

    // 0x142320ed5: add r15, r14
    r15 = v5285;

    // 0x142320ed8: add r11, r8
    r11 = t133;

    // 0x142320edb: sub r15, rax
    r15 = v5397;

    // 0x142320ede: add r11, rax
    r11 = v5405;

    // 0x142320ee1: mov r14, rcx
    r14 = v5346;

    // 0x142320ee8: add r11, r15
    r11 = v5421;

    // 0x142320eeb: mov r15, r10
    r15 = v5367;

    // 0x142320ef5: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3185;

    // 0x142320efc: mov rax, qword ptr [rbp - 0x18]
    rax = v5070;

    // 0x142320f03: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3567;

    // 0x142320f0a: sub r10, rax
    r10 = t134;

    // 0x142320f0d: mov rcx, rax
    rcx = v5460;

    // 0x142320f1a: add rax, r10
    rax = t135;

    // 0x142320f1d: imul rax, rdi
    rax = v5482;

    // 0x142320f2e: add rdi, rax
    rdi = t136;

    // 0x142320f38: mov r10, qword ptr [rbp - 0x58]
    r10 = v3526;

    // 0x142320f3c: mov rax, r10
    rax = v5523;

    // 0x142320f3f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5090;

    // 0x142320f53: imul r9, rsi
    r9 = v5539;

    // 0x142320f75: sub rsi, rdi
    rsi = v5581;

    // 0x142320f78: add r9, rdi
    r9 = v5589;

    // 0x142320f8c: add rax, rsi
    rax = v5615;

    // 0x142320f8f: mov r12, r15
    r12 = v5443;

    // 0x142320fa3: add rax, qword ptr [rbp - 0x90]
    rax = t137;

    // 0x142320faa: imul rax, qword ptr [rbp - 0x48]
    rax = t138;

    // 0x142320fbf: add rsi, rax
    rsi = t139;

    // 0x142320fd3: imul rax, r13
    rax = t140;

    // 0x142320fd7: sub rbx, rdx
    rbx = v5301;

    // 0x142320fe4: add rbx, rcx
    rbx = t141;

    // 0x142320feb: add rax, r8
    rax = t142;

    // 0x142320fee: add rax, qword ptr [rbp - 0x10]
    rax = t143;

    // 0x142320ff2: add rax, rdx
    rax = v5735;

    // 0x142320ff5: add rax, rbx
    rax = v5743;

    // 0x142321002: add rcx, rax
    rcx = t144;

    // 0x142321005: add rcx, qword ptr [rbp - 0x28]
    rcx = t145;

    // 0x142321010: pop rbp
    rbp = v2057;

    // 0x140097e5f: mov rbp, rsp
    rbp = v5790;

    // 0x140097e66: mov rax, qword ptr [r12]
    rax = v5014;

    // 0x140097e6e: mov r14, qword ptr [r12 + 8]
    r14 = v5139;

    // 0x140097e73: mov rdi, qword ptr [r12 + 0x88]
    rdi = v5359;

    // 0x140097e7f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140097e87: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140097e93: mov r11, qword ptr [r12 + 0x198]
    r11 = v5627;

    // 0x140097ed1: mov rcx, rax
    rcx = v5840;

    // 0x140097ee7: mov r9, qword ptr [r12 + 0x158]
    r9 = v5435;

    // 0x140097ef7: mov rdx, qword ptr [r12 + 0x170]
    rdx = v5504;

    // 0x140097f2c: mov r9, r10
    r9 = v5899;

    // 0x140097f5a: mov r10, rdi
    r10 = v6035;

    // 0x140097f72: mov rbx, r9
    rbx = v6012;

    // 0x140097f8f: mov rdx, r8
    rdx = v5842;

    // 0x140097faf: add rsi, r8
    rsi = v6131;

    // 0x140097fbf: mov r8, r10
    r8 = v6044;

    // 0x140097fea: add r8, r9
    r8 = v6205;

    // 0x140098008: mov rdi, rbx
    rdi = v6071;

    // 0x140098025: add rsi, r8
    rsi = v6271;

    // 0x14009806e: add r12, rdx
    r12 = v6346;

    // 0x14009808e: mov r15, rcx
    r15 = v6385;

    // 0x14009809b: mov rdx, rsi
    rdx = v6289;

    // 0x14009809e: xor rdx, rax
    rdx = v6395;

    // 0x1400980a5: mov rcx, rdx
    rcx = v6406;

    // 0x1400980ac: mov rdi, rdx
    rdi = v6406;

    // 0x1400980c3: mov rbx, rsi
    rbx = v6289;

    // 0x1400980c6: xor rbx, r8
    rbx = v6442;

    // 0x1400980cd: mov rcx, rbx
    rcx = v6453;

    // 0x1400980d4: mov rdx, rbx
    rdx = v6453;

    // 0x1400980f6: mov rax, rsi
    rax = v6289;

    // 0x1400980f9: mov r9, rsi
    r9 = v6289;

    // 0x1400980fc: xor rax, r8
    rax = v6504;

    // 0x140098103: mov rcx, rax
    rcx = v6517;

    // 0x14009810a: mov rbx, rax
    rbx = v6517;

    // 0x140098142: mov r8, r9
    r8 = v6508;

    // 0x140098149: xor r8, rdi
    r8 = v6583;

    // 0x140098150: mov rcx, r8
    rcx = v6605;

    // 0x140098157: mov rbx, r8
    rbx = v6605;

    // 0x140098192: mov rdi, r9
    rdi = v6508;

    // 0x140098195: xor rdi, rax
    rdi = v6692;

    // 0x14009819c: mov rcx, rdi
    rcx = v6703;

    // 0x1400981a3: mov r8, rdi
    r8 = v6703;

    // 0x1400981d5: mov r9, r14
    r9 = v5825;

    // 0x1400981d8: mov rdx, r14
    rdx = v5825;

    // 0x1400981db: xor rdx, rax
    rdx = t146;

    // 0x1400981de: imul rdx, rax
    rdx = t147;

    // 0x1400981e2: mov rcx, rdx
    rcx = v6782;

    // 0x1400981e5: shr rcx, 0x3c
    rcx = t148;

    // 0x1400981e9: mov r8, rdx
    r8 = v6782;

    // 0x1400981ec: shr r8, 0x20
    r8 = t149;

    // 0x1400981f0: shr r8, cl
    r8 = t150;

    // 0x1400981fa: xor r8, rdx
    r8 = t151;

    // 0x1400981fd: imul r8, rax
    r8 = t152;

    // 0x14009820b: mov rsi, r14
    rsi = v5825;

    // 0x14009820e: xor rsi, rax
    rsi = t153;

    // 0x140098211: imul rsi, rax
    rsi = t154;

    // 0x140098215: mov rcx, rsi
    rcx = v6844;

    // 0x140098218: shr rcx, 0x3c
    rcx = t155;

    // 0x14009821c: mov rdi, rsi
    rdi = v6844;

    // 0x14009821f: shr rdi, 0x20
    rdi = t156;

    // 0x140098223: shr rdi, cl
    rdi = t157;

    // 0x140098226: xor rdi, rsi
    rdi = t158;

    // 0x140098229: imul rdi, rax
    rdi = t159;

    // 0x14009822d: xor r8, rdi
    r8 = t160;

    // 0x14009823a: mov rsi, r14
    rsi = v5825;

    // 0x14009823d: xor rsi, rax
    rsi = t161;

    // 0x140098240: imul rsi, rax
    rsi = t162;

    // 0x140098244: mov rcx, rsi
    rcx = v6902;

    // 0x140098247: shr rcx, 0x3c
    rcx = t163;

    // 0x14009824b: mov rbx, rsi
    rbx = v6902;

    // 0x14009824e: shr rbx, 0x20
    rbx = t164;

    // 0x140098252: shr rbx, cl
    rbx = t165;

    // 0x14009825f: xor rcx, r8
    rcx = t166;

    // 0x140098262: xor rbx, rsi
    rbx = t167;

    // 0x140098265: imul rbx, rax
    rbx = t168;

    // 0x140098269: xor rbx, rdi
    rbx = t169;

    // 0x140098276: xor rsi, rbx
    rsi = t170;

    // 0x140098289: sub rdx, r10
    rdx = v6976;

    // 0x140098297: or rsi, rcx
    rsi = t171;

    // 0x14009829a: sete bl
    rbx = t172;

    // 0x1400982a7: mov r15, r14
    r15 = v5825;

    // 0x1400982aa: xor r15, rsi
    r15 = t173;

    // 0x1400982ad: imul r15, rsi
    r15 = t174;

    // 0x1400982b1: mov rcx, r15
    rcx = v7018;

    // 0x1400982b4: shr rcx, 0x3c
    rcx = t175;

    // 0x1400982b8: mov r14, r15
    r14 = v7018;

    // 0x1400982bb: shr r14, 0x20
    r14 = t176;

    // 0x1400982bf: shr r14, cl
    r14 = t177;

    // 0x1400982d8: mov r12, qword ptr [rbp - 0x20]
    r12 = v6661;

    // 0x1400982e0: xor r14, r15
    r14 = t178;

    // 0x1400982e3: imul r14, rsi
    r14 = t179;

    // 0x1400982ea: xor r14, rdi
    r14 = t180;

    // 0x1400982fc: sete sil
    rsi = t181;

    // 0x140098310: mov r14, r9
    r14 = v6771;

    // 0x140098313: xor r14, rbx
    r14 = t182;

    // 0x140098316: imul r14, rbx
    r14 = t183;

    // 0x14009831a: mov rcx, r14
    rcx = v7141;

    // 0x14009831d: shr rcx, 0x3c
    rcx = t184;

    // 0x140098321: mov r9, r14
    r9 = v7141;

    // 0x140098324: shr r9, 0x20
    r9 = t185;

    // 0x140098328: shr r9, cl
    r9 = t186;

    // 0x14009832b: xor r9, r14
    r9 = t187;

    // 0x14009832e: imul r9, rbx
    r9 = t188;

    // 0x140098332: xor r9, rdi
    r9 = t189;

    // 0x140098335: mov rcx, r9
    rcx = v7181;

    // 0x140098338: sub rcx, r10
    rcx = v7188;

    // 0x14009833b: sub rcx, rdx
    rcx = v7190;

    // 0x140098348: add rbx, rcx
    rbx = t190;

    // 0x14009834b: mov r14, qword ptr [rbp - 0x38]
    r14 = v5812;

    // 0x14009834f: lea rcx, [r10 + r14]
    rcx = v7216;

    // 0x140098353: add rdx, rcx
    rdx = v7218;

    // 0x140098360: add r13, rdx
    r13 = t191;

    // 0x140098367: add r13, rbx
    r13 = v7230;

    // 0x14009837f: mov r11, qword ptr [rbp - 0x48]
    r11 = v5827;

    // 0x140098383: mov r15, qword ptr [rbp - 0x50]
    r15 = v5946;

    // 0x140098387: sub r11, r15
    r11 = t192;

    // 0x140098390: or rdi, rsi
    rdi = v7284;

    // 0x140098393: imul rdi, r11
    rdi = v7274;

    // 0x140098397: add rdi, r15
    rdi = t193;

    // 0x14009839a: mov r12, qword ptr [rbp - 0x30]
    r12 = v5635;

    // 0x1400983aa: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5929;

    // 0x1400983ae: imul edi, ebx, 0x48245f87
    rdi = t194;

    // 0x1400983b4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6158;

    // 0x1400983b8: sub rdx, rdi
    rdx = t195;

    // 0x1400983c5: add rdx, r11
    rdx = t196;

    // 0x1400983c8: mov r11, rsi
    r11 = v7123;

    // 0x1400983cb: or r11, r8
    r11 = v6969;

    // 0x1400983d2: add rdx, rdi
    rdx = v7337;

    // 0x1400983dd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6508;

    // 0x1400983e1: sub rbx, rdi
    rbx = v7334;

    // 0x1400983e8: add rbx, rdi
    rbx = v7393;

    // 0x1400983fd: mov r10, qword ptr [rbp - 0x10]
    r10 = v7049;

    // 0x140098401: sub rdi, r10
    rdi = v7426;

    // 0x140098408: add rdi, r10
    rdi = v7428;

    // 0x140098413: add r9, r14
    r9 = t197;

    // 0x140098416: sub r9, rax
    r9 = t198;

    // 0x140098423: add rdi, r9
    rdi = t199;

    // 0x140098437: add r9, rdi
    r9 = v7489;

    // 0x14009844c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5842;

    // 0x140098453: add rax, rcx
    rax = t200;

    // 0x140098484: add rcx, r8
    rcx = v7563;

    // 0x14009848b: add rax, rdi
    rax = v7522;

    // 0x14009848e: add rax, rcx
    rax = v7577;

    // 0x14009849e: add rcx, r13
    rcx = t201;

    // 0x1400984a5: pop rbp
    rbp = v5785;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7501;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7532;

    // 0x14038d65a: mov rsp, r12
    rsp = v7310;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;
    zmm0 = t211;

    // 0x14038d691: mov r12, rsp
    r12 = v8431;

    // 0x14231c695: mov rax, qword ptr [r12]
    rax = v7242;

    // 0x14231c6a3: add rcx, rax
    rcx = t212;

    // 0x14231c6b4: add rdx, rax
    rdx = t213;

    // 0x14231c6bf: add rcx, qword ptr [r12 + 0xc0]
    rcx = t214;

    // 0x14231c6d1: add rax, rcx
    rax = t215;

    // 0x142320641: mov rbp, rsp
    rbp = v8523;

    // 0x14232064b: mov r8, qword ptr [r12 + 0x88]
    r8 = v7302;

    // 0x14232065b: mov r10, qword ptr [r12 + 0xf0]
    r10 = t216;

    // 0x142320663: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v8484;

    // 0x14232068c: seta r13b
    r13 = t217;

    // 0x142320695: mov esi, r8d
    rsi = t218;

    // 0x142320698: and esi, edx
    rsi = t219;

    // 0x14232069a: lea eax, [r8 + 0x18]
    rax = t220;

    // 0x14232069e: and eax, edx
    rax = t221;

    // 0x1423206a0: mov rdi, r8
    rdi = v8545;

    // 0x1423206aa: shr rdi, 0x1d
    rdi = t222;

    // 0x1423206ae: mov ebx, edi
    rbx = t223;

    // 0x1423206b0: and ebx, edx
    rbx = t224;

    // 0x1423206b4: adc edi, 0
    rdi = t225;

    // 0x1423206b7: and edx, edi
    rdx = t226;

    // 0x1423206b9: shl rdi, 0x1d
    rdi = t227;

    // 0x1423206bd: or rax, rdi
    rax = t228;

    // 0x1423206c0: mov rsi, r8
    rsi = v8545;

    // 0x1423206c3: shr rsi, 0x3a
    rsi = t229;

    // 0x1423206c9: adc sil, 0
    rsi = t230;

    // 0x1423206cd: movzx edx, sil
    rdx = t231;

    // 0x1423206d1: shl rdx, 0x3a
    rdx = t232;

    // 0x1423206df: and rsi, rax
    rsi = t233;

    // 0x1423206e2: or rsi, rdx
    rsi = t234;

    // 0x1423206ec: mov edi, r10d
    rdi = t235;

    // 0x1423206ef: shr edi, 0x1f
    rdi = t236;

    // 0x1423206f9: sub rdx, rsi
    rdx = t237;

    // 0x1423206fc: sub rsi, rax
    rsi = t238;

    // 0x1423206ff: imul rdx, rdi
    rdx = t239;

    // 0x142320703: mov r9, rdi
    r9 = v8738;

    // 0x14232070a: add rdx, rsi
    rdx = t240;

    // 0x14232071b: xor rsi, r11
    rsi = t241;

    // 0x14232071e: lea rdi, [rsi + rcx]
    rdi = t242;

    // 0x142320722: neg rdi
    rdi = t243;

    // 0x142320725: lea r8, [rdi + rbp]
    r8 = t244;

    // 0x142320729: add r8, -0xb8
    r8 = t245;

    // 0x14232073a: add rdi, r8
    rdi = t246;

    // 0x14232073d: mov r8, r10
    r8 = v8549;

    // 0x142320740: mov rbx, r10
    rbx = v8549;

    // 0x142320743: imul rdi, r9
    rdi = t247;

    // 0x14232074a: add rcx, rsi
    rcx = t248;

    // 0x142320757: add rsi, rcx
    rsi = t249;

    // 0x14232075a: add rsi, rdi
    rsi = t250;

    // 0x142320767: xor r8, r9
    r8 = t251;

    // 0x14232076a: imul r8, r9
    r8 = t252;

    // 0x14232076e: mov rcx, r8
    rcx = v8889;

    // 0x142320771: shr rcx, 0x3c
    rcx = t253;

    // 0x142320775: mov r10, r8
    r10 = v8889;

    // 0x142320778: shr r10, 0x20
    r10 = t254;

    // 0x14232077c: shr r10, cl
    r10 = t255;

    // 0x142320789: xor rcx, r11
    rcx = t256;

    // 0x1423207a8: add rdi, rcx
    rdi = t257;

    // 0x1423207ab: xor r10, r8
    r10 = t258;

    // 0x1423207ae: imul r10, r9
    r10 = t259;

    // 0x1423207b2: mov r9, rbx
    r9 = v8840;

    // 0x1423207bf: xor r9, r11
    r9 = t260;

    // 0x1423207c2: imul r9, r11
    r9 = t261;

    // 0x1423207c6: mov rcx, r9
    rcx = v8980;

    // 0x1423207c9: shr rcx, 0x3c
    rcx = t262;

    // 0x1423207cd: mov r8, r9
    r8 = v8980;

    // 0x1423207d0: shr r8, 0x20
    r8 = t263;

    // 0x1423207d4: shr r8, cl
    r8 = t264;

    // 0x1423207d7: xor r8, r9
    r8 = t265;

    // 0x1423207da: imul r8, r11
    r8 = t266;

    // 0x1423207de: xor r10, r8
    r10 = t267;

    // 0x1423207e1: mov r14, rbx
    r14 = v8840;

    // 0x1423207ee: xor r14, r15
    r14 = t268;

    // 0x1423207f1: imul r14, r15
    r14 = t269;

    // 0x1423207f5: mov rcx, r14
    rcx = v9038;

    // 0x1423207f8: shr rcx, 0x3c
    rcx = t270;

    // 0x1423207fc: mov r11, r14
    r11 = v9038;

    // 0x1423207ff: shr r11, 0x20
    r11 = t271;

    // 0x142320803: shr r11, cl
    r11 = t272;

    // 0x142320810: add r9, r10
    r9 = t273;

    // 0x142320813: xor r11, r14
    r11 = t274;

    // 0x142320816: imul r11, r15
    r11 = t275;

    // 0x14232081a: xor r11, r8
    r11 = t276;

    // 0x14232081d: mov r10, rbx
    r10 = v8840;

    // 0x14232082e: xor r10, r14
    r10 = t277;

    // 0x142320831: imul r10, r14
    r10 = t278;

    // 0x142320835: mov rcx, r10
    rcx = v9117;

    // 0x142320838: shr rcx, 0x3c
    rcx = t279;

    // 0x14232083c: mov r15, r10
    r15 = v9117;

    // 0x14232083f: shr r15, 0x20
    r15 = t280;

    // 0x142320843: shr r15, cl
    r15 = t281;

    // 0x142320850: xor rcx, r11
    rcx = t282;

    // 0x142320853: xor r15, r10
    r15 = t283;

    // 0x142320856: imul r15, r14
    r15 = t284;

    // 0x14232085a: xor r15, r8
    r15 = t285;

    // 0x142320867: xor r11, r15
    r11 = t286;

    // 0x14232086e: imul rdx, r13
    rdx = t287;

    // 0x142320872: imul rsi, r13
    rsi = t288;

    // 0x142320879: or r11, rcx
    r11 = t289;

    // 0x14232087c: sete r10b
    r10 = t290;

    // 0x142320880: mov r11, rbx
    r11 = v8840;

    // 0x14232088d: xor r11, r14
    r11 = t291;

    // 0x142320890: imul r11, r14
    r11 = t292;

    // 0x142320894: mov rcx, r11
    rcx = v9228;

    // 0x142320897: shr rcx, 0x3c
    rcx = t293;

    // 0x14232089b: mov r15, r11
    r15 = v9228;

    // 0x14232089e: shr r15, 0x20
    r15 = t294;

    // 0x1423208a2: shr r15, cl
    r15 = t295;

    // 0x1423208a9: mov rcx, qword ptr [r12]
    rcx = v8463;

    // 0x1423208b1: mov rcx, qword ptr [r12 + 8]
    rcx = v5139;

    // 0x1423208ba: mov rbx, qword ptr [r12 + 0x30]
    rbx = v5187;

    // 0x1423208cb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5504;

    // 0x1423208e6: mov rcx, qword ptr [rdx + rax]
    rcx = v4518;

    // 0x1423208f5: xor r15, r11
    r15 = t296;

    // 0x1423208f8: imul r15, r14
    r15 = t297;

    // 0x1423208fc: xor r15, r8
    r15 = t298;

    // 0x14232090e: sete al
    rax = t299;

    // 0x142320911: and eax, r10d
    rax = t300;

    // 0x142320914: imul rax, r9
    rax = t301;

    // 0x142320924: mov r13, qword ptr [rbp - 0x68]
    r13 = v8551;

    // 0x14232092b: seta dl
    rdx = t302;

    // 0x142320938: mov r8, rbx
    r8 = v9294;

    // 0x14232093b: xor r8, rdi
    r8 = t303;

    // 0x14232093e: imul r8, rdi
    r8 = t304;

    // 0x142320942: mov rcx, r8
    rcx = v9440;

    // 0x142320945: shr rcx, 0x3c
    rcx = t305;

    // 0x142320949: mov rsi, r8
    rsi = v9440;

    // 0x14232094c: shr rsi, 0x20
    rsi = t306;

    // 0x142320950: shr rsi, cl
    rsi = t307;

    // 0x14232095d: mov r10, rbx
    r10 = v9294;

    // 0x142320960: xor r10, r9
    r10 = t308;

    // 0x142320963: imul r10, r9
    r10 = t309;

    // 0x142320967: mov rcx, r10
    rcx = v9480;

    // 0x14232096a: shr rcx, 0x3c
    rcx = t310;

    // 0x14232096e: mov r11, r10
    r11 = v9480;

    // 0x142320971: shr r11, 0x20
    r11 = t311;

    // 0x142320975: shr r11, cl
    r11 = t312;

    // 0x142320978: xor rsi, r8
    rsi = t313;

    // 0x14232097b: imul rsi, rdi
    rsi = t314;

    // 0x14232097f: xor r11, r10
    r11 = t315;

    // 0x142320982: imul r11, r9
    r11 = t316;

    // 0x142320986: xor r11, rsi
    r11 = t317;

    // 0x142320993: xor rdi, r11
    rdi = t318;

    // 0x1423209a0: mov r9, rbx
    r9 = v9294;

    // 0x1423209a3: xor r9, r8
    r9 = t319;

    // 0x1423209a6: imul r9, r8
    r9 = t320;

    // 0x1423209aa: mov rcx, r9
    rcx = v9558;

    // 0x1423209ad: shr rcx, 0x3c
    rcx = t321;

    // 0x1423209b1: mov r10, r9
    r10 = v9558;

    // 0x1423209b4: shr r10, 0x20
    r10 = t322;

    // 0x1423209b8: shr r10, cl
    r10 = t323;

    // 0x1423209bb: xor r10, r9
    r10 = t324;

    // 0x1423209be: imul r10, r8
    r10 = t325;

    // 0x1423209c2: xor r10, rsi
    r10 = t326;

    // 0x1423209cf: xor r8, r10
    r8 = t327;

    // 0x1423209dc: mov r10, rbx
    r10 = v9294;

    // 0x1423209e3: xor r10, r9
    r10 = t328;

    // 0x1423209e6: imul r10, r9
    r10 = t329;

    // 0x1423209ea: mov rcx, r10
    rcx = v9636;

    // 0x1423209ed: shr rcx, 0x3c
    rcx = t330;

    // 0x1423209f1: mov r11, r10
    r11 = v9636;

    // 0x1423209f4: shr r11, 0x20
    r11 = t331;

    // 0x1423209f8: shr r11, cl
    r11 = t332;

    // 0x1423209fb: or r8, rdi
    r8 = t333;

    // 0x1423209fe: xor r11, r10
    r11 = t334;

    // 0x142320a01: imul r11, r9
    r11 = t335;

    // 0x142320a05: xor r11, rsi
    r11 = t336;

    // 0x142320a12: xor rcx, r11
    rcx = t337;

    // 0x142320a15: mov edi, r13d
    rdi = t338;

    // 0x142320a18: and edi, edx
    rdi = t339;

    // 0x142320a1a: movzx r9d, dil
    r9 = t340;

    // 0x142320a2f: sub rdi, rax
    rdi = t341;

    // 0x142320a32: imul rdi, r9
    rdi = t342;

    // 0x142320a39: or rcx, r8
    rcx = t343;

    // 0x142320a3c: sete r9b
    r9 = t344;

    // 0x142320a40: mov r10, r9
    r10 = v9753;

    // 0x142320a4d: mov r9, rbx
    r9 = v9294;

    // 0x142320a50: xor r9, r8
    r9 = t345;

    // 0x142320a53: imul r9, r8
    r9 = t346;

    // 0x142320a57: mov rcx, r9
    rcx = v9768;

    // 0x142320a5a: shr rcx, 0x3c
    rcx = t347;

    // 0x142320a5e: mov r11, r9
    r11 = v9768;

    // 0x142320a61: shr r11, 0x20
    r11 = t348;

    // 0x142320a65: shr r11, cl
    r11 = t349;

    // 0x142320a68: mov rcx, r10
    rcx = v9755;

    // 0x142320a6b: and ecx, edx
    rcx = t350;

    // 0x142320a71: xor r11, r9
    r11 = t351;

    // 0x142320a74: imul r11, r8
    r11 = t352;

    // 0x142320a78: xor r11, rsi
    r11 = t353;

    // 0x142320a82: add rdi, rax
    rdi = t354;

    // 0x142320a85: mov rax, r11
    rax = v9829;

    // 0x142320a88: sub rax, rdi
    rax = t355;

    // 0x142320a95: add r10, rax
    r10 = t356;

    // 0x142320a98: imul r10, rcx
    r10 = t357;

    // 0x142320aa9: seta bl
    rbx = t358;

    // 0x142320aac: add r10, rdi
    r10 = t359;

    // 0x142320aaf: mov rax, qword ptr [rbp - 0x10]
    rax = v8840;

    // 0x142320ab3: mov r8, rax
    r8 = v9899;

    // 0x142320ac0: xor r8, rdi
    r8 = t360;

    // 0x142320ac3: imul r8, rdi
    r8 = t361;

    // 0x142320ac7: mov rcx, r8
    rcx = v9912;

    // 0x142320aca: shr rcx, 0x3c
    rcx = t362;

    // 0x142320ace: mov rsi, r8
    rsi = v9912;

    // 0x142320ad1: shr rsi, 0x20
    rsi = t363;

    // 0x142320ad5: shr rsi, cl
    rsi = t364;

    // 0x142320ad8: xor rsi, r8
    rsi = t365;

    // 0x142320adb: mov r8, rax
    r8 = v9899;

    // 0x142320ade: mov rdx, rax
    rdx = v9899;

    // 0x142320aeb: xor r8, r9
    r8 = t366;

    // 0x142320aee: imul r8, r9
    r8 = t367;

    // 0x142320af2: mov rcx, r8
    rcx = v9961;

    // 0x142320af5: shr rcx, 0x3c
    rcx = t368;

    // 0x142320af9: mov r15, r8
    r15 = v9961;

    // 0x142320afc: shr r15, 0x20
    r15 = t369;

    // 0x142320b00: shr r15, cl
    r15 = t370;

    // 0x142320b03: imul rsi, rdi
    rsi = t371;

    // 0x142320b07: xor r15, r8
    r15 = t372;

    // 0x142320b0a: imul r15, r9
    r15 = t373;

    // 0x142320b0e: xor rsi, r15
    rsi = t374;

    // 0x142320b11: mov rdi, rax
    rdi = v9899;

    // 0x142320b1e: xor rdi, r8
    rdi = t375;

    // 0x142320b21: imul rdi, r8
    rdi = t376;

    // 0x142320b25: mov rcx, rdi
    rcx = v10023;

    // 0x142320b28: shr rcx, 0x3c
    rcx = t377;

    // 0x142320b2c: mov r9, rdi
    r9 = v10023;

    // 0x142320b2f: shr r9, 0x20
    r9 = t378;

    // 0x142320b33: shr r9, cl
    r9 = t379;

    // 0x142320b40: xor rcx, rsi
    rcx = t380;

    // 0x142320b43: xor r9, rdi
    r9 = t381;

    // 0x142320b46: imul r9, r8
    r9 = t382;

    // 0x142320b4a: xor r9, r15
    r9 = t383;

    // 0x142320b57: xor rsi, r9
    rsi = t384;

    // 0x142320b5a: mov r8d, r13d
    r8 = t385;

    // 0x142320b5d: and r8b, bl
    r8 = t386;

    // 0x142320b6a: mov r14, r12
    r14 = v10098;

    // 0x142320b6d: sub r14, r10
    r14 = t387;

    // 0x142320b70: movzx eax, r8b
    rax = t388;

    // 0x142320b78: imul r14, rax
    r14 = t389;

    // 0x142320b7c: or rsi, rcx
    rsi = t390;

    // 0x142320b7f: sete r9b
    r9 = t391;

    // 0x142320b83: mov rdi, rdx
    rdi = v9950;

    // 0x142320b86: mov rax, rdx
    rax = v9950;

    // 0x142320b93: xor rax, r8
    rax = t392;

    // 0x142320b96: imul rax, r8
    rax = t393;

    // 0x142320b9a: mov rcx, rax
    rcx = v10151;

    // 0x142320b9d: shr rcx, 0x3c
    rcx = t394;

    // 0x142320ba1: mov rsi, rax
    rsi = v10151;

    // 0x142320ba4: shr rsi, 0x20
    rsi = t395;

    // 0x142320ba8: shr rsi, cl
    rsi = t396;

    // 0x142320bab: xor rsi, rax
    rsi = t397;

    // 0x142320bae: imul rsi, r8
    rsi = t398;

    // 0x142320bb2: and r9b, bl
    r9 = t399;

    // 0x142320bb5: xor rsi, r15
    rsi = t400;

    // 0x142320bc7: sete cl
    rcx = t401;

    // 0x142320bca: mov rdx, rcx
    rdx = v10222;

    // 0x142320bcd: mov rax, rdi
    rax = v10138;

    // 0x142320bda: xor rax, rsi
    rax = t402;

    // 0x142320bdd: imul rax, rsi
    rax = t403;

    // 0x142320be1: mov rcx, rax
    rcx = v10237;

    // 0x142320be4: shr rcx, 0x3c
    rcx = t404;

    // 0x142320be8: mov rdi, rax
    rdi = v10237;

    // 0x142320beb: shr rdi, 0x20
    rdi = t405;

    // 0x142320bef: shr rdi, cl
    rdi = t406;

    // 0x142320bf2: movzx ecx, r9b
    rcx = t407;

    // 0x142320bf6: and edx, ecx
    rdx = t408;

    // 0x142320bf8: mov r8, rdx
    r8 = v10271;

    // 0x142320bff: xor rdi, rax
    rdi = t409;

    // 0x142320c02: imul rdi, rsi
    rdi = t410;

    // 0x142320c06: xor rdi, r15
    rdi = t411;

    // 0x142320c0d: mov rax, rdi
    rax = v10302;

    // 0x142320c10: sub rax, r10
    rax = t412;

    // 0x142320c13: sub rax, r14
    rax = t413;

    // 0x142320c20: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9296;

    // 0x142320c24: mov rbx, rsi
    rbx = v10340;

    // 0x142320c27: xor rbx, r9
    rbx = v10338;

    // 0x142320c2e: mov rcx, rbx
    rcx = v10351;

    // 0x142320c35: mov r15, rbx
    r15 = v10351;

    // 0x142320c49: add r11, rax
    r11 = t414;

    // 0x142320c5d: mov rbx, rsi
    rbx = v10340;

    // 0x142320c60: xor rbx, rax
    rbx = v10401;

    // 0x142320c67: mov rcx, rbx
    rcx = v10412;

    // 0x142320c6e: mov r9, rbx
    r9 = v10412;

    // 0x142320c8c: mov rax, rsi
    rax = v10340;

    // 0x142320c8f: xor rax, rdi
    rax = v10459;

    // 0x142320c96: mov rcx, rax
    rcx = v10470;

    // 0x142320c9d: mov rbx, rax
    rbx = v10470;

    // 0x142320cd8: xor rsi, rdi
    rsi = v10542;

    // 0x142320cdf: mov rcx, rsi
    rcx = v10551;

    // 0x142320ce6: mov r15, rsi
    r15 = v10551;

    // 0x142320d07: mov r9, qword ptr [rbp - 0x28]
    r9 = v8738;

    // 0x142320d0b: mov rax, qword ptr [rbp - 0x18]
    rax = v8584;

    // 0x142320d0f: and r9b, al
    r9 = t415;

    // 0x142320d12: mov ebx, eax
    rbx = t416;

    // 0x142320d14: imul r11, r8
    r11 = t417;

    // 0x142320d18: mov r8, r13
    r8 = v9417;

    // 0x142320d1b: and bl, r8b
    rbx = t418;

    // 0x142320d1e: lea rdi, [r10 + r14]
    rdi = t419;

    // 0x142320d22: add rdi, r11
    rdi = t420;

    // 0x142320d2f: sub rax, rdi
    rax = t421;

    // 0x142320d32: movzx r15d, bl
    r15 = t422;

    // 0x142320d36: imul rax, r15
    rax = t423;

    // 0x142320d42: movzx ecx, r9b
    rcx = t424;

    // 0x142320d46: and ecx, ebx
    rcx = t425;

    // 0x142320d48: add rdi, rax
    rdi = t426;

    // 0x142320d4b: sub r12, rdi
    r12 = t427;

    // 0x142320d4e: add r10, qword ptr [rbp - 0x58]
    r10 = t428;

    // 0x142320d52: add r10, r14
    r10 = t429;

    // 0x142320d55: add r10, r11
    r10 = t430;

    // 0x142320d58: add r10, rax
    r10 = t431;

    // 0x142320d65: add rax, r10
    rax = t432;

    // 0x142320d68: imul r12, rcx
    r12 = t433;

    // 0x142320d6c: mov r10, rcx
    r10 = v10683;

    // 0x142320d73: add rax, r12
    rax = t434;

    // 0x142320d76: mov r9, rax
    r9 = v10765;

    // 0x142320d87: xor rcx, r13
    rcx = t435;

    // 0x142320d8a: mov rax, qword ptr [rbp - 0x20]
    rax = v9281;

    // 0x142320d8e: sub rax, rcx
    rax = t436;

    // 0x142320d9b: add rdx, rax
    rdx = t437;

    // 0x142320da8: add rax, rcx
    rax = t438;

    // 0x142320db5: mov rcx, r13
    rcx = v9417;

    // 0x142320db8: xor rsi, r13
    rsi = t439;

    // 0x142320dc9: xor rdi, r13
    rdi = t440;

    // 0x142320dd0: mov edi, ecx
    rdi = t441;

    // 0x142320dd2: not dil
    rdi = t442;

    // 0x142320dd5: or dil, byte ptr [rbp - 1]
    rdi = t443;

    // 0x142320dd9: movzx edi, dil
    rdi = t444;

    // 0x142320ddd: and edi, 1
    rdi = t445;

    // 0x142320de0: or rdi, r10
    rdi = t446;

    // 0x142320de3: imul rdx, rdi
    rdx = t447;

    // 0x142320de7: add rax, rdx
    rax = t448;

    // 0x142320dea: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8440;

    // 0x142320df5: mov rax, qword ptr [rbp - 0x80]
    rax = v9294;

    // 0x142320df9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9335;

    // 0x142320e00: sub rax, rcx
    rax = v10934;

    // 0x142320e03: imul rax, rdi
    rax = t449;

    // 0x142320e07: add rax, rcx
    rax = v10946;

    // 0x142320e0e: mov r9d, dword ptr [rbp - 0x10]
    r9 = t194;

    // 0x142320e12: mov r10, qword ptr [rbp - 0xa8]
    r10 = v8545;

    // 0x142320e19: sub r10, qword ptr [rbp - 0x50]
    r10 = v10971;

    // 0x142320e1d: mov r13, qword ptr [rbp - 0x88]
    r13 = v9712;

    // 0x142320e24: or r13, qword ptr [rbp - 0x48]
    r13 = t450;

    // 0x142320e28: mov r12, qword ptr [rbp - 0x70]
    r12 = v10271;

    // 0x142320e2c: mov rax, r12
    rax = v10990;

    // 0x142320e2f: or rax, qword ptr [rbp - 0x40]
    rax = t451;

    // 0x142320e44: imul rbx, r13
    rbx = t452;

    // 0x142320e52: lea rdx, [rbx + rsi]
    rdx = t453;

    // 0x142320e56: imul rdx, rax
    rdx = t454;

    // 0x142320e5e: mov r11, rax
    r11 = v10994;

    // 0x142320e61: mov r8, qword ptr [rbp - 0x38]
    r8 = v9296;

    // 0x142320e77: sub r14, r8
    r14 = v11044;

    // 0x142320e7a: lea rax, [r14 + r9]
    rax = v10969;

    // 0x142320e7e: mov rsi, r9
    rsi = v10969;

    // 0x142320e81: imul rax, r15
    rax = t455;

    // 0x142320e85: sub rbx, rdx
    rbx = t456;

    // 0x142320e92: add rdx, rbx
    rdx = t457;

    // 0x142320e95: imul rdx, r15
    rdx = t458;

    // 0x142320e99: mov r9, qword ptr [rbp - 0x40]
    r9 = v10112;

    // 0x142320e9d: or r15, r9
    r15 = t459;

    // 0x142320ea0: or r15, r12
    r15 = t460;

    // 0x142320ea3: or r15, r13
    r15 = t461;

    // 0x142320ea6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10683;

    // 0x142320eaa: or r15, rcx
    r15 = t462;

    // 0x142320ead: imul r15, r10
    r15 = t463;

    // 0x142320eb1: add r15, qword ptr [rbp - 0x50]
    r15 = v11118;

    // 0x142320eb5: mov r10, qword ptr [rbp - 0x30]
    r10 = v8440;

    // 0x142320ed1: imul r15, rsi
    r15 = t464;

    // 0x142320ed5: add r15, r14
    r15 = v11156;

    // 0x142320ed8: add r11, r8
    r11 = v11036;

    // 0x142320edb: sub r15, rax
    r15 = t465;

    // 0x142320ede: add r11, rax
    r11 = v11060;

    // 0x142320ee1: mov r14, rcx
    r14 = v11109;

    // 0x142320ee4: imul r15, rcx
    r15 = t466;

    // 0x142320ee8: add r11, r15
    r11 = t467;

    // 0x142320eeb: mov r15, r10
    r15 = v11130;

    // 0x142320ef5: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8927;

    // 0x142320efc: mov rax, qword ptr [rbp - 0x18]
    rax = v10829;

    // 0x142320f00: add rax, r8
    rax = t468;

    // 0x142320f03: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9309;

    // 0x142320f0a: sub r10, rax
    r10 = t469;

    // 0x142320f0d: mov rcx, rax
    rcx = v11223;

    // 0x142320f1a: add rax, r10
    rax = t470;

    // 0x142320f1d: imul rax, rdi
    rax = t471;

    // 0x142320f2b: add rdi, rcx
    rdi = t472;

    // 0x142320f2e: add rdi, rax
    rdi = t473;

    // 0x142320f38: mov r10, qword ptr [rbp - 0x58]
    r10 = v9268;

    // 0x142320f3c: mov rax, r10
    rax = v11286;

    // 0x142320f3f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10849;

    // 0x142320f43: sub rax, rcx
    rax = t474;

    // 0x142320f50: add rsi, rax
    rsi = t475;

    // 0x142320f53: imul r9, rsi
    r9 = t476;

    // 0x142320f57: sub rax, r9
    rax = t477;

    // 0x142320f64: add rdi, rax
    rdi = t478;

    // 0x142320f67: add rdi, qword ptr [rbp - 0x78]
    rdi = t479;

    // 0x142320f6b: imul rdi, r12
    rdi = t480;

    // 0x142320f6f: sub rsi, r9
    rsi = t481;

    // 0x142320f72: add r9, rcx
    r9 = t482;

    // 0x142320f75: sub rsi, rdi
    rsi = t483;

    // 0x142320f78: add r9, rdi
    r9 = t484;

    // 0x142320f85: add rax, r9
    rax = t485;

    // 0x142320f88: imul rsi, r14
    rsi = t486;

    // 0x142320f8c: add rax, rsi
    rax = t487;

    // 0x142320f8f: mov r12, r15
    r12 = v11206;

    // 0x142320fa3: add rax, qword ptr [rbp - 0x90]
    rax = t488;

    // 0x142320faa: imul rax, qword ptr [rbp - 0x48]
    rax = t489;

    // 0x142320faf: add r10, r8
    r10 = t490;

    // 0x142320fbc: add rsi, r10
    rsi = t491;

    // 0x142320fbf: add rsi, rax
    rsi = t492;

    // 0x142320fd3: imul rax, r13
    rax = t493;

    // 0x142320fd7: sub rbx, rdx
    rbx = t494;

    // 0x142320fe4: add rbx, rcx
    rbx = t495;

    // 0x142320fe7: imul rbx, r14
    rbx = t496;

    // 0x142320feb: add rax, r8
    rax = t497;

    // 0x142320fee: add rax, qword ptr [rbp - 0x10]
    rax = t498;

    // 0x142320ff2: add rax, rdx
    rax = t499;

    // 0x142320ff5: add rax, rbx
    rax = t500;

    // 0x142321002: add rcx, rax
    rcx = t501;

    // 0x142321005: add rcx, qword ptr [rbp - 0x28]
    rcx = t502;

    // 0x142321010: pop rbp
    rbp = v7619;

    // 0x14048d0a8: mov rsp, r12
    rsp = v11398;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10902;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10950;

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
    rsi = v11122;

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
    rax = t216;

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
    rdi = v11198;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11267;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048d0b8: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t503;
    *(uint8_t*)0x7fff001fee4e = t504;
    *(uint8_t*)0x7fff001fee4d = t505;
    *(uint8_t*)0x7fff001fee4c = t506;
    *(uint8_t*)0x7fff001fee4b = t507;
    *(uint8_t*)0x7fff001fee4a = t508;
    *(uint8_t*)0x7fff001fee49 = t509;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t510;
    *(uint8_t*)0x7fff001fee76 = t511;
    *(uint8_t*)0x7fff001fee75 = t512;
    *(uint8_t*)0x7fff001fee74 = t513;
    *(uint8_t*)0x7fff001fee73 = t514;
    *(uint8_t*)0x7fff001fee72 = t515;
    *(uint8_t*)0x7fff001fee71 = t516;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t517;
    *(uint8_t*)0x7fff001fee96 = t518;
    *(uint8_t*)0x7fff001fee95 = t519;
    *(uint8_t*)0x7fff001fee94 = t520;
    *(uint8_t*)0x7fff001fee93 = t521;
    *(uint8_t*)0x7fff001fee92 = t522;
    *(uint8_t*)0x7fff001fee91 = t523;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t524;
    *(uint8_t*)0x7fff001feece = t525;
    *(uint8_t*)0x7fff001feecd = t526;
    *(uint8_t*)0x7fff001feecc = t527;
    *(uint8_t*)0x7fff001feecb = t528;
    *(uint8_t*)0x7fff001feeca = t529;
    *(uint8_t*)0x7fff001feec9 = t530;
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
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t538;
    *(uint8_t*)0x7fff001fef2e = t539;
    *(uint8_t*)0x7fff001fef2d = t540;
    *(uint8_t*)0x7fff001fef2c = t541;
    *(uint8_t*)0x7fff001fef2b = t542;
    *(uint8_t*)0x7fff001fef2a = t543;
    *(uint8_t*)0x7fff001fef29 = t544;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t545;
    *(uint8_t*)0x7fff001fef3e = t546;
    *(uint8_t*)0x7fff001fef3d = t547;
    *(uint8_t*)0x7fff001fef3c = t548;
    *(uint8_t*)0x7fff001fef3b = t549;
    *(uint8_t*)0x7fff001fef3a = t550;
    *(uint8_t*)0x7fff001fef39 = t551;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t552;
    *(uint8_t*)0x7fff001fef46 = t553;
    *(uint8_t*)0x7fff001fef45 = t554;
    *(uint8_t*)0x7fff001fef44 = t555;
    *(uint8_t*)0x7fff001fef43 = t556;
    *(uint8_t*)0x7fff001fef42 = t557;
    *(uint8_t*)0x7fff001fef41 = t558;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t559;
    *(uint8_t*)0x7fff001fef66 = t560;
    *(uint8_t*)0x7fff001fef65 = t561;
    *(uint8_t*)0x7fff001fef64 = t562;
    *(uint8_t*)0x7fff001fef63 = t563;
    *(uint8_t*)0x7fff001fef62 = t564;
    *(uint8_t*)0x7fff001fef61 = t565;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t566;
    *(uint8_t*)0x7fff001fef96 = t567;
    *(uint8_t*)0x7fff001fef95 = t568;
    *(uint8_t*)0x7fff001fef94 = t569;
    *(uint8_t*)0x7fff001fef93 = t570;
    *(uint8_t*)0x7fff001fef92 = t571;
    *(uint8_t*)0x7fff001fef91 = t572;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t573;
    *(uint8_t*)0x7fff001fef9e = t574;
    *(uint8_t*)0x7fff001fef9d = t575;
    *(uint8_t*)0x7fff001fef9c = t576;
    *(uint8_t*)0x7fff001fef9b = t577;
    *(uint8_t*)0x7fff001fef9a = t578;
    *(uint8_t*)0x7fff001fef99 = t579;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t580;
    *(uint8_t*)0x7fff001fefb6 = t581;
    *(uint8_t*)0x7fff001fefb5 = t582;
    *(uint8_t*)0x7fff001fefb4 = t583;
    *(uint8_t*)0x7fff001fefb3 = t584;
    *(uint8_t*)0x7fff001fefb2 = t585;
    *(uint8_t*)0x7fff001fefb1 = t586;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403cbec2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423778c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423778cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423778e4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142320640: push rbp
    *(uint8_t*)0x7fff001fee37 = t559;
    *(uint8_t*)0x7fff001fee36 = t560;
    *(uint8_t*)0x7fff001fee35 = t561;
    *(uint8_t*)0x7fff001fee34 = t562;
    *(uint8_t*)0x7fff001fee33 = t563;
    *(uint8_t*)0x7fff001fee32 = t564;
    *(uint8_t*)0x7fff001fee31 = t565;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142320675: cmp r11, rax
    *(bytes<0>*)<sym> = 0xec2b38fdd328e3cf;

    // 0x142320689: cmp r11, rax
    *(bytes<0>*)<sym> = 0xec2b38fdd328e3d0;

    // 0x142320695: mov esi, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x142320698: and esi, edx
    *(bytes<0>*)<sym> = t588;

    // 0x14232069a: lea eax, [r8 + 0x18]
    *(bytes<0>*)<sym> = t589;

    // 0x14232069e: and eax, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1423206a3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t591;
    *(uint8_t*)0x7fff001fed8e = t592;
    *(uint8_t*)0x7fff001fed8d = t593;
    *(uint8_t*)0x7fff001fed8c = t594;
    *(uint8_t*)0x7fff001fed8b = t595;
    *(uint8_t*)0x7fff001fed8a = t596;
    *(uint8_t*)0x7fff001fed89 = t597;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1423206ae: mov ebx, edi
    *(bytes<0>*)<sym> = t598;

    // 0x1423206b0: and ebx, edx
    *(bytes<0>*)<sym> = t599;

    // 0x1423206b2: cmp eax, esi
    *(bytes<0>*)<sym> = t600;

    // 0x1423206b4: adc edi, 0
    *(bytes<0>*)<sym> = t601;

    // 0x1423206b7: and edx, edi
    *(bytes<0>*)<sym> = t602;

    // 0x1423206c7: cmp edx, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x1423206cd: movzx edx, sil
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x142320706: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2996;

    // 0x142320717: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xc9;
    *(uint8_t*)0x7fff001fedce = 0x77;
    *(uint8_t*)0x7fff001fedcd = 0x62;
    *(uint8_t*)0x7fff001fedcc = 0xa;
    *(uint8_t*)0x7fff001fedcb = 0x17;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x1b;
    *(uint64_t*)0x7fff001fedc8 = v2811;

    // 0x142320794: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3185;

    // 0x142320820: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3098;

    // 0x14232086a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2844;

    // 0x1423208a5: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1423208ad: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3526;

    // 0x1423208b6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t606;
    *(uint8_t*)0x7fff001fee16 = t607;
    *(uint8_t*)0x7fff001fee15 = t608;
    *(uint8_t*)0x7fff001fee14 = t609;
    *(uint8_t*)0x7fff001fee13 = t610;
    *(uint8_t*)0x7fff001fee12 = t611;
    *(uint8_t*)0x7fff001fee11 = t612;
    *(uint64_t*)0x7fff001fee10 = v3539;

    // 0x1423208c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t613;
    *(uint8_t*)0x7fff001fedfe = t614;
    *(uint8_t*)0x7fff001fedfd = t615;
    *(uint8_t*)0x7fff001fedfc = t616;
    *(uint8_t*)0x7fff001fedfb = t617;
    *(uint8_t*)0x7fff001fedfa = t618;
    *(uint8_t*)0x7fff001fedf9 = t619;
    *(uint64_t*)0x7fff001fedf8 = v3554;

    // 0x1423208d3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t620;
    *(uint8_t*)0x7fff001fed96 = t621;
    *(uint8_t*)0x7fff001fed95 = t622;
    *(uint8_t*)0x7fff001fed94 = t623;
    *(uint8_t*)0x7fff001fed93 = t624;
    *(uint8_t*)0x7fff001fed92 = t625;
    *(uint8_t*)0x7fff001fed91 = t626;
    *(uint64_t*)0x7fff001fed90 = v3567;

    // 0x1423208e2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3580;

    // 0x1423208ea: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3593;

    // 0x1423208f1: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed77 = 0xca;
    *(uint8_t*)0x7fff001fed76 = 0x55;
    *(uint8_t*)0x7fff001fed75 = 0xc1;
    *(uint8_t*)0x7fff001fed74 = 0x20;
    *(uint8_t*)0x7fff001fed73 = 0x91;
    *(uint8_t*)0x7fff001fed72 = 0xd5;
    *(uint8_t*)0x7fff001fed71 = 0xe4;
    *(uint64_t*)0x7fff001fed70 = v3208;

    // 0x14232090b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x50a70363b328bad3;

    // 0x142320928: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3f867b3fcfd91bbe;

    // 0x1423209df: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t627;
    *(uint8_t*)0x7fff001fedb6 = t628;
    *(uint8_t*)0x7fff001fedb5 = t629;
    *(uint8_t*)0x7fff001fedb4 = t630;
    *(uint8_t*)0x7fff001fedb3 = t631;
    *(uint8_t*)0x7fff001fedb2 = t632;
    *(uint8_t*)0x7fff001fedb1 = t633;
    *(uint64_t*)0x7fff001fedb0 = v3552;

    // 0x142320a1e: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3965;

    // 0x142320a6b: and ecx, edx
    *(bytes<0>*)<sym> = t634;

    // 0x142320a6d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t635;
    *(uint8_t*)0x7fff001fedee = t636;
    *(uint8_t*)0x7fff001feded = t637;
    *(uint8_t*)0x7fff001fedec = t638;
    *(uint8_t*)0x7fff001fedeb = t639;
    *(uint8_t*)0x7fff001fedea = t640;
    *(uint8_t*)0x7fff001fede9 = t641;
    *(uint64_t*)0x7fff001fede8 = v4053;

    // 0x142320a7b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t642;
    *(uint8_t*)0x7fff001feda6 = t643;
    *(uint8_t*)0x7fff001feda5 = t644;
    *(uint8_t*)0x7fff001feda4 = t645;
    *(uint8_t*)0x7fff001feda3 = t646;
    *(uint8_t*)0x7fff001feda2 = t647;
    *(uint8_t*)0x7fff001feda1 = t648;
    *(uint64_t*)0x7fff001feda0 = v4082;

    // 0x142320aa6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5c836a0880ebbf8;

    // 0x142320b74: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4362;

    // 0x142320bc4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4193e269f343567d;

    // 0x142320bfb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4518;

    // 0x142320c09: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xd4;
    *(uint8_t*)0x7fff001fedbe = 0x44;
    *(uint8_t*)0x7fff001fedbd = 0xe4;
    *(uint8_t*)0x7fff001fedbc = 0x5b;
    *(uint8_t*)0x7fff001fedbb = 0xb9;
    *(uint8_t*)0x7fff001fedba = 0xc6;
    *(uint8_t*)0x7fff001fedb9 = 0x46;
    *(uint64_t*)0x7fff001fedb8 = v4549;

    // 0x142320d6f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4924;

    // 0x142320d79: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t649;
    *(uint8_t*)0x7fff001fee0e = t650;
    *(uint8_t*)0x7fff001fee0d = t651;
    *(uint8_t*)0x7fff001fee0c = t652;
    *(uint8_t*)0x7fff001fee0b = t653;
    *(uint8_t*)0x7fff001fee0a = t654;
    *(uint8_t*)0x7fff001fee09 = t655;
    *(uint64_t*)0x7fff001fee08 = v5006;

    // 0x142320dbb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5070;

    // 0x142320dcc: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5090;

    // 0x142320dee: mov qword ptr [rdx], r9
    *(uint8_t*)0x7fff001fee47 = t656;
    *(uint8_t*)0x7fff001fee46 = t657;
    *(uint8_t*)0x7fff001fee45 = t658;
    *(uint8_t*)0x7fff001fee44 = t659;
    *(uint8_t*)0x7fff001fee43 = t660;
    *(uint8_t*)0x7fff001fee42 = t661;
    *(uint8_t*)0x7fff001fee41 = t662;
    *(uint64_t*)0x7fff001fee40 = v5014;

    // 0x142320df1: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t663;
    *(uint8_t*)0x7fff001fee4e = t664;
    *(uint8_t*)0x7fff001fee4d = t665;
    *(uint8_t*)0x7fff001fee4c = t666;
    *(uint8_t*)0x7fff001fee4b = t667;
    *(uint8_t*)0x7fff001fee4a = t668;
    *(uint8_t*)0x7fff001fee49 = t669;
    *(uint64_t*)0x7fff001fee48 = v5139;

    // 0x142320e0a: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t670;
    *(uint8_t*)0x7fff001fee76 = t671;
    *(uint8_t*)0x7fff001fee75 = t672;
    *(uint8_t*)0x7fff001fee74 = t673;
    *(uint8_t*)0x7fff001fee73 = t674;
    *(uint8_t*)0x7fff001fee72 = t675;
    *(uint8_t*)0x7fff001fee71 = t676;
    *(uint64_t*)0x7fff001fee70 = v5187;

    // 0x142320e5a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t677;
    *(uint8_t*)0x7fff001fee26 = t678;
    *(uint8_t*)0x7fff001fee25 = t679;
    *(uint8_t*)0x7fff001fee24 = t680;
    *(uint8_t*)0x7fff001fee23 = t681;
    *(uint8_t*)0x7fff001fee22 = t682;
    *(uint8_t*)0x7fff001fee21 = t683;
    *(uint64_t*)0x7fff001fee20 = v5256;

    // 0x142320eb9: mov qword ptr [r10 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t684;
    *(uint8_t*)0x7fff001feece = t685;
    *(uint8_t*)0x7fff001feecd = t686;
    *(uint8_t*)0x7fff001feecc = t687;
    *(uint8_t*)0x7fff001feecb = t688;
    *(uint8_t*)0x7fff001feeca = t689;
    *(uint8_t*)0x7fff001feec9 = t690;
    *(uint64_t*)0x7fff001feec8 = v5359;

    // 0x142320eee: mov qword ptr [r10 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t691;
    *(uint8_t*)0x7fff001fef9e = t692;
    *(uint8_t*)0x7fff001fef9d = t693;
    *(uint8_t*)0x7fff001fef9c = t694;
    *(uint8_t*)0x7fff001fef9b = t695;
    *(uint8_t*)0x7fff001fef9a = t696;
    *(uint8_t*)0x7fff001fef99 = t697;
    *(uint64_t*)0x7fff001fef98 = v5435;

    // 0x142320f31: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t698;
    *(uint8_t*)0x7fff001fefb6 = t699;
    *(uint8_t*)0x7fff001fefb5 = t700;
    *(uint8_t*)0x7fff001fefb4 = t701;
    *(uint8_t*)0x7fff001fefb3 = t702;
    *(uint8_t*)0x7fff001fefb2 = t703;
    *(uint8_t*)0x7fff001fefb1 = t704;
    *(uint64_t*)0x7fff001fefb0 = v5504;

    // 0x142320f92: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5627;

    // 0x142320fc2: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t705;
    *(uint8_t*)0x7fff001fefe6 = t706;
    *(uint8_t*)0x7fff001fefe5 = t707;
    *(uint8_t*)0x7fff001fefe4 = t708;
    *(uint8_t*)0x7fff001fefe3 = t709;
    *(uint8_t*)0x7fff001fefe2 = t710;
    *(uint8_t*)0x7fff001fefe1 = t711;
    *(uint64_t*)0x7fff001fefe0 = v5680;

    // 0x140097e5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t712;
    *(uint8_t*)0x7fff001fee36 = t713;
    *(uint8_t*)0x7fff001fee35 = t714;
    *(uint8_t*)0x7fff001fee34 = t715;
    *(uint8_t*)0x7fff001fee33 = t716;
    *(uint8_t*)0x7fff001fee32 = t717;
    *(uint8_t*)0x7fff001fee31 = t718;
    *(uint64_t*)0x7fff001fee30 = v5785;

    // 0x140097e6a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t719;
    *(uint8_t*)0x7fff001fedfe = t720;
    *(uint8_t*)0x7fff001fedfd = t721;
    *(uint8_t*)0x7fff001fedfc = t722;
    *(uint8_t*)0x7fff001fedfb = t723;
    *(uint8_t*)0x7fff001fedfa = t724;
    *(uint8_t*)0x7fff001fedf9 = t725;
    *(uint64_t*)0x7fff001fedf8 = v5812;

    // 0x140097e7b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t726;
    *(uint8_t*)0x7fff001fedee = t727;
    *(uint8_t*)0x7fff001feded = t728;
    *(uint8_t*)0x7fff001fedec = t729;
    *(uint8_t*)0x7fff001fedeb = t730;
    *(uint8_t*)0x7fff001fedea = t731;
    *(uint8_t*)0x7fff001fede9 = t732;
    *(uint64_t*)0x7fff001fede8 = v5827;

    // 0x140097e8f: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5842;

    // 0x140097ea5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7cc79d3293975cd5;

    // 0x140097eb9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7cc79d3293975cd6;

    // 0x140097eef: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t733;
    *(uint8_t*)0x7fff001fedf6 = t734;
    *(uint8_t*)0x7fff001fedf5 = t735;
    *(uint8_t*)0x7fff001fedf4 = t736;
    *(uint8_t*)0x7fff001fedf3 = t737;
    *(uint8_t*)0x7fff001fedf2 = t738;
    *(uint8_t*)0x7fff001fedf1 = t739;
    *(uint64_t*)0x7fff001fedf0 = v5929;

    // 0x140097eff: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t740;
    *(uint8_t*)0x7fff001fede6 = t741;
    *(uint8_t*)0x7fff001fede5 = t742;
    *(uint8_t*)0x7fff001fede4 = t743;
    *(uint8_t*)0x7fff001fede3 = t744;
    *(uint8_t*)0x7fff001fede2 = t745;
    *(uint8_t*)0x7fff001fede1 = t746;
    *(uint64_t*)0x7fff001fede0 = v5946;

    // 0x140097f03: mov qword ptr [rsi + r10], rdi
    *(uint8_t*)0x7fff001fedd7 = t726;
    *(uint8_t*)0x7fff001fedd6 = t727;
    *(uint8_t*)0x7fff001fedd5 = t728;
    *(uint8_t*)0x7fff001fedd4 = t729;
    *(uint8_t*)0x7fff001fedd3 = t730;
    *(uint8_t*)0x7fff001fedd2 = t731;
    *(uint8_t*)0x7fff001fedd1 = t732;
    *(uint64_t*)0x7fff001fedd0 = v5827;

    // 0x140097f28: mov qword ptr [rsi + r10], r9
    *(uint8_t*)0x7fff001fedd7 = t733;
    *(uint8_t*)0x7fff001fedd6 = t734;
    *(uint8_t*)0x7fff001fedd5 = t735;
    *(uint8_t*)0x7fff001fedd4 = t736;
    *(uint8_t*)0x7fff001fedd3 = t737;
    *(uint8_t*)0x7fff001fedd2 = t738;
    *(uint8_t*)0x7fff001fedd1 = t739;
    *(uint64_t*)0x7fff001fedd0 = v5929;

    // 0x140097f6e: mov qword ptr [rdx + r9], rsi
    *(uint64_t*)0x7fff001fedd0 = v6025;

    // 0x140097fc5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6158;

    // 0x140097ff7: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v6209;

    // 0x140098046: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5635;

    // 0x140098145: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6508;

    // 0x14009817c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v6661;

    // 0x1400981c4: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe33b554edc9b03a4;

    // 0x1400982d0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7049;

    // 0x1400982dc: mov qword ptr [r12 + rcx], rax
    *(uint64_t*)0x7fff001fedd0 = v7049;

    // 0x1400982f9: cmp r14, rcx
    *(bytes<0>*)<sym> = t747;

    // 0x14009839e: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t748;
    *(uint8_t*)0x7fff001fee46 = t749;
    *(uint8_t*)0x7fff001fee45 = t750;
    *(uint8_t*)0x7fff001fee44 = t751;
    *(uint8_t*)0x7fff001fee43 = t752;
    *(uint8_t*)0x7fff001fee42 = t753;
    *(uint8_t*)0x7fff001fee41 = t754;
    *(uint64_t*)0x7fff001fee40 = v7242;

    // 0x1400983a2: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t755;
    *(uint8_t*)0x7fff001feece = t756;
    *(uint8_t*)0x7fff001feecd = t757;
    *(uint8_t*)0x7fff001feecc = t758;
    *(uint8_t*)0x7fff001feecb = t759;
    *(uint8_t*)0x7fff001feeca = t760;
    *(uint8_t*)0x7fff001feec9 = t761;
    *(uint64_t*)0x7fff001feec8 = v7302;

    // 0x1400983ae: imul edi, ebx, 0x48245f87
    *(bytes<0>*)<sym> = t762;

    // 0x1400983d5: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t763;
    *(uint8_t*)0x7fff001fef36 = t764;
    *(uint8_t*)0x7fff001fef35 = t765;
    *(uint8_t*)0x7fff001fef34 = t766;
    *(uint8_t*)0x7fff001fef33 = t767;
    *(uint8_t*)0x7fff001fef32 = t768;
    *(uint8_t*)0x7fff001fef31 = t769;
    *(uint64_t*)0x7fff001fef30 = v7374;

    // 0x1400983eb: mov qword ptr [r12 + 0x158], rbx
    *(uint64_t*)0x7fff001fef98 = v7407;

    // 0x14009840b: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7442;

    // 0x14009843a: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v7501;

    // 0x140098456: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t770;
    *(uint8_t*)0x7fff001fefee = t771;
    *(uint8_t*)0x7fff001fefed = t772;
    *(uint8_t*)0x7fff001fefec = t773;
    *(uint8_t*)0x7fff001fefeb = t774;
    *(uint8_t*)0x7fff001fefea = t775;
    *(uint8_t*)0x7fff001fefe9 = t776;
    *(uint64_t*)0x7fff001fefe8 = v7532;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v7623;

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
    *(bytes<0>*)<sym> = t777;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v5513;
    *(uint8_t*)0x7fff001ff00e = v5514;
    *(uint8_t*)0x7fff001ff00d = v5515;
    *(uint8_t*)0x7fff001ff00c = v5516;
    *(uint8_t*)0x7fff001ff00b = v5517;
    *(uint8_t*)0x7fff001ff00a = v5518;
    *(uint8_t*)0x7fff001ff009 = v5519;
    *(uint128_t*)0x7fff001ff008 = v7709;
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
    *(bytes<0>*)<sym> = t778;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v7416;
    *(uint8_t*)0x7fff001feff6 = v7417;
    *(uint8_t*)0x7fff001feff5 = v7418;
    *(uint8_t*)0x7fff001feff4 = v7419;
    *(uint8_t*)0x7fff001feff3 = v7420;
    *(uint8_t*)0x7fff001feff2 = v7421;
    *(uint8_t*)0x7fff001feff1 = v7422;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v7770;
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
    *(bytes<0>*)<sym> = t779;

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
    *(uint128_t*)0x7fff001fefb8 = v7861;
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
    *(bytes<0>*)<sym> = t780;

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
    *(uint128_t*)0x7fff001fef98 = v7922;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t781;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v7383;
    *(uint8_t*)0x7fff001fef8e = v7384;
    *(uint8_t*)0x7fff001fef8d = v7385;
    *(uint8_t*)0x7fff001fef8c = v7386;
    *(uint8_t*)0x7fff001fef8b = v7387;
    *(uint8_t*)0x7fff001fef8a = v7388;
    *(uint8_t*)0x7fff001fef89 = v7389;
    *(uint128_t*)0x7fff001fef88 = v7953;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t782;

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
    *(uint128_t*)0x7fff001fef78 = v7984;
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
    *(bytes<0>*)<sym> = t783;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v7324;
    *(uint8_t*)0x7fff001fef26 = v7325;
    *(uint8_t*)0x7fff001fef25 = v7326;
    *(uint8_t*)0x7fff001fef24 = v7327;
    *(uint8_t*)0x7fff001fef23 = v7328;
    *(uint8_t*)0x7fff001fef22 = v7329;
    *(uint8_t*)0x7fff001fef21 = v7330;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v8165;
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
    *(bytes<0>*)<sym> = t784;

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
    *(uint128_t*)0x7fff001feee8 = v8256;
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
    *(bytes<0>*)<sym> = t785;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v5196;
    *(uint8_t*)0x7fff001feece = v5197;
    *(uint8_t*)0x7fff001feecd = v5198;
    *(uint8_t*)0x7fff001feecc = v5199;
    *(uint8_t*)0x7fff001feecb = v5200;
    *(uint8_t*)0x7fff001feeca = v5201;
    *(uint8_t*)0x7fff001feec9 = v5202;
    *(uint128_t*)0x7fff001feec8 = v8317;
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
    *(bytes<0>*)<sym> = t786;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5161;
    *(uint8_t*)0x7fff001feea6 = v5162;
    *(uint8_t*)0x7fff001feea5 = v5163;
    *(uint8_t*)0x7fff001feea4 = v5164;
    *(uint8_t*)0x7fff001feea3 = v5165;
    *(uint8_t*)0x7fff001feea2 = v5166;
    *(uint8_t*)0x7fff001feea1 = v5167;
    *(uint8_t*)0x7fff001fee9f = v7313;
    *(uint8_t*)0x7fff001fee9e = v7314;
    *(uint8_t*)0x7fff001fee9d = v7315;
    *(uint8_t*)0x7fff001fee9c = v7316;
    *(uint8_t*)0x7fff001fee9b = v7317;
    *(uint8_t*)0x7fff001fee9a = v7318;
    *(uint8_t*)0x7fff001fee99 = v7319;
    *(uint128_t*)0x7fff001fee98 = v8408;

    // 0x14231c6a6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t787;
    *(uint8_t*)0x7fff001fee9e = t788;
    *(uint8_t*)0x7fff001fee9d = t789;
    *(uint8_t*)0x7fff001fee9c = t790;
    *(uint8_t*)0x7fff001fee9b = t791;
    *(uint8_t*)0x7fff001fee9a = t792;
    *(uint8_t*)0x7fff001fee99 = t793;
    *(uint64_t*)0x7fff001fee98 = v8463;

    // 0x14231c6b7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t794;
    *(uint8_t*)0x7fff001ff03e = t795;
    *(uint8_t*)0x7fff001ff03d = t796;
    *(uint8_t*)0x7fff001ff03c = t797;
    *(uint8_t*)0x7fff001ff03b = t798;
    *(uint8_t*)0x7fff001ff03a = t799;
    *(uint8_t*)0x7fff001ff039 = t800;
    *(uint64_t*)0x7fff001ff038 = v8484;

    // 0x142320640: push rbp
    *(uint8_t*)0x7fff001fee87 = t801;
    *(uint8_t*)0x7fff001fee86 = t802;
    *(uint8_t*)0x7fff001fee85 = t803;
    *(uint8_t*)0x7fff001fee84 = t804;
    *(uint8_t*)0x7fff001fee83 = t805;
    *(uint8_t*)0x7fff001fee82 = t806;
    *(uint8_t*)0x7fff001fee81 = t807;
    *(uint64_t*)0x7fff001fee80 = v7619;

    // 0x142320675: cmp r11, rax
    *(bytes<0>*)<sym> = t808;

    // 0x142320678: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee7f = t809;
    *(uint8_t*)0x7fff001fee7f = t809;

    // 0x142320689: cmp r11, rax
    *(bytes<0>*)<sym> = t810;

    // 0x142320695: mov esi, r8d
    *(bytes<0>*)<sym> = t811;

    // 0x142320698: and esi, edx
    *(bytes<0>*)<sym> = t812;

    // 0x14232069a: lea eax, [r8 + 0x18]
    *(bytes<0>*)<sym> = t813;

    // 0x14232069e: and eax, edx
    *(bytes<0>*)<sym> = t814;

    // 0x1423206a3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001feddf = t815;
    *(uint8_t*)0x7fff001fedde = t816;
    *(uint8_t*)0x7fff001feddd = t817;
    *(uint8_t*)0x7fff001feddc = t818;
    *(uint8_t*)0x7fff001feddb = t819;
    *(uint8_t*)0x7fff001fedda = t820;
    *(uint8_t*)0x7fff001fedd9 = t821;
    *(uint64_t*)0x7fff001fedd8 = v8545;

    // 0x1423206ae: mov ebx, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1423206b0: and ebx, edx
    *(bytes<0>*)<sym> = t823;

    // 0x1423206b2: cmp eax, esi
    *(bytes<0>*)<sym> = t824;

    // 0x1423206b4: adc edi, 0
    *(bytes<0>*)<sym> = t825;

    // 0x1423206b7: and edx, edi
    *(bytes<0>*)<sym> = t826;

    // 0x1423206c7: cmp edx, ebx
    *(bytes<0>*)<sym> = t827;

    // 0x1423206cd: movzx edx, sil
    *(bytes<0>*)<sym> = t828;
    *(bytes<0>*)<sym> = t829;

    // 0x1423206ec: mov edi, r10d
    *(bytes<0>*)<sym> = t830;

    // 0x1423206ef: shr edi, 0x1f
    *(bytes<0>*)<sym> = t831;

    // 0x142320706: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee5f = t832;
    *(uint8_t*)0x7fff001fee5e = t833;
    *(uint8_t*)0x7fff001fee5d = t834;
    *(uint8_t*)0x7fff001fee5c = t835;
    *(uint8_t*)0x7fff001fee5b = t836;
    *(uint8_t*)0x7fff001fee5a = t837;
    *(uint8_t*)0x7fff001fee59 = t838;
    *(uint64_t*)0x7fff001fee58 = v8738;

    // 0x142320717: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fee1f = t839;
    *(uint8_t*)0x7fff001fee1e = t840;
    *(uint8_t*)0x7fff001fee1d = t841;
    *(uint8_t*)0x7fff001fee1c = t842;
    *(uint8_t*)0x7fff001fee1b = t843;
    *(uint8_t*)0x7fff001fee1a = t844;
    *(uint8_t*)0x7fff001fee19 = t845;
    *(uint64_t*)0x7fff001fee18 = v8551;

    // 0x142320794: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v8927;

    // 0x142320820: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee77 = v7965;
    *(uint8_t*)0x7fff001fee76 = v7966;
    *(uint8_t*)0x7fff001fee75 = v7967;
    *(uint8_t*)0x7fff001fee74 = v7968;
    *(uint8_t*)0x7fff001fee73 = v7969;
    *(uint8_t*)0x7fff001fee72 = v7970;
    *(uint8_t*)0x7fff001fee71 = v7971;
    *(uint64_t*)0x7fff001fee70 = v8840;

    // 0x14232086a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee68 = v8584;

    // 0x1423208a5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v8440;

    // 0x1423208ad: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee2f = t846;
    *(uint8_t*)0x7fff001fee2e = t847;
    *(uint8_t*)0x7fff001fee2d = t848;
    *(uint8_t*)0x7fff001fee2c = t849;
    *(uint8_t*)0x7fff001fee2b = t850;
    *(uint8_t*)0x7fff001fee2a = t851;
    *(uint8_t*)0x7fff001fee29 = t852;
    *(uint64_t*)0x7fff001fee28 = v9268;

    // 0x1423208b6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = t853;
    *(uint8_t*)0x7fff001fee66 = t854;
    *(uint8_t*)0x7fff001fee65 = t855;
    *(uint8_t*)0x7fff001fee64 = t856;
    *(uint8_t*)0x7fff001fee63 = t857;
    *(uint8_t*)0x7fff001fee62 = t858;
    *(uint8_t*)0x7fff001fee61 = t859;
    *(uint64_t*)0x7fff001fee60 = v9281;

    // 0x1423208c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9296;

    // 0x1423208d3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fede7 = t860;
    *(uint8_t*)0x7fff001fede6 = t861;
    *(uint8_t*)0x7fff001fede5 = t862;
    *(uint8_t*)0x7fff001fede4 = t863;
    *(uint8_t*)0x7fff001fede3 = t864;
    *(uint8_t*)0x7fff001fede2 = t865;
    *(uint8_t*)0x7fff001fede1 = t866;
    *(uint64_t*)0x7fff001fede0 = v9309;

    // 0x1423208e2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v9322;

    // 0x1423208ea: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9335;

    // 0x1423208f1: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fedc7 = t867;
    *(uint8_t*)0x7fff001fedc6 = t868;
    *(uint8_t*)0x7fff001fedc5 = t869;
    *(uint8_t*)0x7fff001fedc4 = t870;
    *(uint8_t*)0x7fff001fedc3 = t871;
    *(uint8_t*)0x7fff001fedc2 = t872;
    *(uint8_t*)0x7fff001fedc1 = t873;
    *(uint64_t*)0x7fff001fedc0 = v8950;

    // 0x14232090b: cmp r15, rcx
    *(bytes<0>*)<sym> = t874;

    // 0x142320911: and eax, r10d
    *(bytes<0>*)<sym> = t875;

    // 0x142320928: cmp r13, rcx
    *(bytes<0>*)<sym> = t876;

    // 0x1423209df: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee07 = t877;
    *(uint8_t*)0x7fff001fee06 = t878;
    *(uint8_t*)0x7fff001fee05 = t879;
    *(uint8_t*)0x7fff001fee04 = t880;
    *(uint8_t*)0x7fff001fee03 = t881;
    *(uint8_t*)0x7fff001fee02 = t882;
    *(uint8_t*)0x7fff001fee01 = t883;
    *(uint64_t*)0x7fff001fee00 = v9294;

    // 0x142320a15: mov edi, r13d
    *(bytes<0>*)<sym> = t884;

    // 0x142320a18: and edi, edx
    *(bytes<0>*)<sym> = t885;

    // 0x142320a1a: movzx r9d, dil
    *(bytes<0>*)<sym> = t886;
    *(bytes<0>*)<sym> = t887;

    // 0x142320a1e: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedff = t888;
    *(uint8_t*)0x7fff001fedfe = t889;
    *(uint8_t*)0x7fff001fedfd = t890;
    *(uint8_t*)0x7fff001fedfc = t891;
    *(uint8_t*)0x7fff001fedfb = t892;
    *(uint8_t*)0x7fff001fedfa = t893;
    *(uint8_t*)0x7fff001fedf9 = t894;
    *(uint64_t*)0x7fff001fedf8 = v9712;

    // 0x142320a6b: and ecx, edx
    *(bytes<0>*)<sym> = t895;

    // 0x142320a6d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee3f = t896;
    *(uint8_t*)0x7fff001fee3e = t897;
    *(uint8_t*)0x7fff001fee3d = t898;
    *(uint8_t*)0x7fff001fee3c = t899;
    *(uint8_t*)0x7fff001fee3b = t900;
    *(uint8_t*)0x7fff001fee3a = t901;
    *(uint8_t*)0x7fff001fee39 = t902;
    *(uint64_t*)0x7fff001fee38 = v9800;

    // 0x142320a7b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001fedf7 = t903;
    *(uint8_t*)0x7fff001fedf6 = t904;
    *(uint8_t*)0x7fff001fedf5 = t905;
    *(uint8_t*)0x7fff001fedf4 = t906;
    *(uint8_t*)0x7fff001fedf3 = t907;
    *(uint8_t*)0x7fff001fedf2 = t908;
    *(uint8_t*)0x7fff001fedf1 = t909;
    *(uint64_t*)0x7fff001fedf0 = v9829;

    // 0x142320aa6: cmp r13, rax
    *(bytes<0>*)<sym> = t910;

    // 0x142320b5a: mov r8d, r13d
    *(bytes<0>*)<sym> = t884;

    // 0x142320b70: movzx eax, r8b
    *(bytes<0>*)<sym> = t911;
    *(bytes<0>*)<sym> = t912;

    // 0x142320b74: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = t913;
    *(uint8_t*)0x7fff001fee46 = t914;
    *(uint8_t*)0x7fff001fee45 = t915;
    *(uint8_t*)0x7fff001fee44 = t916;
    *(uint8_t*)0x7fff001fee43 = t917;
    *(uint8_t*)0x7fff001fee42 = t918;
    *(uint8_t*)0x7fff001fee41 = t919;
    *(uint64_t*)0x7fff001fee40 = v10112;

    // 0x142320bc4: cmp rsi, rax
    *(bytes<0>*)<sym> = t920;

    // 0x142320bf2: movzx ecx, r9b
    *(bytes<0>*)<sym> = t921;
    *(bytes<0>*)<sym> = t922;

    // 0x142320bf6: and edx, ecx
    *(bytes<0>*)<sym> = t923;

    // 0x142320bfb: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fee17 = t924;
    *(uint8_t*)0x7fff001fee16 = t925;
    *(uint8_t*)0x7fff001fee15 = t926;
    *(uint8_t*)0x7fff001fee14 = t927;
    *(uint8_t*)0x7fff001fee13 = t928;
    *(uint8_t*)0x7fff001fee12 = t929;
    *(uint8_t*)0x7fff001fee11 = t930;
    *(uint64_t*)0x7fff001fee10 = v10271;

    // 0x142320c09: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fee0f = t931;
    *(uint8_t*)0x7fff001fee0e = t932;
    *(uint8_t*)0x7fff001fee0d = t933;
    *(uint8_t*)0x7fff001fee0c = t934;
    *(uint8_t*)0x7fff001fee0b = t935;
    *(uint8_t*)0x7fff001fee0a = t936;
    *(uint8_t*)0x7fff001fee09 = t937;
    *(uint64_t*)0x7fff001fee08 = v10302;

    // 0x142320d12: mov ebx, eax
    *(bytes<0>*)<sym> = t938;

    // 0x142320d32: movzx r15d, bl
    *(bytes<0>*)<sym> = t939;
    *(bytes<0>*)<sym> = t940;

    // 0x142320d42: movzx ecx, r9b
    *(bytes<0>*)<sym> = t941;
    *(bytes<0>*)<sym> = t942;

    // 0x142320d46: and ecx, ebx
    *(bytes<0>*)<sym> = t943;

    // 0x142320d6f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee27 = t944;
    *(uint8_t*)0x7fff001fee26 = t945;
    *(uint8_t*)0x7fff001fee25 = t946;
    *(uint8_t*)0x7fff001fee24 = t947;
    *(uint8_t*)0x7fff001fee23 = t948;
    *(uint8_t*)0x7fff001fee22 = t949;
    *(uint8_t*)0x7fff001fee21 = t950;
    *(uint64_t*)0x7fff001fee20 = v10683;

    // 0x142320d79: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t951;
    *(uint8_t*)0x7fff001fee5e = t952;
    *(uint8_t*)0x7fff001fee5d = t953;
    *(uint8_t*)0x7fff001fee5c = t954;
    *(uint8_t*)0x7fff001fee5b = t955;
    *(uint8_t*)0x7fff001fee5a = t956;
    *(uint8_t*)0x7fff001fee59 = t957;
    *(uint64_t*)0x7fff001fee58 = v10765;

    // 0x142320dbb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee6f = t958;
    *(uint8_t*)0x7fff001fee6e = t959;
    *(uint8_t*)0x7fff001fee6d = t960;
    *(uint8_t*)0x7fff001fee6c = t961;
    *(uint8_t*)0x7fff001fee6b = t962;
    *(uint8_t*)0x7fff001fee6a = t963;
    *(uint8_t*)0x7fff001fee69 = t964;
    *(uint64_t*)0x7fff001fee68 = v10829;

    // 0x142320dcc: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee67 = t965;
    *(uint8_t*)0x7fff001fee66 = t966;
    *(uint8_t*)0x7fff001fee65 = t967;
    *(uint8_t*)0x7fff001fee64 = t968;
    *(uint8_t*)0x7fff001fee63 = t969;
    *(uint8_t*)0x7fff001fee62 = t970;
    *(uint8_t*)0x7fff001fee61 = t971;
    *(uint64_t*)0x7fff001fee60 = v10849;

    // 0x142320dd0: mov edi, ecx
    *(bytes<0>*)<sym> = t972;

    // 0x142320dd9: movzx edi, dil
    *(bytes<0>*)<sym> = t973;
    *(bytes<0>*)<sym> = t974;

    // 0x142320ddd: and edi, 1
    *(bytes<0>*)<sym> = t975;

    // 0x142320dee: mov qword ptr [rdx], r9
    *(uint8_t*)0x7fff001fee9f = t976;
    *(uint8_t*)0x7fff001fee9e = t977;
    *(uint8_t*)0x7fff001fee9d = t978;
    *(uint8_t*)0x7fff001fee9c = t979;
    *(uint8_t*)0x7fff001fee9b = t980;
    *(uint8_t*)0x7fff001fee9a = t981;
    *(uint8_t*)0x7fff001fee99 = t982;
    *(uint64_t*)0x7fff001fee98 = v10773;

    // 0x142320df1: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001feea7 = t983;
    *(uint8_t*)0x7fff001feea6 = t984;
    *(uint8_t*)0x7fff001feea5 = t985;
    *(uint8_t*)0x7fff001feea4 = t986;
    *(uint8_t*)0x7fff001feea3 = t987;
    *(uint8_t*)0x7fff001feea2 = t988;
    *(uint8_t*)0x7fff001feea1 = t989;
    *(uint64_t*)0x7fff001feea0 = v10902;

    // 0x142320e0a: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001feecf = t990;
    *(uint8_t*)0x7fff001feece = t991;
    *(uint8_t*)0x7fff001feecd = t992;
    *(uint8_t*)0x7fff001feecc = t993;
    *(uint8_t*)0x7fff001feecb = t994;
    *(uint8_t*)0x7fff001feeca = t995;
    *(uint8_t*)0x7fff001feec9 = t996;
    *(uint64_t*)0x7fff001feec8 = v10950;

    // 0x142320e5a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee77 = t997;
    *(uint8_t*)0x7fff001fee76 = t998;
    *(uint8_t*)0x7fff001fee75 = t999;
    *(uint8_t*)0x7fff001fee74 = t1000;
    *(uint8_t*)0x7fff001fee73 = t1001;
    *(uint8_t*)0x7fff001fee72 = t1002;
    *(uint8_t*)0x7fff001fee71 = t1003;
    *(uint64_t*)0x7fff001fee70 = v11019;

    // 0x142320eb9: mov qword ptr [r10 + 0x88], r15
    *(uint8_t*)0x7fff001fef27 = t1004;
    *(uint8_t*)0x7fff001fef26 = t1005;
    *(uint8_t*)0x7fff001fef25 = t1006;
    *(uint8_t*)0x7fff001fef24 = t1007;
    *(uint8_t*)0x7fff001fef23 = t1008;
    *(uint8_t*)0x7fff001fef22 = t1009;
    *(uint8_t*)0x7fff001fef21 = t1010;
    *(uint64_t*)0x7fff001fef20 = v11122;

    // 0x142320eee: mov qword ptr [r10 + 0x158], r11
    *(uint8_t*)0x7fff001feff7 = t1011;
    *(uint8_t*)0x7fff001feff6 = t1012;
    *(uint8_t*)0x7fff001feff5 = t1013;
    *(uint8_t*)0x7fff001feff4 = t1014;
    *(uint8_t*)0x7fff001feff3 = t1015;
    *(uint8_t*)0x7fff001feff2 = t1016;
    *(uint8_t*)0x7fff001feff1 = t1017;
    *(uint64_t*)0x7fff001feff0 = v11198;

    // 0x142320f31: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001ff00f = t1018;
    *(uint8_t*)0x7fff001ff00e = t1019;
    *(uint8_t*)0x7fff001ff00d = t1020;
    *(uint8_t*)0x7fff001ff00c = t1021;
    *(uint8_t*)0x7fff001ff00b = t1022;
    *(uint8_t*)0x7fff001ff00a = t1023;
    *(uint8_t*)0x7fff001ff009 = t1024;
    *(uint64_t*)0x7fff001ff008 = v11267;

    // 0x142320f92: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001ff037 = t1025;
    *(uint8_t*)0x7fff001ff036 = t1026;
    *(uint8_t*)0x7fff001ff035 = t1027;
    *(uint8_t*)0x7fff001ff034 = t1028;
    *(uint8_t*)0x7fff001ff033 = t1029;
    *(uint8_t*)0x7fff001ff032 = t1030;
    *(uint8_t*)0x7fff001ff031 = t1031;
    *(uint64_t*)0x7fff001ff030 = v11390;

    // 0x142320fc2: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff03f = t1032;
    *(uint8_t*)0x7fff001ff03e = t1033;
    *(uint8_t*)0x7fff001ff03d = t1034;
    *(uint8_t*)0x7fff001ff03c = t1035;
    *(uint8_t*)0x7fff001ff03b = t1036;
    *(uint8_t*)0x7fff001ff03a = t1037;
    *(uint8_t*)0x7fff001ff039 = t1038;
    *(uint64_t*)0x7fff001ff038 = v11443;

    // 0x14048d0ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x48;
    *(uint8_t*)0x7fff001fee91 = 0xd0;
    *(uint64_t*)0x7fff001fee90 = 0x14048d0b0;
```
