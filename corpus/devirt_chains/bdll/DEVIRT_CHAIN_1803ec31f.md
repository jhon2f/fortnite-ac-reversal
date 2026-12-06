# Devirtualized pseudocode — chain bdll_1803ec31f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec31f` |
| seed | `0x8ff23814d3ad0646` |
| insns_emulated | `2160` |
| expected_insns | `2099` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803fa10e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1912 |
| raw mem_writes | 2215 |
| stmts after lifting | 4127 |
| constant-only writes before fold | 2173 |
| constant-only writes after fold  | 2173 |
| byte-stores coalesced | 227 |
| stmts killed by DCE | 1572 |
| CSE duplicate RHS avoided | 14 |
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
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2888 - v2794)
    t2 = (v2890 - v2815)
    t3 = (v2906 + v2898)
    t4 = (v2950 - v2916)
    t5 = (v2966 + v2958)
    t6 = (v2815 + v2794)
    t7 = (v2991 + v2916)
    t8 = (v2999 + v2976)
    t9 = (v3035 - v3028)
   t10 = (v3045 + v3037)
   t11 = (v3061 + v3055)
   t12 = (v3905 ^ v3903)
   t13 = (v3907 * v3903)
   t14 = (v3918 >> 0x3c)
   t15 = (v3927 >> 0x20)
   t16 = (v3929 >> (zext<64>(extract<7:0>(v3920)) & 0x3f))
   t17 = (v3936 ^ v3914)
   t18 = (v3952 ^ v3950)
   t19 = (v3954 * v3950)
   t20 = (v3965 >> 0x3c)
   t21 = (v3974 >> 0x20)
   t22 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t23 = (v3943 * v3903)
   t24 = (v3983 ^ v3961)
   t25 = (v3994 * v3950)
   t26 = (v4001 ^ v3990)
   t27 = (v4014 ^ v4012)
   t28 = (v4016 * v4012)
   t29 = (v4027 >> 0x3c)
   t30 = (v4036 >> 0x20)
   t31 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t32 = (v4052 ^ v4005)
   t33 = (v4045 ^ v4023)
   t34 = (v4074 * v4012)
   t35 = (v4081 ^ v3990)
   t36 = (v4092 ^ v4085)
   t37 = (v4161 | v4094)
   t38 = concat(extract<63:8>(v4094), ((v4168 == 1) ? 0x1 : 0x0))
   t39 = (v4174 ^ v4172)
   t40 = (v4176 * v4172)
   t41 = (v4187 >> 0x3c)
   t42 = (v4196 >> 0x20)
   t43 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t44 = (v4205 ^ v4183)
   t45 = (v4212 * v4172)
   t46 = concat(extract<63:8>(v4094), (((v4168 == 1) ? 0x1 : 0x0) & 0x1))
   t47 = (v4219 ^ v3990)
   t48 = (v4237 ^ v4230)
   t49 = concat(0x0, ((v4251 == 1) ? 0x1 : 0x0))
   t50 = (v2792 ^ v4266)
   t51 = (v4268 * v4266)
   t52 = (v4279 >> 0x3c)
   t53 = (v4288 >> 0x20)
   t54 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t55 = zext<?>(v4305)
   t56 = zext<?>(v4308)
   t57 = (v4297 ^ v4275)
   t58 = (v4327 * v4266)
   t59 = (v4334 ^ v3990)
   t60 = (v4338 - v3895)
   t61 = (v4345 - v4157)
   t62 = (v4401 + v4353)
   t63 = (v4403 * v4309)
   t64 = (v4556 + v4157)
   t65 = (v4571 + v3895)
   t66 = (v4581 - v4573)
   t67 = (v4849 - v4556)
   t68 = (v4857 - v4865)
   t69 = (v4875 + v4867)
   t70 = (v4573 + v4885)
   t71 = (v4887 + v4865)
   t72 = (v4903 + v4895)
   t73 = (v4936 | v4094)
   t74 = (v4709 + v4928)
   t75 = concat(extract<63:8>(v4867), 0x0)
   t76 = (v4938 | v4054)
   t77 = concat(extract<63:8>(v5002), ((v5007 == 0) ? 0x1 : 0x0))
   t78 = concat(extract<63:8>(v5002), (((v5007 == 0) ? 0x1 : 0x0) & 0x86))
   t79 = zext<?>(v5053)
   t80 = zext<?>(v5056)
   t81 = (v5057 | v4975)
   t82 = (v5086 * v5075)
   t83 = (v5090 + v5084)
   t84 = (v5132 & 0xffffffffffffff00)
   t85 = (v5141 | v5134)
   t86 = (v5152 * v5143)
   t87 = (v5154 - v5130)
   t88 = (v5150 * v5158)
   t89 = (v5224 * v5158)
   t90 = (v5158 + v5170)
   t91 = (v5220 - v5170)
   t92 = (v5226 - v5256)
   t93 = (v5274 + v5256)
   t94 = (v5230 + v5278)
   t95 = (v5238 - v5278)
   t96 = -(v5286)
   t97 = (v5310 * v5318)
   t98 = (v5294 + v5320)
   t99 = (v5302 - v5320)
  t100 = (v5340 + v5324)
  t101 = (v5551 * v5318)
  t102 = (v5543 - v5559)
  t103 = (v5563 + v5571)
  t104 = (v5593 + v5559)
  t105 = (v5601 + v5581)
  t106 = (v5617 + v5609)
  t107 = (v5619 + v4945)
  t108 = (v5676 * v5670)
  t109 = (v5768 * v5700)
  t110 = (v5774 + v5770)
  t111 = (v5776 - v5715)
  t112 = (v5803 + v5795)
  t113 = (v5859 + v5770)
  t114 = (v5852 + v5872)
  t115 = (v5880 - v5715)
  t116 = (v5904 + v5896)
  t117 = (v5715 + v5687)
  t118 = (v6527 - v6518)
  t119 = (v6537 + v6529)
  t120 = (v6518 + v6553)
  t121 = (v6595 - v6588)
  t122 = (v6605 + v6597)
  t123 = (v6588 + v6553)
  t124 = (v6644 - v6637)
  t125 = (v6654 + v6646)
  t126 = (v6720 + v5872)
  t127 = (v6727 - v6637)
  t128 = (v6751 + v6743)
  t129 = (v6637 + v6553)
  t130 = (v6843 + v5872)
  t131 = (v6850 - v6834)
  t132 = (v6866 + v6858)
  t133 = (v5872 - v6880)
  t134 = (v6899 + v6907)
  t135 = (v5770 + v6938)
  t136 = (v6938 + v6525)
  t137 = (v6525 - v6880)
  t138 = (v6978 + v6970)
  t139 = (v6880 + v6553)
  t140 = (v6929 + v6553)
  t141 = (v8594 + v8586)
  t142 = (v8867 + v8848)
  t143 = (v8869 + v8364)
  t144 = -(v9003)
  t145 = (v8979 - v9003)
  t146 = (v9125 * v9097)
  t147 = (v9097 * v9105)
  t148 = zext<?>(v9270)
  t149 = -(v9271)
  t150 = (v9400 * v9268)
  t151 = (v9515 + v9507)
  t152 = (v9579 - v9572)
  t153 = (v9589 + v9581)
  t154 = (v9591 + v8474)
  t155 = (v9644 + v7897)
  t156 = (v9757 + v8610)
  t157 = zext<?>(v9873)
  t158 = zext<?>(v9994)
  t159 = zext<?>(v10205)
  t160 = zext<?>(v10236)
  t161 = zext<?>(v10267)
  t162 = zext<?>(v10328)
  t163 = zext<?>(v10359)
  t164 = zext<?>(v10480)
  t165 = zext<?>(v10571)
  t166 = (v10624 + v10622)
  t167 = (v10645 + v10622)
  t168 = (v10626 + 0x17fffb669)
  t169 = (v10674 + v10666)
  t170 = concat(v9885, v9886, v9887, v9888, v9889, v9890, v9891, v9892)
  t171 = zext<?>(v10725)
  t172 = zext<?>(v10728)
  t173 = (v10747 - v10708)
  t174 = (v10749 * v10729)
  t175 = concat(0x0, (((~(v10810) & ~(v10814)) == 1) ? 0x1 : 0x0))
  t176 = (v10818 - v10708)
  t177 = (v10820 - v10772)
  t178 = (v10828 * v10816)
  t179 = concat(0x0, (((~(v10851) & ~(v10855)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v11107)
  t181 = concat(extract<63:8>(v11108), ((((~(v10810) & ~(v10814)) == 1) ? 0x1 : 0x0) & extract<7:0>(v10723)))
  t182 = concat(extract<63:8>(v10723), (extract<7:0>(v10723) & (((~(v10851) & ~(v10855)) == 1) ? 0x1 : 0x0)))
  t183 = zext<?>(v11589)
  t184 = concat(extract<63:8>(v11590), ((((~(v10851) & ~(v10855)) == 1) ? 0x1 : 0x0) & extract<7:0>(v10728)))
  t185 = zext<?>(v11602)
  t186 = concat(extract<63:8>(v11636), (extract<7:0>(v10728) ^ 0x1))
  t187 = zext<?>(v11646)
  t188 = zext<?>(v11661)
  t189 = (v11662 | v11647)
  t190 = (v11671 | v11618)
  t191 = zext<?>(v11697)
  t192 = (v11678 | v11698)
  t193 = (v11718 * v11711)
  t194 = (v11724 + v11720)
  t195 = (v11726 * v9177)
  t196 = (v11855 + v11857)
  t197 = (v11871 ^ v11869)
  t198 = (v11873 * v11869)
  t199 = (v11884 >> 0x3c)
  t200 = (v11893 >> 0x20)
  t201 = (v11895 >> (zext<64>(extract<7:0>(v11886)) & 0x3f))
  t202 = (v11911 ^ v11909)
  t203 = (v11913 * v11909)
  t204 = (v11924 >> 0x3c)
  t205 = (v11933 >> 0x20)
  t206 = (v11935 >> (zext<64>(extract<7:0>(v11926)) & 0x3f))
  t207 = (v11902 ^ v11880)
  t208 = (v11949 * v11869)
  t209 = (v11942 ^ v11920)
  t210 = (v11960 * v11909)
  t211 = (v11971 ^ v11529)
  t212 = (v12003 - v11973)
  t213 = (v11956 ^ v11967)
  t214 = concat(0x0, ((v12035 == 1) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v11920), ((v12035 == 0) ? 0x1 : 0x0))
  t216 = (v12043 ^ v12041)
  t217 = (v12045 * v12041)
  t218 = (v12056 >> 0x3c)
  t219 = (v12065 >> 0x20)
  t220 = (v12067 >> (zext<64>(extract<7:0>(v12058)) & 0x3f))
  t221 = (v12074 ^ v12052)
  t222 = (v12081 * v12041)
  t223 = concat(extract<63:8>(v11920), (((v12035 == 0) ? 0x1 : 0x0) | v10744))
  t224 = (v12088 ^ v11967)
  t225 = (v12106 ^ v12099)
  t226 = concat(extract<63:8>(v12099), ((v12113 == 0) ? 0x1 : 0x0))
  t227 = (v12119 ^ v12117)
  t228 = (v12121 * v12117)
  t229 = (v12132 >> 0x3c)
  t230 = (v12141 >> 0x20)
  t231 = (v12143 >> (zext<64>(extract<7:0>(v12134)) & 0x3f))
  t232 = (v12150 ^ v12128)
  t233 = (v12157 * v12117)
  t234 = (v12164 ^ v11967)
  t235 = (v12175 ^ v12168)
  t236 = concat(0xa453b12c55db6d, ((v12182 == 0) ? 0x1 : 0x0))
  t237 = concat(0xa453b12c55db6d, (((v12182 == 0) ? 0x1 : 0x0) | ((v12113 == 0) ? 0x1 : 0x0)))
  t238 = concat(0xa453b12c55db6d, ((((v12182 == 0) ? 0x1 : 0x0) | ((v12113 == 0) ? 0x1 : 0x0)) | (((v12035 == 0) ? 0x1 : 0x0) | v10744)))
  t239 = zext<?>(v12201)
  t240 = (v12202 * v12005)
  t241 = (v12210 - v11973)
  t242 = (v12218 - v12204)
  t243 = (v12234 + v12204)
  t244 = (v12226 * v12250)
  t245 = (v12242 + v12252)
  t246 = (v12177 | v12108)
  t247 = concat(0x0, ((v12288 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v12292)
  t249 = (v12323 - v12315)
  t250 = (v12325 * v12333)
  t251 = (v12339 - v12315)
  t252 = (v12341 - v12335)
  t253 = (v12349 * v12250)
  t254 = (v12365 - v12315)
  t255 = (v12367 + v10768)
  t256 = (v12375 - v12357)
  t257 = (v12315 + v12357)
  t258 = (v12391 + v12363)
  t259 = (v12383 - v12363)
  t260 = (v11867 ^ v12409)
  t261 = (v12411 * v12409)
  t262 = (v12422 >> 0x3c)
  t263 = (v12431 >> 0x20)
  t264 = (v12433 >> (zext<64>(extract<7:0>(v12424)) & 0x3f))
  t265 = (v12401 * v10859)
  t266 = (v12440 ^ v12418)
  t267 = (v12464 * v12409)
  t268 = (v12471 ^ v11967)
  t269 = (v12482 + v12475)
  t270 = (v12484 * v12293)
  t271 = (v12498 - v12492)
  t272 = (v12500 * v12333)
  t273 = (v12508 + v12492)
  t274 = (v12578 - v12512)
  t275 = (v12580 * v12588)
  t276 = (v12571 - v12512)
  t277 = (v12594 - v12590)
  t278 = (v12650 + v12602)
  t279 = (v12695 - v12512)
  t280 = (v12697 - v12590)
  t281 = (v12512 + v12713)
  t282 = (v12496 - v12729)
  t283 = (v12731 * v12739)
  t284 = (v12721 - v12741)
  t285 = (v12753 + v12745)
  t286 = (v12729 + v12741)
  t287 = (v12785 - v12777)
  t288 = (v12512 + v11749)
  t289 = (v12795 + v12713)
  t290 = (v12803 + v12741)
  t291 = (v12827 + v12819)
  t292 = (v12787 * v12837)
  t293 = (v12829 + v12839)
  t294 = (v12862 ^ v12864)
  t295 = (v12877 - v12866)
  t296 = (v12893 + v12885)
  t297 = (v12903 | v10729)
  t298 = (v12912 | v12739)
  t299 = (v12941 | v12956)
  t300 = (v12958 * v12895)
  t301 = (v12977 + v12969)
  t302 = (v12979 + v12965)
  t303 = (v12995 - v12315)
  t304 = (v12997 * v12943)
  t305 = (v13005 + v12315)
  t306 = (v13017 ^ v12864)
  t307 = (v13019 + v11775)
  t308 = (v13034 - v13026)
  t309 = (v13036 + v13044)
  t310 = (v13054 | v12956)
  t311 = (v13061 * v13046)
  t312 = (v13074 - v13026)
  t313 = (v13076 - v13070)
  t314 = (v13084 + v13044)
  t315 = (v13092 * v12739)
  t316 = (v13046 - v13070)
  t317 = (v13115 - v13100)
  t318 = (v13123 * v13106)
  t319 = (v13070 + v13026)
  t320 = (v13135 + v13100)
  t321 = (v13151 + v13143)
  t322 = (v13153 + v13131)
  t323 = zext<?>(v13178)
  t324 = concat(extract<63:8>(v13179), ~(extract<7:0>(v12864)))
  t325 = concat(extract<63:8>(v12864), ((v10789 == 1) ? 0x1 : 0x0))
  t326 = concat(extract<63:8>(v13179), (~(extract<7:0>(v12864)) | ((v10789 == 1) ? 0x1 : 0x0)))
  t327 = concat(extract<63:8>(v13161), 0x1)
  t328 = (v13263 * v13068)
  t329 = (v13265 + v13269)
  t330 = (v13271 * v10729)
  t331 = (v13265 - v13273)
  t332 = (v13294 + v13286)
  t333 = (v13296 * v13279)
  t334 = concat(extract<63:8>(v13161), (0x1 | ((v10789 == 1) ? 0x1 : 0x0)))
  t335 = concat(extract<63:8>(v13161), ((0x1 | ((v10789 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v12864)) | ((v10789 == 1) ? 0x1 : 0x0))))
  t336 = (v13286 - v13304)
  t337 = (v13269 + v13322)
  t338 = (v13330 * v13338)
  t339 = (v13338 | v13113)
  t340 = zext<?>(v13352)
  t341 = (v13344 | v13353)
  t342 = (v13355 * v13189)
  t343 = (v13398 - v13400)
  t344 = (v13402 * v12934)
  t345 = (v13410 + v13400)
  t346 = concat(extract<63:8>(v13181), (extract<7:0>(v13181) ^ 0xd4))
  t347 = concat(extract<63:8>(v13181), ((extract<7:0>(v13181) ^ 0xd4) + 0x87))
  t348 = zext<?>(v13462)
  t349 = (v13472 * v13465)
  t350 = (v13478 * v13465)
  t351 = (v13486 * v11678)
  t352 = concat(extract<63:8>(v13500), (extract<7:0>(v13500) ^ 0xae))
  t353 = concat(extract<63:8>(v13500), ((extract<7:0>(v13500) ^ 0xae) + 0x1f))
  t354 = zext<?>(v13518)
  t355 = (v13528 * v13521)
  t356 = (v13530 + v13480)
  t357 = (v13474 + v13498)
  t358 = (v13534 - v13498)
  t359 = (v13550 * v13113)
  t360 = (v13558 + v13542)
  t361 = (v13581 * v13583)
  t362 = (v13589 * v13583)
  t363 = (v13595 + v13591)
  t364 = (v13597 + v12671)
  t365 = (v13625 + v13617)
  t366 = (v13585 + v11749)
  t367 = (v13651 + v13643)
  t368 = (v13627 * v13113)
  t369 = (v13653 + v13661)
  t370 = (v13684 * v13068)
  t371 = (v13322 - v13340)
  t372 = (v13698 + v13690)
  t373 = (v13700 * v13113)
  t374 = (v13686 + v11775)
  t375 = (v13712 + v13273)
  t376 = (v13720 + v13304)
  t377 = (v13728 + v13340)
  t378 = (v13736 + v13708)
  t379 = (v13752 + v13744)
  t380 = (v13754 + v12843)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2050)
  t389 = extract<55:48>(v2050)
  t390 = extract<47:40>(v2050)
  t391 = extract<39:32>(v2050)
  t392 = extract<31:24>(v2050)
  t393 = extract<23:16>(v2050)
  t394 = extract<15:8>(v2050)
  t395 = extract<63:56>(v2056)
  t396 = extract<55:48>(v2056)
  t397 = extract<47:40>(v2056)
  t398 = extract<39:32>(v2056)
  t399 = extract<31:24>(v2056)
  t400 = extract<23:16>(v2056)
  t401 = extract<15:8>(v2056)
  t402 = extract<63:56>(v2048)
  t403 = extract<55:48>(v2048)
  t404 = extract<47:40>(v2048)
  t405 = extract<39:32>(v2048)
  t406 = extract<31:24>(v2048)
  t407 = extract<23:16>(v2048)
  t408 = extract<15:8>(v2048)
  t409 = extract<63:56>(v2049)
  t410 = extract<55:48>(v2049)
  t411 = extract<47:40>(v2049)
  t412 = extract<39:32>(v2049)
  t413 = extract<31:24>(v2049)
  t414 = extract<23:16>(v2049)
  t415 = extract<15:8>(v2049)
  t416 = extract<63:56>(v2055)
  t417 = extract<55:48>(v2055)
  t418 = extract<47:40>(v2055)
  t419 = extract<39:32>(v2055)
  t420 = extract<31:24>(v2055)
  t421 = extract<23:16>(v2055)
  t422 = extract<15:8>(v2055)
  t423 = extract<63:56>(v2054)
  t424 = extract<55:48>(v2054)
  t425 = extract<47:40>(v2054)
  t426 = extract<39:32>(v2054)
  t427 = extract<31:24>(v2054)
  t428 = extract<23:16>(v2054)
  t429 = extract<15:8>(v2054)
  t430 = extract<63:56>(v2051)
  t431 = extract<55:48>(v2051)
  t432 = extract<47:40>(v2051)
  t433 = extract<39:32>(v2051)
  t434 = extract<31:24>(v2051)
  t435 = extract<23:16>(v2051)
  t436 = extract<15:8>(v2051)
  t437 = extract<63:56>(v2247)
  t438 = extract<55:48>(v2247)
  t439 = extract<47:40>(v2247)
  t440 = extract<39:32>(v2247)
  t441 = extract<31:24>(v2247)
  t442 = extract<23:16>(v2247)
  t443 = extract<15:8>(v2247)
  t444 = extract<63:56>(v2058)
  t445 = extract<55:48>(v2058)
  t446 = extract<47:40>(v2058)
  t447 = extract<39:32>(v2058)
  t448 = extract<31:24>(v2058)
  t449 = extract<23:16>(v2058)
  t450 = extract<15:8>(v2058)
  t451 = extract<63:56>(v2053)
  t452 = extract<55:48>(v2053)
  t453 = extract<47:40>(v2053)
  t454 = extract<39:32>(v2053)
  t455 = extract<31:24>(v2053)
  t456 = extract<23:16>(v2053)
  t457 = extract<15:8>(v2053)
  t458 = extract<63:56>(v2057)
  t459 = extract<55:48>(v2057)
  t460 = extract<47:40>(v2057)
  t461 = extract<39:32>(v2057)
  t462 = extract<31:24>(v2057)
  t463 = extract<23:16>(v2057)
  t464 = extract<15:8>(v2057)
  t465 = extract<63:56>(v3007)
  t466 = extract<55:48>(v3007)
  t467 = extract<47:40>(v3007)
  t468 = extract<39:32>(v3007)
  t469 = extract<31:24>(v3007)
  t470 = extract<23:16>(v3007)
  t471 = extract<15:8>(v3007)
  t472 = extract<63:56>(v3069)
  t473 = extract<55:48>(v3069)
  t474 = extract<47:40>(v3069)
  t475 = extract<39:32>(v3069)
  t476 = extract<31:24>(v3069)
  t477 = extract<23:16>(v3069)
  t478 = extract<15:8>(v3069)
  t479 = extract<63:56>(v4054)
  t480 = extract<55:48>(v4054)
  t481 = extract<47:40>(v4054)
  t482 = extract<39:32>(v4054)
  t483 = extract<31:24>(v4054)
  t484 = extract<23:16>(v4054)
  t485 = extract<15:8>(v4054)
  t486 = extract<63:56>(v4094)
  t487 = extract<55:48>(v4094)
  t488 = extract<47:40>(v4094)
  t489 = extract<39:32>(v4094)
  t490 = extract<31:24>(v4094)
  t491 = extract<23:16>(v4094)
  t492 = extract<15:8>(v4094)
  t493 = extract<63:56>(v4246)
  t494 = extract<55:48>(v4246)
  t495 = extract<47:40>(v4246)
  t496 = extract<39:32>(v4246)
  t497 = extract<31:24>(v4246)
  t498 = extract<23:16>(v4246)
  t499 = extract<15:8>(v4246)
  t500 = (((v4168 == 1) ? 0x1 : 0x0) & 0x1)
  t501 = zext<?>(v4304)
  t502 = (extract<31:0>(v4264) & v4305)
  t503 = extract<63:56>(v4309)
  t504 = extract<55:48>(v4309)
  t505 = extract<47:40>(v4309)
  t506 = extract<39:32>(v4309)
  t507 = extract<31:24>(v4308)
  t508 = extract<23:16>(v4308)
  t509 = extract<15:8>(v4308)
  t510 = extract<63:56>(v4604)
  t511 = extract<55:48>(v4604)
  t512 = extract<47:40>(v4604)
  t513 = extract<39:32>(v4604)
  t514 = extract<31:24>(v4604)
  t515 = extract<23:16>(v4604)
  t516 = extract<15:8>(v4604)
  t517 = extract<63:56>(v4696)
  t518 = extract<55:48>(v4696)
  t519 = extract<47:40>(v4696)
  t520 = extract<39:32>(v4696)
  t521 = extract<31:24>(v4696)
  t522 = extract<23:16>(v4696)
  t523 = extract<15:8>(v4696)
  t524 = extract<63:56>(v4715)
  t525 = extract<55:48>(v4715)
  t526 = extract<47:40>(v4715)
  t527 = extract<39:32>(v4715)
  t528 = extract<31:24>(v4715)
  t529 = extract<23:16>(v4715)
  t530 = extract<15:8>(v4715)
  t531 = extract<63:56>(v4945)
  t532 = extract<55:48>(v4945)
  t533 = extract<47:40>(v4945)
  t534 = extract<39:32>(v4945)
  t535 = extract<31:24>(v4945)
  t536 = extract<23:16>(v4945)
  t537 = extract<15:8>(v4945)
  t538 = extract<63:56>(v4928)
  t539 = extract<55:48>(v4928)
  t540 = extract<47:40>(v4928)
  t541 = extract<39:32>(v4928)
  t542 = extract<31:24>(v4928)
  t543 = extract<23:16>(v4928)
  t544 = extract<15:8>(v4928)
  t545 = (((v5007 == 0) ? 0x1 : 0x0) & 0x86)
  t546 = zext<?>(v5052)
  t547 = (0x1 & v5053)
  t548 = extract<63:56>(v5094)
  t549 = extract<55:48>(v5094)
  t550 = extract<47:40>(v5094)
  t551 = extract<39:32>(v5094)
  t552 = extract<31:24>(v5094)
  t553 = extract<23:16>(v5094)
  t554 = extract<15:8>(v5094)
  t555 = extract<63:56>(v5344)
  t556 = extract<55:48>(v5344)
  t557 = extract<47:40>(v5344)
  t558 = extract<39:32>(v5344)
  t559 = extract<31:24>(v5344)
  t560 = extract<23:16>(v5344)
  t561 = extract<15:8>(v5344)
  t562 = extract<63:56>(v5643)
  t563 = extract<55:48>(v5643)
  t564 = extract<47:40>(v5643)
  t565 = extract<39:32>(v5643)
  t566 = extract<31:24>(v5643)
  t567 = extract<23:16>(v5643)
  t568 = extract<15:8>(v5643)
  t569 = extract<63:56>(v5683)
  t570 = extract<55:48>(v5683)
  t571 = extract<47:40>(v5683)
  t572 = extract<39:32>(v5683)
  t573 = extract<31:24>(v5683)
  t574 = extract<23:16>(v5683)
  t575 = extract<15:8>(v5683)
  t576 = extract<63:56>(v5670)
  t577 = extract<55:48>(v5670)
  t578 = extract<47:40>(v5670)
  t579 = extract<39:32>(v5670)
  t580 = extract<31:24>(v5670)
  t581 = extract<23:16>(v5670)
  t582 = extract<15:8>(v5670)
  t583 = extract<63:56>(v5776)
  t584 = extract<55:48>(v5776)
  t585 = extract<47:40>(v5776)
  t586 = extract<39:32>(v5776)
  t587 = extract<31:24>(v5776)
  t588 = extract<23:16>(v5776)
  t589 = extract<15:8>(v5776)
  t590 = extract<63:56>(v5859)
  t591 = extract<55:48>(v5859)
  t592 = extract<47:40>(v5859)
  t593 = extract<39:32>(v5859)
  t594 = extract<31:24>(v5859)
  t595 = extract<23:16>(v5859)
  t596 = extract<15:8>(v5859)
  t597 = extract<63:56>(v6397)
  t598 = extract<55:48>(v6397)
  t599 = extract<47:40>(v6397)
  t600 = extract<39:32>(v6397)
  t601 = extract<31:24>(v6397)
  t602 = extract<23:16>(v6397)
  t603 = extract<15:8>(v6397)
  t604 = extract<63:56>(v6412)
  t605 = extract<55:48>(v6412)
  t606 = extract<47:40>(v6412)
  t607 = extract<39:32>(v6412)
  t608 = extract<31:24>(v6412)
  t609 = extract<23:16>(v6412)
  t610 = extract<15:8>(v6412)
  t611 = extract<63:56>(v6425)
  t612 = extract<55:48>(v6425)
  t613 = extract<47:40>(v6425)
  t614 = extract<39:32>(v6425)
  t615 = extract<31:24>(v6425)
  t616 = extract<23:16>(v6425)
  t617 = extract<15:8>(v6425)
  t618 = extract<63:56>(v6438)
  t619 = extract<55:48>(v6438)
  t620 = extract<47:40>(v6438)
  t621 = extract<39:32>(v6438)
  t622 = extract<31:24>(v6438)
  t623 = extract<23:16>(v6438)
  t624 = extract<15:8>(v6438)
  t625 = extract<63:56>(v6464)
  t626 = extract<55:48>(v6464)
  t627 = extract<47:40>(v6464)
  t628 = extract<39:32>(v6464)
  t629 = extract<31:24>(v6464)
  t630 = extract<23:16>(v6464)
  t631 = extract<15:8>(v6464)
  t632 = extract<63:56>(v6477)
  t633 = extract<55:48>(v6477)
  t634 = extract<47:40>(v6477)
  t635 = extract<39:32>(v6477)
  t636 = extract<31:24>(v6477)
  t637 = extract<23:16>(v6477)
  t638 = extract<15:8>(v6477)
  t639 = extract<63:56>(v6490)
  t640 = extract<55:48>(v6490)
  t641 = extract<47:40>(v6490)
  t642 = extract<39:32>(v6490)
  t643 = extract<31:24>(v6490)
  t644 = extract<23:16>(v6490)
  t645 = extract<15:8>(v6490)
  t646 = extract<63:56>(v7897)
  t647 = extract<55:48>(v7897)
  t648 = extract<47:40>(v7897)
  t649 = extract<39:32>(v7897)
  t650 = extract<31:24>(v7897)
  t651 = extract<23:16>(v7897)
  t652 = extract<15:8>(v7897)
  t653 = extract<63:56>(v8610)
  t654 = extract<55:48>(v8610)
  t655 = extract<47:40>(v8610)
  t656 = extract<39:32>(v8610)
  t657 = extract<31:24>(v8610)
  t658 = extract<23:16>(v8610)
  t659 = extract<15:8>(v8610)
  t660 = extract<63:56>(v8618)
  t661 = extract<55:48>(v8618)
  t662 = extract<47:40>(v8618)
  t663 = extract<39:32>(v8618)
  t664 = extract<31:24>(v8618)
  t665 = extract<23:16>(v8618)
  t666 = extract<15:8>(v8618)
  t667 = extract<63:56>(v8827)
  t668 = extract<55:48>(v8827)
  t669 = extract<47:40>(v8827)
  t670 = extract<39:32>(v8827)
  t671 = extract<31:24>(v8827)
  t672 = extract<23:16>(v8827)
  t673 = extract<15:8>(v8827)
  t674 = extract<63:56>(v8848)
  t675 = extract<55:48>(v8848)
  t676 = extract<47:40>(v8848)
  t677 = extract<39:32>(v8848)
  t678 = extract<31:24>(v8848)
  t679 = extract<23:16>(v8848)
  t680 = extract<15:8>(v8848)
  t681 = extract<63:56>(v9065)
  t682 = extract<55:48>(v9065)
  t683 = extract<47:40>(v9065)
  t684 = extract<39:32>(v9065)
  t685 = extract<31:24>(v9065)
  t686 = extract<23:16>(v9065)
  t687 = extract<15:8>(v9065)
  t688 = extract<63:56>(v9084)
  t689 = extract<55:48>(v9084)
  t690 = extract<47:40>(v9084)
  t691 = extract<39:32>(v9084)
  t692 = extract<31:24>(v9084)
  t693 = extract<23:16>(v9084)
  t694 = extract<15:8>(v9084)
  t695 = extract<63:56>(v9177)
  t696 = extract<55:48>(v9177)
  t697 = extract<47:40>(v9177)
  t698 = extract<39:32>(v9177)
  t699 = extract<31:24>(v9177)
  t700 = extract<23:16>(v9177)
  t701 = extract<15:8>(v9177)
  t702 = (extract<31:0>(v9268) * 0xb538d833)
  t703 = extract<63:56>(v9381)
  t704 = extract<55:48>(v9381)
  t705 = extract<47:40>(v9381)
  t706 = extract<39:32>(v9381)
  t707 = extract<31:24>(v9270)
  t708 = extract<23:16>(v9270)
  t709 = extract<15:8>(v9270)
  t710 = extract<63:56>(v9652)
  t711 = extract<55:48>(v9652)
  t712 = extract<47:40>(v9652)
  t713 = extract<39:32>(v9652)
  t714 = extract<31:24>(v9652)
  t715 = extract<23:16>(v9652)
  t716 = extract<15:8>(v9652)
  t717 = concat(v9487, v9488, v9489, v9490, v9491, v9492, v9493, v9494, v9390, v9391, v9392, v9393, v9394, v9395, v9396, v9397)
  t718 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t719 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v9186, v9187, v9188, v9189, v9190, v9191, v9192, v9193)
  t720 = concat(v9087, v9088, v9089, v9090, v9091, v9092, v9093, v9094, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t721 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t722 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t723 = concat(v9074, v9075, v9076, v9077, v9078, v9079, v9080, v9081, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t724 = concat(v8836, v8837, v8838, v8839, v8840, v8841, v8842, v8843, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t725 = concat(v8775, v8776, v8777, v8778, v8779, v8780, v8781, v8782, v8764, v8765, v8766, v8767, v8768, v8769, v8770, v8771)
  t726 = extract<63:56>(v10626)
  t727 = extract<55:48>(v10626)
  t728 = extract<47:40>(v10626)
  t729 = extract<39:32>(v10626)
  t730 = extract<31:24>(v10626)
  t731 = extract<23:16>(v10626)
  t732 = extract<15:8>(v10626)
  t733 = extract<63:56>(v10647)
  t734 = extract<55:48>(v10647)
  t735 = extract<47:40>(v10647)
  t736 = extract<39:32>(v10647)
  t737 = extract<31:24>(v10647)
  t738 = extract<23:16>(v10647)
  t739 = extract<15:8>(v10647)
  t740 = extract<63:56>(v9783)
  t741 = extract<55:48>(v9783)
  t742 = extract<47:40>(v9783)
  t743 = extract<39:32>(v9783)
  t744 = extract<31:24>(v9783)
  t745 = extract<23:16>(v9783)
  t746 = extract<15:8>(v9783)
  t747 = extract<31:0>(v10710)
  t748 = (v10725 >> 0x1f)
  t749 = extract<63:56>(v10729)
  t750 = extract<55:48>(v10729)
  t751 = extract<47:40>(v10729)
  t752 = extract<39:32>(v10729)
  t753 = extract<31:24>(v10728)
  t754 = extract<23:16>(v10728)
  t755 = extract<15:8>(v10728)
  t756 = extract<63:56>(v10708)
  t757 = extract<55:48>(v10708)
  t758 = extract<47:40>(v10708)
  t759 = extract<39:32>(v10708)
  t760 = extract<31:24>(v10708)
  t761 = extract<23:16>(v10708)
  t762 = extract<15:8>(v10708)
  t763 = extract<63:56>(v10768)
  t764 = extract<55:48>(v10768)
  t765 = extract<47:40>(v10768)
  t766 = extract<39:32>(v10768)
  t767 = extract<31:24>(v10768)
  t768 = extract<23:16>(v10768)
  t769 = extract<15:8>(v10768)
  t770 = (v10723 - v10785)
  t771 = ((v10789 == 1) ? 0x1 : 0x0)
  t772 = (v10723 - v10799)
  t773 = (v10723 - v10840)
  t774 = extract<31:0>(v10816)
  t775 = extract<63:56>(v10723)
  t776 = extract<55:48>(v10723)
  t777 = extract<47:40>(v10723)
  t778 = extract<39:32>(v10723)
  t779 = extract<31:24>(v10723)
  t780 = extract<23:16>(v10723)
  t781 = extract<15:8>(v10723)
  t782 = extract<31:0>(v10859)
  t783 = (extract<7:0>(v10723) & (((~(v10851) & ~(v10855)) == 1) ? 0x1 : 0x0))
  t784 = zext<?>(v11601)
  t785 = extract<63:56>(v11603)
  t786 = extract<55:48>(v11603)
  t787 = extract<47:40>(v11603)
  t788 = extract<39:32>(v11603)
  t789 = extract<31:24>(v11602)
  t790 = extract<23:16>(v11602)
  t791 = extract<15:8>(v11602)
  t792 = extract<63:56>(v11618)
  t793 = extract<55:48>(v11618)
  t794 = extract<47:40>(v11618)
  t795 = extract<39:32>(v11618)
  t796 = ((((~(v10810) & ~(v10814)) == 1) ? 0x1 : 0x0) & extract<7:0>(v10723))
  t797 = zext<?>(v11645)
  t798 = extract<63:56>(v11647)
  t799 = extract<55:48>(v11647)
  t800 = extract<47:40>(v11647)
  t801 = extract<39:32>(v11647)
  t802 = extract<31:24>(v11646)
  t803 = extract<23:16>(v11646)
  t804 = extract<15:8>(v11646)
  t805 = (extract<7:0>(v10728) ^ 0x1)
  t806 = zext<?>(v11660)
  t807 = extract<63:56>(v11678)
  t808 = extract<55:48>(v11678)
  t809 = extract<47:40>(v11678)
  t810 = extract<39:32>(v11678)
  t811 = extract<31:24>(v11678)
  t812 = extract<23:16>(v11678)
  t813 = extract<15:8>(v11678)
  t814 = ((((~(v10851) & ~(v10855)) == 1) ? 0x1 : 0x0) & extract<7:0>(v10728))
  t815 = zext<?>(v11696)
  t816 = extract<63:56>(v11698)
  t817 = extract<55:48>(v11698)
  t818 = extract<47:40>(v11698)
  t819 = extract<39:32>(v11698)
  t820 = extract<31:24>(v11697)
  t821 = extract<23:16>(v11697)
  t822 = extract<15:8>(v11697)
  t823 = extract<63:56>(v11734)
  t824 = extract<55:48>(v11734)
  t825 = extract<47:40>(v11734)
  t826 = extract<39:32>(v11734)
  t827 = extract<31:24>(v11734)
  t828 = extract<23:16>(v11734)
  t829 = extract<15:8>(v11734)
  t830 = extract<63:56>(v11749)
  t831 = extract<55:48>(v11749)
  t832 = extract<47:40>(v11749)
  t833 = extract<39:32>(v11749)
  t834 = extract<31:24>(v11749)
  t835 = extract<23:16>(v11749)
  t836 = extract<15:8>(v11749)
  t837 = extract<63:56>(v11762)
  t838 = extract<55:48>(v11762)
  t839 = extract<47:40>(v11762)
  t840 = extract<39:32>(v11762)
  t841 = extract<31:24>(v11762)
  t842 = extract<23:16>(v11762)
  t843 = extract<15:8>(v11762)
  t844 = extract<63:56>(v11788)
  t845 = extract<55:48>(v11788)
  t846 = extract<47:40>(v11788)
  t847 = extract<39:32>(v11788)
  t848 = extract<31:24>(v11788)
  t849 = extract<23:16>(v11788)
  t850 = extract<15:8>(v11788)
  t851 = extract<63:56>(v11814)
  t852 = extract<55:48>(v11814)
  t853 = extract<47:40>(v11814)
  t854 = extract<39:32>(v11814)
  t855 = extract<31:24>(v11814)
  t856 = extract<23:16>(v11814)
  t857 = extract<15:8>(v11814)
  t858 = (v12013 - v12020)
  t859 = ((((v12182 == 0) ? 0x1 : 0x0) | ((v12113 == 0) ? 0x1 : 0x0)) | (((v12035 == 0) ? 0x1 : 0x0) | v10744))
  t860 = zext<?>(v12200)
  t861 = (extract<31:0>(v12037) & extract<31:0>(v12290))
  t862 = extract<63:56>(v12293)
  t863 = extract<55:48>(v12293)
  t864 = extract<47:40>(v12293)
  t865 = extract<39:32>(v12293)
  t866 = extract<31:24>(v12292)
  t867 = extract<23:16>(v12292)
  t868 = extract<15:8>(v12292)
  t869 = extract<63:56>(v12451)
  t870 = extract<55:48>(v12451)
  t871 = extract<47:40>(v12451)
  t872 = extract<39:32>(v12451)
  t873 = extract<31:24>(v12451)
  t874 = extract<23:16>(v12451)
  t875 = extract<15:8>(v12451)
  t876 = extract<63:56>(v12843)
  t877 = extract<55:48>(v12843)
  t878 = extract<47:40>(v12843)
  t879 = extract<39:32>(v12843)
  t880 = extract<31:24>(v12843)
  t881 = extract<23:16>(v12843)
  t882 = extract<15:8>(v12843)
  t883 = extract<63:56>(v12934)
  t884 = extract<55:48>(v12934)
  t885 = extract<47:40>(v12934)
  t886 = extract<39:32>(v12934)
  t887 = extract<31:24>(v12934)
  t888 = extract<23:16>(v12934)
  t889 = extract<15:8>(v12934)
  t890 = extract<31:0>(v12864)
  t891 = extract<63:56>(v13215)
  t892 = extract<55:48>(v13215)
  t893 = extract<47:40>(v13215)
  t894 = extract<39:32>(v13215)
  t895 = extract<31:24>(v13215)
  t896 = extract<23:16>(v13215)
  t897 = extract<15:8>(v13215)
  t898 = extract<63:56>(v12987)
  t899 = extract<55:48>(v12987)
  t900 = extract<47:40>(v12987)
  t901 = extract<39:32>(v12987)
  t902 = extract<31:24>(v12987)
  t903 = extract<23:16>(v12987)
  t904 = extract<15:8>(v12987)
  t905 = extract<63:56>(v13009)
  t906 = extract<55:48>(v13009)
  t907 = extract<47:40>(v13009)
  t908 = extract<39:32>(v13009)
  t909 = extract<31:24>(v13009)
  t910 = extract<23:16>(v13009)
  t911 = extract<15:8>(v13009)
  t912 = extract<63:56>(v13161)
  t913 = extract<55:48>(v13161)
  t914 = extract<47:40>(v13161)
  t915 = extract<39:32>(v13161)
  t916 = extract<31:24>(v13161)
  t917 = extract<23:16>(v13161)
  t918 = extract<15:8>(v13161)
  t919 = ((0x1 | ((v10789 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v12864)) | ((v10789 == 1) ? 0x1 : 0x0)))
  t920 = zext<?>(v13351)
  t921 = extract<63:56>(v13366)
  t922 = extract<55:48>(v13366)
  t923 = extract<47:40>(v13366)
  t924 = extract<39:32>(v13366)
  t925 = extract<31:24>(v13366)
  t926 = extract<23:16>(v13366)
  t927 = extract<15:8>(v13366)
  t928 = extract<63:56>(v13385)
  t929 = extract<55:48>(v13385)
  t930 = extract<47:40>(v13385)
  t931 = extract<39:32>(v13385)
  t932 = extract<31:24>(v13385)
  t933 = extract<23:16>(v13385)
  t934 = extract<15:8>(v13385)
  t935 = extract<63:56>(v13414)
  t936 = extract<55:48>(v13414)
  t937 = extract<47:40>(v13414)
  t938 = extract<39:32>(v13414)
  t939 = extract<31:24>(v13414)
  t940 = extract<23:16>(v13414)
  t941 = extract<15:8>(v13414)
  t942 = ((extract<7:0>(v13181) ^ 0xd4) + 0x87)
  t943 = zext<?>(v13461)
  t944 = ((extract<7:0>(v13500) ^ 0xae) + 0x1f)
  t945 = zext<?>(v13517)
  t946 = extract<63:56>(v13562)
  t947 = extract<55:48>(v13562)
  t948 = extract<47:40>(v13562)
  t949 = extract<39:32>(v13562)
  t950 = extract<31:24>(v13562)
  t951 = extract<23:16>(v13562)
  t952 = extract<15:8>(v13562)
  t953 = extract<63:56>(v13665)
  t954 = extract<55:48>(v13665)
  t955 = extract<47:40>(v13665)
  t956 = extract<39:32>(v13665)
  t957 = extract<31:24>(v13665)
  t958 = extract<23:16>(v13665)
  t959 = extract<15:8>(v13665)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181413366: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b8d1e9: mov rbp, rsp
    rbp = v2770;

    // 0x180b8d1f3: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180b8d1f8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180b8d200: mov rax, r12
    rax = v2673;

    // 0x180b8d207: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180b8d20f: mov r13, qword ptr [rax + 0x198]
    r13 = v2731;

    // 0x180b8d275: sub rdi, rcx
    rdi = t1;

    // 0x180b8d278: sub rdi, r9
    rdi = t2;

    // 0x180b8d285: add r8, rdi
    r8 = t3;

    // 0x180b8d288: imul r8, rsi
    r8 = v2908;

    // 0x180b8d29f: mov r11, rdi
    r11 = v2937;

    // 0x180b8d2b2: sub rsi, r8
    rsi = t4;

    // 0x180b8d2bf: add rdi, rsi
    rdi = t5;

    // 0x180b8d2c2: imul rdi, r11
    rdi = v2968;

    // 0x180b8d2ca: add r9, rcx
    r9 = t6;

    // 0x180b8d2cd: add r9, r8
    r9 = t7;

    // 0x180b8d2d0: add r9, rdi
    r9 = t8;

    // 0x180b8d2e4: mov rsi, rbx
    rsi = v2792;

    // 0x180b8d2e7: sub rsi, rcx
    rsi = t9;

    // 0x180b8d2f4: add rdi, rsi
    rdi = t10;

    // 0x180b8d2f7: imul rdi, r11
    rdi = v3047;

    // 0x180b8d308: add rsi, rdi
    rsi = t11;

    // 0x180b8d319: mov r8, r12
    r8 = v2809;

    // 0x180b8d31c: xor r8, rsi
    r8 = v3088;

    // 0x180b8d323: mov rcx, r8
    rcx = v3099;

    // 0x180b8d32a: mov rdi, r8
    rdi = v3099;

    // 0x180b8d33e: mov r11, r12
    r11 = v2809;

    // 0x180b8d341: xor r11, r9
    r11 = v3128;

    // 0x180b8d348: mov rcx, r11
    rcx = v3139;

    // 0x180b8d34f: mov r14, r11
    r14 = v3139;

    // 0x180b8d381: mov r9, r12
    r9 = v2809;

    // 0x180b8d384: xor r9, r8
    r9 = v3207;

    // 0x180b8d38b: mov rcx, r9
    rcx = v3218;

    // 0x180b8d392: mov r11, r9
    r11 = v3218;

    // 0x180b8d3bd: mov r11, r12
    r11 = v2809;

    // 0x180b8d3c0: xor r11, r8
    r11 = v3274;

    // 0x180b8d3c7: mov rcx, r11
    rcx = v3285;

    // 0x180b8d3ce: mov r14, r11
    r14 = v3285;

    // 0x180b8d403: mov r11, r12
    r11 = v2809;

    // 0x180b8d406: xor r11, r9
    r11 = v3357;

    // 0x180b8d40d: mov rcx, r11
    rcx = v3368;

    // 0x180b8d414: mov r14, r11
    r14 = v3368;

    // 0x180b8d43b: mov r14, rdi
    r14 = v3432;

    // 0x180b8d448: mov r11, r12
    r11 = v2809;

    // 0x180b8d44b: xor r11, r9
    r11 = v3436;

    // 0x180b8d452: mov rcx, r11
    rcx = v3447;

    // 0x180b8d459: mov rdi, r11
    rdi = v3447;

    // 0x180b8d466: mov r15, r14
    r15 = v3476;

    // 0x180b8d47e: mov r11, r12
    r11 = v2809;

    // 0x180b8d481: xor r11, r9
    r11 = v3507;

    // 0x180b8d488: mov rcx, r11
    rcx = v3518;

    // 0x180b8d48f: mov r8, r11
    r8 = v3518;

    // 0x180b8d4ad: mov r11, r12
    r11 = v2809;

    // 0x180b8d4b0: xor r11, r9
    r11 = v3565;

    // 0x180b8d4b7: mov rcx, r11
    rcx = v3576;

    // 0x180b8d4be: mov r14, r11
    r14 = v3576;

    // 0x180b8d507: sub r8, rsi
    r8 = v3665;

    // 0x180b8d50a: imul r8, r11
    r8 = v3667;

    // 0x180b8d51f: mov r14, r12
    r14 = v2809;

    // 0x180b8d522: xor r14, r11
    r14 = v3688;

    // 0x180b8d529: mov rcx, r14
    rcx = v3699;

    // 0x180b8d530: mov r15, r14
    r15 = v3699;

    // 0x180b8d55b: mov r14, r9
    r14 = v3770;

    // 0x180b8d56b: mov r11, r12
    r11 = v2809;

    // 0x180b8d56e: xor r11, r9
    r11 = v3776;

    // 0x180b8d575: mov rcx, r11
    rcx = v3787;

    // 0x180b8d57c: mov r15, r11
    r15 = v3787;

    // 0x180b8d59e: add r8, rsi
    r8 = v3675;

    // 0x180b8d5a1: mov rax, r15
    rax = v3845;

    // 0x180b8d5b8: add r15, r8
    r15 = v3863;

    // 0x180b8d5c5: mov rdi, rbx
    rdi = v2792;

    // 0x180b8d5c8: xor rdi, rsi
    rdi = t12;

    // 0x180b8d5cb: imul rdi, rsi
    rdi = t13;

    // 0x180b8d5cf: mov rcx, rdi
    rcx = v3914;

    // 0x180b8d5d2: shr rcx, 0x3c
    rcx = t14;

    // 0x180b8d5d6: mov rax, rdi
    rax = v3914;

    // 0x180b8d5d9: shr rax, 0x20
    rax = t15;

    // 0x180b8d5dd: shr rax, cl
    rax = t16;

    // 0x180b8d5e0: xor rax, rdi
    rax = t17;

    // 0x180b8d5ed: mov r9, rbx
    r9 = v2792;

    // 0x180b8d5f0: xor r9, r8
    r9 = t18;

    // 0x180b8d5f3: imul r9, r8
    r9 = t19;

    // 0x180b8d5f7: mov rcx, r9
    rcx = v3961;

    // 0x180b8d5fa: shr rcx, 0x3c
    rcx = t20;

    // 0x180b8d5fe: mov rdi, r9
    rdi = v3961;

    // 0x180b8d601: shr rdi, 0x20
    rdi = t21;

    // 0x180b8d605: shr rdi, cl
    rdi = t22;

    // 0x180b8d608: imul rax, rsi
    rax = t23;

    // 0x180b8d60c: xor rdi, r9
    rdi = t24;

    // 0x180b8d60f: imul rdi, r8
    rdi = t25;

    // 0x180b8d613: xor rdi, rax
    rdi = t26;

    // 0x180b8d620: mov r8, rbx
    r8 = v2792;

    // 0x180b8d623: xor r8, rsi
    r8 = t27;

    // 0x180b8d626: imul r8, rsi
    r8 = t28;

    // 0x180b8d62a: mov rcx, r8
    rcx = v4023;

    // 0x180b8d62d: shr rcx, 0x3c
    rcx = t29;

    // 0x180b8d631: mov r9, r8
    r9 = v4023;

    // 0x180b8d634: shr r9, 0x20
    r9 = t30;

    // 0x180b8d638: shr r9, cl
    r9 = t31;

    // 0x180b8d645: xor rcx, rdi
    rcx = t32;

    // 0x180b8d648: mov rdi, rcx
    rdi = v4054;

    // 0x180b8d64f: xor r9, r8
    r9 = t33;

    // 0x180b8d652: imul r9, rsi
    r9 = t34;

    // 0x180b8d656: xor r9, rax
    r9 = t35;

    // 0x180b8d663: xor rsi, r9
    rsi = t36;

    // 0x180b8d66a: mov r11, r13
    r11 = v2811;

    // 0x180b8d68d: imul r13, rcx
    r13 = v4136;

    // 0x180b8d691: mov rcx, rdi
    rcx = v4061;

    // 0x180b8d694: or rcx, rsi
    rcx = t37;

    // 0x180b8d697: sete sil
    rsi = t38;

    // 0x180b8d6a5: mov r8, rbx
    r8 = v2792;

    // 0x180b8d6a8: xor r8, rdi
    r8 = t39;

    // 0x180b8d6ab: imul r8, rdi
    r8 = t40;

    // 0x180b8d6af: mov rcx, r8
    rcx = v4183;

    // 0x180b8d6b2: shr rcx, 0x3c
    rcx = t41;

    // 0x180b8d6b6: mov r9, r8
    r9 = v4183;

    // 0x180b8d6b9: shr r9, 0x20
    r9 = t42;

    // 0x180b8d6bd: shr r9, cl
    r9 = t43;

    // 0x180b8d6c0: xor r9, r8
    r9 = t44;

    // 0x180b8d6c3: imul r9, rdi
    r9 = t45;

    // 0x180b8d6c7: and sil, dl
    rsi = t46;

    // 0x180b8d6ca: xor r9, rax
    r9 = t47;

    // 0x180b8d6da: xor rdx, r9
    rdx = t48;

    // 0x180b8d6e1: sete r10b
    r10 = t49;

    // 0x180b8d6ef: xor rbx, rdi
    rbx = t50;

    // 0x180b8d6f2: imul rbx, rdi
    rbx = t51;

    // 0x180b8d6f6: mov rcx, rbx
    rcx = v4275;

    // 0x180b8d6f9: shr rcx, 0x3c
    rcx = t52;

    // 0x180b8d6fd: mov rdx, rbx
    rdx = v4275;

    // 0x180b8d700: shr rdx, 0x20
    rdx = t53;

    // 0x180b8d704: shr rdx, cl
    rdx = t54;

    // 0x180b8d707: movzx ecx, sil
    rcx = t55;

    // 0x180b8d70b: and r10d, ecx
    r10 = t56;

    // 0x180b8d715: xor rdx, rbx
    rdx = t57;

    // 0x180b8d718: imul rdx, rdi
    rdx = t58;

    // 0x180b8d71c: xor rdx, rax
    rdx = t59;

    // 0x180b8d71f: sub rdx, r15
    rdx = t60;

    // 0x180b8d722: sub rdx, r13
    rdx = t61;

    // 0x180b8d72f: mov r8, r12
    r8 = v2809;

    // 0x180b8d732: xor r8, rsi
    r8 = v4361;

    // 0x180b8d739: mov rcx, r8
    rcx = v4372;

    // 0x180b8d740: mov rax, r8
    rax = v4372;

    // 0x180b8d747: shr rax, cl
    rax = v4387;

    // 0x180b8d754: add rdi, rdx
    rdi = t62;

    // 0x180b8d768: mov rsi, r12
    rsi = v2809;

    // 0x180b8d76b: xor rsi, rdx
    rsi = v4422;

    // 0x180b8d772: mov rcx, rsi
    rcx = v4433;

    // 0x180b8d779: mov r8, rsi
    r8 = v4433;

    // 0x180b8d7a4: mov r8, r12
    r8 = v2809;

    // 0x180b8d7a7: xor r8, rdx
    r8 = v4489;

    // 0x180b8d7ae: mov rcx, r8
    rcx = v4500;

    // 0x180b8d7b5: mov r9, r8
    r9 = v4500;

    // 0x180b8d7d6: imul rdi, r10
    rdi = t63;

    // 0x180b8d7dd: mov r14, qword ptr [rbp - 0x10]
    r14 = v2939;

    // 0x180b8d7e4: lea rdx, [rdi + r13]
    rdx = t64;

    // 0x180b8d7e8: add rdx, r15
    rdx = t65;

    // 0x180b8d7f5: sub r8, rdx
    r8 = t66;

    // 0x180b8d800: imul r8, r9
    r8 = v4583;

    // 0x180b8d818: mov r9, r12
    r9 = v2809;

    // 0x180b8d81b: xor r9, rcx
    r9 = v4628;

    // 0x180b8d822: mov rcx, r9
    rcx = v4639;

    // 0x180b8d829: mov r8, r9
    r8 = v4639;

    // 0x180b8d830: shr r8, cl
    r8 = v4654;

    // 0x180b8d833: mov r10, qword ptr [rbp - 0x28]
    r10 = v2673;

    // 0x180b8d837: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x180b8d83e: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2398;

    // 0x180b8d849: mov rcx, qword ptr [r10 + 0x178]
    rcx = v2057;

    // 0x180b8d854: mov r11, qword ptr [r10 + 0x50]
    r11 = v2234;

    // 0x180b8d862: mov r10, qword ptr [rbp - 0x20]
    r10 = v3007;

    // 0x180b8d866: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3069;

    // 0x180b8d8a3: xor r12, r8
    r12 = v4774;

    // 0x180b8d8aa: mov rcx, r12
    rcx = v4783;

    // 0x180b8d8b1: mov r14, r12
    r14 = v4783;

    // 0x180b8d8cb: mov rax, r14
    rax = v4832;

    // 0x180b8d8d4: sub rax, rdi
    rax = t67;

    // 0x180b8d8d7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4604;

    // 0x180b8d8db: sub rax, rdi
    rax = t68;

    // 0x180b8d8e8: add rcx, rax
    rcx = t69;

    // 0x180b8d8eb: mov r12, qword ptr [rbp - 0x48]
    r12 = v4670;

    // 0x180b8d8ef: add rdx, r12
    rdx = t70;

    // 0x180b8d8f2: add rdx, rdi
    rdx = t71;

    // 0x180b8d8ff: add rdi, rdx
    rdi = t72;

    // 0x180b8d90a: add rdi, rcx
    rdi = v4905;

    // 0x180b8d90d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4246;

    // 0x180b8d911: or rdx, qword ptr [rbp - 0x78]
    rdx = t73;

    // 0x180b8d915: add r11, rdi
    r11 = t74;

    // 0x180b8d91c: mov r9, qword ptr [rbp - 0x58]
    r9 = v2811;

    // 0x180b8d926: or r10, qword ptr [rbp - 0x30]
    r10 = v4591;

    // 0x180b8d92a: mov al, byte ptr [rbp - 1]
    rax = t75;

    // 0x180b8d92f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3816;

    // 0x180b8d933: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3647;

    // 0x180b8d93a: or rcx, rsi
    rcx = v4993;

    // 0x180b8d93d: or rdx, qword ptr [rbp - 0x80]
    rdx = t76;

    // 0x180b8d941: mov r15, qword ptr [rbp - 0x28]
    r15 = v2673;

    // 0x180b8d948: setne dl
    rdx = t77;

    // 0x180b8d94b: or dl, al
    rdx = t77;

    // 0x180b8d94d: and dl, bl
    rdx = t78;

    // 0x180b8d968: lea r8, [rdi + rax]
    r8 = v5044;

    // 0x180b8d96c: imul r8, rcx
    r8 = v5046;

    // 0x180b8d970: movzx edx, dl
    rdx = t79;

    // 0x180b8d973: and ecx, edx
    rcx = t80;

    // 0x180b8d979: or rcx, r10
    rcx = t81;

    // 0x180b8d986: mov rax, qword ptr [rbp - 0x68]
    rax = v4683;

    // 0x180b8d98e: imul rdx, rcx
    rdx = t82;

    // 0x180b8d992: add rdx, rax
    rdx = t83;

    // 0x180b8d99c: mov rax, r9
    rax = v4964;

    // 0x180b8d9a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v4696;

    // 0x180b8d9a7: mov rcx, r9
    rcx = v5130;

    // 0x180b8d9aa: and rcx, 0xffffffffffffff00
    rcx = t84;

    // 0x180b8d9b4: or rdx, rcx
    rdx = t85;

    // 0x180b8d9c5: imul r13, rdx
    r13 = t86;

    // 0x180b8d9c9: mov rcx, r9
    rcx = v5130;

    // 0x180b8d9cc: sub r13, r9
    r13 = t87;

    // 0x180b8d9cf: mov rax, rsi
    rax = v4993;

    // 0x180b8d9d2: imul r13, rsi
    r13 = v5160;

    // 0x180b8d9e0: mov rbx, r12
    rbx = v4885;

    // 0x180b8d9e7: imul rsi, rax
    rsi = v5178;

    // 0x180b8da0f: imul r15, rcx
    r15 = t88;

    // 0x180b8da1d: imul r12, rcx
    r12 = t89;

    // 0x180b8da21: add rcx, r13
    rcx = t90;

    // 0x180b8da24: sub r15, r13
    r15 = t91;

    // 0x180b8da27: mov rax, qword ptr [rbp - 0x38]
    rax = v3816;

    // 0x180b8da33: add r13, rax
    r13 = v5170;

    // 0x180b8da36: sub r12, r13
    r12 = t92;

    // 0x180b8da39: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4144;

    // 0x180b8da40: imul r12, rdx
    r12 = v5264;

    // 0x180b8da44: add rax, r12
    rax = v5274;

    // 0x180b8da47: add r12, r13
    r12 = t93;

    // 0x180b8da4a: add rcx, rax
    rcx = t94;

    // 0x180b8da4d: sub r15, rax
    r15 = t95;

    // 0x180b8da50: neg r12
    r12 = t96;

    // 0x180b8da53: mov r13, qword ptr [rbp - 0x88]
    r13 = v4309;

    // 0x180b8da5a: imul r12, r13
    r12 = t97;

    // 0x180b8da5e: add rcx, r12
    rcx = t98;

    // 0x180b8da61: sub r15, r12
    r15 = t99;

    // 0x180b8da64: imul r15, r10
    r15 = v5332;

    // 0x180b8da68: add r15, rcx
    r15 = t100;

    // 0x180b8da6b: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x180b8da77: sub rbx, r11
    rbx = v5194;

    // 0x180b8da87: imul rax, rdx
    rax = v5375;

    // 0x180b8da8b: mov rcx, rbx
    rcx = v5365;

    // 0x180b8da9e: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5399;

    // 0x180b8dabe: add r11, rsi
    r11 = v5180;

    // 0x180b8dad4: add rax, r10
    rax = v5475;

    // 0x180b8daf7: imul rax, rdx
    rax = v5523;

    // 0x180b8db05: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3476;

    // 0x180b8db13: imul rcx, r13
    rcx = t101;

    // 0x180b8db17: sub rdi, rcx
    rdi = t102;

    // 0x180b8db24: add rdi, rsi
    rdi = t103;

    // 0x180b8db27: imul rdi, qword ptr [rbp - 0x10]
    rdi = v5573;

    // 0x180b8db2c: add r8, rdx
    r8 = v5048;

    // 0x180b8db32: add r8, rcx
    r8 = t104;

    // 0x180b8db35: add r8, rdi
    r8 = t105;

    // 0x180b8db42: add rax, r8
    rax = t106;

    // 0x180b8db45: add rax, qword ptr [rbp - 0x20]
    rax = t107;

    // 0x180b8db50: pop rbp
    rbp = v2057;

    // 0x1812a1f1d: mov rbp, rsp
    rbp = v5648;

    // 0x1812a1f27: mov rax, qword ptr [r12 + 0xc0]
    rax = v5094;

    // 0x1812a1f2f: mov r13, qword ptr [r12 + 0x198]
    r13 = v5483;

    // 0x1812a1f44: imul rcx, rax
    rcx = t108;

    // 0x1812a1f48: mov rbx, rcx
    rbx = v5683;

    // 0x1812a1f52: mov rcx, rax
    rcx = v5670;

    // 0x1812a1f9e: imul rsi, rcx
    rsi = t109;

    // 0x1812a1fa9: add rdi, rsi
    rdi = t110;

    // 0x1812a1fb0: sub rdi, r8
    rdi = t111;

    // 0x1812a1fbd: add rcx, rdi
    rcx = t112;

    // 0x1812a1fe9: mov rax, r10
    rax = v5846;

    // 0x1812a1ff9: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1812a2008: add rdi, rsi
    rdi = t113;

    // 0x1812a200b: add r10, rdi
    r10 = t114;

    // 0x1812a200e: sub r10, r8
    r10 = t115;

    // 0x1812a2011: sub r10, rcx
    r10 = v5888;

    // 0x1812a201e: add r11, r10
    r11 = t116;

    // 0x1812a2021: add r8, rbx
    r8 = t117;

    // 0x1812a2024: add r8, rcx
    r8 = v5914;

    // 0x1812a202f: add r8, r11
    r8 = v5922;

    // 0x1812a206d: add r10, r11
    r10 = v5999;

    // 0x1812a2070: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1812a2082: mov r14, rdx
    r14 = v6011;

    // 0x1812a2085: xor r14, rbx
    r14 = v6013;

    // 0x1812a208c: mov rcx, r14
    rcx = v6024;

    // 0x1812a2093: mov r11, r14
    r11 = v6024;

    // 0x1812a20ae: mov r12, rdx
    r12 = v6011;

    // 0x1812a20b1: xor r12, r15
    r12 = v6053;

    // 0x1812a20b8: mov rcx, r12
    rcx = v6075;

    // 0x1812a20bf: mov rax, r12
    rax = v6075;

    // 0x1812a20f1: mov r14, rdx
    r14 = v6011;

    // 0x1812a20f8: xor r14, r11
    r14 = v6142;

    // 0x1812a20ff: mov rcx, r14
    rcx = v6164;

    // 0x1812a2106: mov r15, r14
    r15 = v6164;

    // 0x1812a211a: mov r12, rax
    r12 = v6122;

    // 0x1812a214c: xor rdx, r11
    rdx = v6257;

    // 0x1812a2153: mov rcx, rdx
    rcx = v6266;

    // 0x1812a215a: mov r15, rdx
    r15 = v6266;

    // 0x1812a216b: mov r14, qword ptr [rbp - 0x10]
    r14 = v5848;

    // 0x1812a21a0: or rcx, r11
    rcx = v6365;

    // 0x1812a21ad: imul r9, rcx
    r9 = v6379;

    // 0x1812a21be: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5352;

    // 0x1812a21c5: imul r11, qword ptr [rcx + 0xb8]
    r11 = v2054;

    // 0x1812a21d4: mov rax, qword ptr [rcx]
    rax = v4928;

    // 0x1812a21db: mov rax, qword ptr [rcx + 8]
    rax = v2059;

    // 0x1812a21e3: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1812a21eb: mov r9, qword ptr [rcx + 0x50]
    r9 = v2234;

    // 0x1812a21f6: mov r9, qword ptr [rcx + 0x78]
    r9 = v2048;

    // 0x1812a2201: mov r9, qword ptr [rcx + 0xf0]
    r9 = v2247;

    // 0x1812a220f: mov r9, qword ptr [rcx + 0x178]
    r9 = v5344;

    // 0x1812a2238: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5776;

    // 0x1812a223c: mov r8, rdx
    r8 = v6525;

    // 0x1812a223f: sub r8, rcx
    r8 = t118;

    // 0x1812a224c: add r9, r8
    r9 = t119;

    // 0x1812a224f: mov r15, qword ptr [rbp - 0x20]
    r15 = v5753;

    // 0x1812a2257: mov r12, qword ptr [rbp - 0x98]
    r12 = v5683;

    // 0x1812a225e: add rcx, r12
    rcx = t120;

    // 0x1812a2261: add rcx, r9
    rcx = v6555;

    // 0x1812a2286: mov rcx, rdx
    rcx = v6525;

    // 0x1812a2289: sub rcx, r11
    rcx = t121;

    // 0x1812a2296: add r8, rcx
    r8 = t122;

    // 0x1812a229d: add r11, r12
    r11 = t123;

    // 0x1812a22a0: add r11, r8
    r11 = v6619;

    // 0x1812a22b0: mov r9, rdx
    r9 = v6525;

    // 0x1812a22b3: sub r9, rcx
    r9 = t124;

    // 0x1812a22c0: add r8, r9
    r8 = t125;

    // 0x1812a22c3: mov r9, r8
    r9 = v6656;

    // 0x1812a2311: add r11, rdi
    r11 = t126;

    // 0x1812a2314: sub r11, rcx
    r11 = t127;

    // 0x1812a2317: sub r11, r9
    r11 = v6735;

    // 0x1812a2324: add rbx, r11
    rbx = t128;

    // 0x1812a2327: sub r8, r9
    r8 = v6656;

    // 0x1812a232a: add rcx, r12
    rcx = t129;

    // 0x1812a232d: add rcx, r9
    rcx = v6769;

    // 0x1812a2334: sub r8, rbx
    r8 = v6761;

    // 0x1812a2337: add rcx, rbx
    rcx = v6777;

    // 0x1812a233e: add rcx, r8
    rcx = v6797;

    // 0x1812a236d: add r9, rdi
    r9 = t130;

    // 0x1812a2370: sub r9, r8
    r9 = t131;

    // 0x1812a237d: add rcx, r9
    rcx = t132;

    // 0x1812a2384: add rcx, r8
    rcx = v6834;

    // 0x1812a23a1: sub rdi, rcx
    rdi = t133;

    // 0x1812a23a4: add r8, rdi
    r8 = t134;

    // 0x1812a23c5: add rsi, r9
    rsi = t135;

    // 0x1812a23c8: add r9, rdx
    r9 = t136;

    // 0x1812a23cb: sub rdx, rcx
    rdx = t137;

    // 0x1812a23ce: sub rdx, r8
    rdx = v6962;

    // 0x1812a23db: add rdi, rdx
    rdi = t138;

    // 0x1812a23de: add rcx, r12
    rcx = t139;

    // 0x1812a23e1: add rcx, r8
    rcx = v6988;

    // 0x1812a23e8: add rcx, rdi
    rcx = v6996;

    // 0x1812a2400: add rcx, rsi
    rcx = v6946;

    // 0x1812a2407: add rsi, rax
    rsi = v6946;

    // 0x1812a240a: sub rsi, rcx
    rsi = v7043;

    // 0x1812a240d: sub r9, rcx
    r9 = v6954;

    // 0x1812a2410: add r11, r12
    r11 = t140;

    // 0x1812a2413: add r11, rcx
    r11 = v7067;

    // 0x1812a241a: sub r9, rsi
    r9 = v7059;

    // 0x1812a241d: add r11, rsi
    r11 = v7075;

    // 0x1812a2424: add r11, r9
    r11 = v7095;

    // 0x1812a2431: mov rax, qword ptr [rbp - 0x88]
    rax = v6573;

    // 0x1812a2438: mov r8, rax
    r8 = v7117;

    // 0x1812a243b: xor r8, rdx
    r8 = v7115;

    // 0x1812a2442: mov rcx, r8
    rcx = v7128;

    // 0x1812a2449: mov rdi, r8
    rdi = v7128;

    // 0x1812a245d: mov rbx, rax
    rbx = v7117;

    // 0x1812a2460: mov r14, rax
    r14 = v7117;

    // 0x1812a2463: xor rbx, r9
    rbx = v7157;

    // 0x1812a246a: mov rcx, rbx
    rcx = v7170;

    // 0x1812a2471: mov rax, rbx
    rax = v7170;

    // 0x1812a24a3: mov r8, r14
    r8 = v7161;

    // 0x1812a24a6: xor r8, rdi
    r8 = v7238;

    // 0x1812a24ad: mov rcx, r8
    rcx = v7249;

    // 0x1812a24b4: mov r9, r8
    r9 = v7249;

    // 0x1812a24df: mov r9, r14
    r9 = v7161;

    // 0x1812a24e2: xor r9, r8
    r9 = v7305;

    // 0x1812a24e9: mov rcx, r9
    rcx = v7316;

    // 0x1812a24f0: mov rbx, r9
    rbx = v7316;

    // 0x1812a2523: mov r8, r14
    r8 = v7161;

    // 0x1812a2526: xor r8, rdi
    r8 = v7388;

    // 0x1812a252d: mov rcx, r8
    rcx = v7399;

    // 0x1812a2534: mov r9, r8
    r9 = v7399;

    // 0x1812a256b: mov r14, qword ptr [rbp - 0x40]
    r14 = v6011;

    // 0x1812a256f: mov rdx, r14
    rdx = v7478;

    // 0x1812a2572: xor rdx, rax
    rdx = v7476;

    // 0x1812a2579: mov rcx, rdx
    rcx = v7489;

    // 0x1812a2580: mov r8, rdx
    r8 = v7489;

    // 0x1812a2597: mov rbx, r14
    rbx = v7478;

    // 0x1812a259a: xor rbx, r9
    rbx = v7525;

    // 0x1812a25a1: mov rcx, rbx
    rcx = v7536;

    // 0x1812a25a8: mov rdx, rbx
    rdx = v7536;

    // 0x1812a25ca: mov r9, r14
    r9 = v7478;

    // 0x1812a25cd: mov rsi, r14
    rsi = v7478;

    // 0x1812a25d0: xor r9, rax
    r9 = v7587;

    // 0x1812a25d7: mov rcx, r9
    rcx = v7600;

    // 0x1812a25de: mov rbx, r9
    rbx = v7600;

    // 0x1812a2624: sub r14, rdi
    r14 = v7696;

    // 0x1812a2642: mov r9, rsi
    r9 = v7591;

    // 0x1812a2645: xor r9, r8
    r9 = v7727;

    // 0x1812a264c: mov rcx, r9
    rcx = v7738;

    // 0x1812a2653: mov rbx, r9
    rbx = v7738;

    // 0x1812a268a: mov rbx, rcx
    rbx = v7813;

    // 0x1812a269b: mov r9, rsi
    r9 = v7591;

    // 0x1812a269e: xor r9, r8
    r9 = v7819;

    // 0x1812a26a5: mov rcx, r9
    rcx = v7830;

    // 0x1812a26ac: mov rsi, r9
    rsi = v7830;

    // 0x1812a26c6: mov rax, qword ptr [rbp - 0x48]
    rax = v6412;

    // 0x1812a26ca: add rax, rdi
    rax = v7895;

    // 0x1812a26d1: add rdi, r14
    rdi = v7714;

    // 0x1812a26d4: sub rsi, rdi
    rsi = v7888;

    // 0x1812a26e1: mov r8, r11
    r8 = v7811;

    // 0x1812a26e4: xor r8, rdx
    r8 = v7932;

    // 0x1812a26eb: mov rcx, r8
    rcx = v7943;

    // 0x1812a26f2: mov rax, r8
    rax = v7943;

    // 0x1812a271a: mov r8, r11
    r8 = v7811;

    // 0x1812a271d: mov rsi, r11
    rsi = v7811;

    // 0x1812a2720: xor rsi, rdx
    rsi = v7993;

    // 0x1812a2727: mov rcx, rsi
    rcx = v8006;

    // 0x1812a272e: mov r11, rsi
    r11 = v8006;

    // 0x1812a2759: mov rdx, r8
    rdx = v7995;

    // 0x1812a275c: xor rdx, rax
    rdx = v8062;

    // 0x1812a2763: mov rcx, rdx
    rcx = v8073;

    // 0x1812a276a: mov rsi, rdx
    rsi = v8073;

    // 0x1812a279c: add rdi, r9
    rdi = v8140;

    // 0x1812a27a9: sub rbx, rdi
    rbx = v8161;

    // 0x1812a27b7: mov rax, r15
    rax = v8055;

    // 0x1812a27cb: mov rdx, r8
    rdx = v7995;

    // 0x1812a27d2: xor rdx, rax
    rdx = v8199;

    // 0x1812a27d9: mov rcx, rdx
    rcx = v8221;

    // 0x1812a27e0: mov rsi, rdx
    rsi = v8221;

    // 0x1812a2809: mov rsi, rax
    rsi = v8291;

    // 0x1812a2816: xor r8, rax
    r8 = v8295;

    // 0x1812a281d: mov rcx, r8
    rcx = v8304;

    // 0x1812a2824: mov r10, r8
    r10 = v8304;

    // 0x1812a2842: mov rcx, r10
    rcx = v8364;

    // 0x1812a2845: sub rcx, rdi
    rcx = v8371;

    // 0x1812a2848: sub rcx, rbx
    rcx = v8373;

    // 0x1812a286a: sub rdx, rdi
    rdx = v8405;

    // 0x1812a286d: sub rdx, r13
    rdx = v8407;

    // 0x1812a287a: mov r11, qword ptr [rbp - 0x40]
    r11 = v6011;

    // 0x1812a287e: xor r11, rsi
    r11 = v8423;

    // 0x1812a2885: mov rcx, r11
    rcx = v8434;

    // 0x1812a288c: mov r8, r11
    r8 = v8434;

    // 0x1812a28a8: mov rcx, r8
    rcx = v8474;

    // 0x1812a28ab: sub rcx, rdi
    rcx = v8492;

    // 0x1812a28ae: sub rcx, rbx
    rcx = v8494;

    // 0x1812a28b1: sub rcx, rax
    rcx = v8502;

    // 0x1812a28b4: mov rax, qword ptr [rbp - 0x10]
    rax = v5848;

    // 0x1812a28c7: sub rcx, rdx
    rcx = v8510;

    // 0x1812a28d7: add r14, qword ptr [rbp - 0x20]
    r14 = v7897;

    // 0x1812a28db: add r14, r9
    r14 = v8562;

    // 0x1812a28de: add r14, r13
    r14 = v8570;

    // 0x1812a28e1: add r14, rdx
    r14 = v8578;

    // 0x1812a28ee: add rdx, r14
    rdx = t141;

    // 0x1812a28f1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6338;

    // 0x1812a28f9: add rdx, rax
    rdx = v8596;

    // 0x1812a28fc: mov r8, rdx
    r8 = v8610;

    // 0x1812a2909: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6819;

    // 0x1812a290d: mov rax, qword ptr [rbp - 0x30]
    rax = v6425;

    // 0x1812a2911: sub rax, rdi
    rax = v8640;

    // 0x1812a2914: mov r13, qword ptr [rbp - 0x50]
    r13 = v7859;

    // 0x1812a2918: mov r15, r13
    r15 = v8650;

    // 0x1812a291b: or r15, qword ptr [rbp - 0x28]
    r15 = v7678;

    // 0x1812a291f: mov rdx, r15
    rdx = v8654;

    // 0x1812a2922: or rdx, qword ptr [rbp - 0x70]
    rdx = v8171;

    // 0x1812a292a: or r11, rcx
    r11 = v8604;

    // 0x1812a292d: mov rcx, rdx
    rcx = v8663;

    // 0x1812a2930: or rcx, r11
    rcx = v8681;

    // 0x1812a2933: or rcx, qword ptr [rbp - 0x60]
    rcx = v8335;

    // 0x1812a293f: add rax, rdi
    rax = v8638;

    // 0x1812a2942: mov rdx, rax
    rdx = v8719;

    // 0x1812a2945: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7018;

    // 0x1812a294c: mov r9, qword ptr [rbp - 0x38]
    r9 = v6438;

    // 0x1812a2950: sub r9, rdi
    r9 = v8731;

    // 0x1812a2965: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5352;

    // 0x1812a2973: mov r8, rcx
    r8 = v8761;

    // 0x1812a2980: or rax, r11
    rax = v8803;

    // 0x1812a298a: imul rax, r9
    rax = v8733;

    // 0x1812a298e: add rax, rdi
    rax = v8823;

    // 0x1812a2995: mov rax, qword ptr [rbp - 0x48]
    rax = v6412;

    // 0x1812a2999: sub rax, qword ptr [rbp - 0x58]
    rax = v8846;

    // 0x1812a29ab: add rbx, rax
    rbx = t142;

    // 0x1812a29ae: add rbx, r10
    rbx = t143;

    // 0x1812a29cd: mov r10, qword ptr [rbp - 0x60]
    r10 = v8335;

    // 0x1812a29d1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8663;

    // 0x1812a29d5: or rdx, r10
    rdx = v8897;

    // 0x1812a29ea: add r12, r15
    r12 = v8923;

    // 0x1812a29ed: mov rax, qword ptr [rbp - 0x70]
    rax = v8171;

    // 0x1812a29f5: sub r15, r12
    r15 = v8893;

    // 0x1812a2a02: add r14, r15
    r14 = v8947;

    // 0x1812a2a09: or r10, rax
    r10 = v8933;

    // 0x1812a2a11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6464;

    // 0x1812a2a18: sub rcx, rdi
    rcx = v8977;

    // 0x1812a2a21: or rsi, r13
    rsi = v8989;

    // 0x1812a2a24: imul rsi, rcx
    rsi = v8979;

    // 0x1812a2a28: mov rax, qword ptr [rbp - 0x78]
    rax = v6819;

    // 0x1812a2a2c: sub rax, rdi
    rax = v9007;

    // 0x1812a2a2f: sub rax, rsi
    rax = t144;

    // 0x1812a2a32: sub rcx, rsi
    rcx = t145;

    // 0x1812a2a35: add rsi, rdi
    rsi = v9003;

    // 0x1812a2a3c: add rsi, rax
    rsi = v9033;

    // 0x1812a2a3f: sub rcx, rax
    rcx = v9025;

    // 0x1812a2a46: add rcx, rsi
    rcx = v9045;

    // 0x1812a2a4d: mov rax, qword ptr [rbp - 0xd8]
    rax = v6397;

    // 0x1812a2a5b: mov rax, qword ptr [rbp - 0x100]
    rax = v5670;

    // 0x1812a2a66: mov r11, rdx
    r11 = v9099;

    // 0x1812a2a77: add r11, qword ptr [rbp - 0x98]
    r11 = v5683;

    // 0x1812a2a96: imul r13, rax
    r13 = t146;

    // 0x1812a2a9a: imul rax, rcx
    rax = t147;

    // 0x1812a2a9e: add r13, rdx
    r13 = v9127;

    // 0x1812a2aa1: add rax, rdx
    rax = v9131;

    // 0x1812a2aa9: add r11, r13
    r11 = v9111;

    // 0x1812a2aac: sub rax, r13
    rax = v9143;

    // 0x1812a2aaf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6338;

    // 0x1812a2ab7: add rax, r11
    rax = v9155;

    // 0x1812a2ac1: mov rax, qword ptr [rbp - 0xe0]
    rax = v6477;

    // 0x1812a2ac8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6573;

    // 0x1812a2acf: sub rax, rcx
    rax = v9196;

    // 0x1812a2ad2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8697;

    // 0x1812a2ada: add rax, rcx
    rax = v9198;

    // 0x1812a2ae4: mov rax, qword ptr [rbp - 0xf8]
    rax = v5859;

    // 0x1812a2aeb: sub rax, rdi
    rax = v9233;

    // 0x1812a2af2: add rax, rdi
    rax = v8729;

    // 0x1812a2afc: mov r11, r8
    r11 = v8785;

    // 0x1812a2aff: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6490;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    rcx = t148;

    // 0x1812a2b0d: mov r8, qword ptr [rbp - 0x58]
    r8 = v7995;

    // 0x1812a2b11: mov rsi, r8
    rsi = v9275;

    // 0x1812a2b14: sub rsi, rcx
    rsi = t149;

    // 0x1812a2b17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7678;

    // 0x1812a2b1f: mov rax, qword ptr [rbp - 0x40]
    rax = v6011;

    // 0x1812a2b23: sub rax, rcx
    rax = t149;

    // 0x1812a2b26: add rcx, rdi
    rcx = v9271;

    // 0x1812a2b29: sub rax, rdi
    rax = v9295;

    // 0x1812a2b2c: sub rsi, rdi
    rsi = v9279;

    // 0x1812a2b2f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7859;

    // 0x1812a2b37: sub rsi, rdi
    rsi = v9319;

    // 0x1812a2b3e: add rcx, rdi
    rcx = v9303;

    // 0x1812a2b41: sub rax, rdi
    rax = v9311;

    // 0x1812a2b44: add rcx, rsi
    rcx = v9345;

    // 0x1812a2b47: sub rax, rsi
    rax = v9353;

    // 0x1812a2b52: add rax, rcx
    rax = v9361;

    // 0x1812a2b66: mov rsi, r13
    rsi = v9268;

    // 0x1812a2b69: imul rcx, r13
    rcx = t150;

    // 0x1812a2b6d: mov rax, qword ptr [rbp - 0xd0]
    rax = v6705;

    // 0x1812a2b74: sub rsi, rax
    rsi = v9402;

    // 0x1812a2b77: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8901;

    // 0x1812a2b7f: sub rcx, rax
    rcx = v9404;

    // 0x1812a2b86: sub rcx, rdi
    rcx = v9424;

    // 0x1812a2b89: sub rsi, rdi
    rsi = v9410;

    // 0x1812a2b8c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8527;

    // 0x1812a2b94: add r10, rcx
    r10 = v9452;

    // 0x1812a2b97: sub rsi, rcx
    rsi = v9442;

    // 0x1812a2b9a: mov rax, rdx
    rax = v9171;

    // 0x1812a2ba1: add rsi, r10
    rsi = v9456;

    // 0x1812a2bab: add r8, rbx
    r8 = v8919;

    // 0x1812a2bae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8848;

    // 0x1812a2bb2: sub rdx, rbx
    rdx = v9505;

    // 0x1812a2bbf: add rcx, rdx
    rcx = t151;

    // 0x1812a2bc6: add rcx, r8
    rcx = v9497;

    // 0x1812a2bd3: sub rsi, rcx
    rsi = v9537;

    // 0x1812a2bda: add rsi, rcx
    rsi = v9529;

    // 0x1812a2bf2: mov r8, qword ptr [rbp - 0x48]
    r8 = v6412;

    // 0x1812a2bf6: sub r8, rcx
    r8 = t152;

    // 0x1812a2c03: add rsi, r8
    rsi = t153;

    // 0x1812a2c06: add rsi, qword ptr [rbp - 0xb8]
    rsi = t154;

    // 0x1812a2c1e: add r8, rsi
    r8 = v9609;

    // 0x1812a2c32: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6451;

    // 0x1812a2c3c: add rcx, qword ptr [rbp - 0x20]
    rcx = t155;

    // 0x1812a2c47: sub r15, r14
    r15 = v8939;

    // 0x1812a2c54: add rcx, r15
    rcx = v9679;

    // 0x1812a2c5b: sub r15, rcx
    r15 = v9671;

    // 0x1812a2c68: add rsi, r15
    rsi = v9701;

    // 0x1812a2c6f: add r9, r8
    r9 = v9642;

    // 0x1812a2c72: add r9, r12
    r9 = v9715;

    // 0x1812a2c75: add r9, r14
    r9 = v9723;

    // 0x1812a2c78: add r9, rcx
    r9 = v9731;

    // 0x1812a2c7b: add r9, rsi
    r9 = v9739;

    // 0x1812a2c8b: add rax, qword ptr [rbp - 0xb0]
    rax = t156;

    // 0x1812a2c92: mov r12, r11
    r12 = v9266;

    // 0x1812a2c9c: pop rbp
    rbp = v5643;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9621;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9652;

    // 0x180390c4e: mov rsp, r12
    rsp = v9773;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;

    // 0x180390c85: mov r12, rsp
    r12 = v10594;

    // 0x18136d247: mov rax, qword ptr [r12]
    rax = v8618;

    // 0x18136d255: add rcx, rax
    rcx = t166;

    // 0x18136d266: add rdx, rax
    rdx = t167;

    // 0x18136d271: add rcx, qword ptr [r12 + 0x50]
    rcx = t168;

    // 0x18136d280: add rax, rcx
    rax = t169;

    // 0x18070a9ef: mov rbp, rsp
    rbp = v10686;

    // 0x18070a9f9: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v9084;

    // 0x18070aa01: mov rax, qword ptr [r12 + 0x170]
    rax = t170;

    // 0x18070aa10: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v10647;

    // 0x18070aa18: mov edi, eax
    rdi = t171;

    // 0x18070aa1a: shr edi, 0x1f
    rdi = t172;

    // 0x18070aa25: sub rax, rsi
    rax = t173;

    // 0x18070aa2c: imul rax, rdi
    rax = t174;

    // 0x18070aa30: mov rdi, rax
    rdi = v10768;

    // 0x18070aa58: seta r10b
    r10 = t175;

    // 0x18070aa63: sub rdx, rsi
    rdx = t176;

    // 0x18070aa66: sub rdx, rdi
    rdx = t177;

    // 0x18070aa69: imul rdx, r10
    rdx = t178;

    // 0x18070aa85: seta r14b
    r14 = t179;

    // 0x18070aa93: mov rsi, rcx
    rsi = v10857;

    // 0x18070aa96: mov r11, rcx
    r11 = v10857;

    // 0x18070aa99: xor rsi, rax
    rsi = v10861;

    // 0x18070aaa0: mov rcx, rsi
    rcx = v10874;

    // 0x18070aaa7: mov rdi, rsi
    rdi = v10874;

    // 0x18070aab4: mov r9, rdi
    r9 = v10903;

    // 0x18070aac1: mov r8, r11
    r8 = v10865;

    // 0x18070aac4: xor r8, rdi
    r8 = v10912;

    // 0x18070aacb: mov rcx, r8
    rcx = v10923;

    // 0x18070aad2: mov rsi, r8
    rsi = v10923;

    // 0x18070aaea: mov r15, r9
    r15 = v10952;

    // 0x18070aafb: mov rdi, r11
    rdi = v10865;

    // 0x18070aafe: xor rdi, rax
    rdi = v10976;

    // 0x18070ab05: mov rcx, rdi
    rcx = v10998;

    // 0x18070ab0c: mov r8, rdi
    r8 = v10998;

    // 0x18070ab53: mov r13d, r10d
    r13 = t180;

    // 0x18070ab56: and r13b, bl
    r13 = t181;

    // 0x18070ab6a: mov r8, r11
    r8 = v10865;

    // 0x18070ab6d: xor r8, rdi
    r8 = v11126;

    // 0x18070ab74: mov rcx, r8
    rcx = v11137;

    // 0x18070ab7b: mov r9, r8
    r9 = v11137;

    // 0x18070abab: mov r11, rcx
    r11 = v11218;

    // 0x18070abbd: mov r9, rax
    r9 = v11222;

    // 0x18070abc0: xor r9, r8
    r9 = v11224;

    // 0x18070abc7: mov rcx, r9
    rcx = v11235;

    // 0x18070abce: mov rdi, r9
    rdi = v11235;

    // 0x18070abdf: mov r15, r11
    r15 = v11266;

    // 0x18070abf7: mov r8, rax
    r8 = v11222;

    // 0x18070abfa: xor r8, rsi
    r8 = v11297;

    // 0x18070ac01: mov rcx, r8
    rcx = v11308;

    // 0x18070ac08: mov r9, r8
    r9 = v11308;

    // 0x18070ac1c: mov r11, r9
    r11 = v11344;

    // 0x18070ac36: mov r9, rax
    r9 = v11222;

    // 0x18070ac3d: xor r9, r8
    r9 = v11366;

    // 0x18070ac44: mov rcx, r9
    rcx = v11388;

    // 0x18070ac4b: mov rdi, r9
    rdi = v11388;

    // 0x18070ac5c: mov r10, r11
    r10 = v11355;

    // 0x18070ac73: xor rax, r8
    rax = v11448;

    // 0x18070ac7a: mov rcx, rax
    rcx = v11457;

    // 0x18070ac81: mov r11, rax
    r11 = v11457;

    // 0x18070acb2: mov r9, rbx
    r9 = v10723;

    // 0x18070acc3: and bl, r14b
    rbx = t182;

    // 0x18070acd8: mov ecx, r14d
    rcx = t183;

    // 0x18070acdb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10729;

    // 0x18070acdf: and cl, dil
    rcx = t184;

    // 0x18070ace2: movzx esi, bl
    rsi = t185;

    // 0x18070ace9: mov r8, rax
    r8 = v11571;

    // 0x18070acec: or r8, rsi
    r8 = v11603;

    // 0x18070acf6: mov ebx, edi
    rbx = t172;

    // 0x18070acf8: xor bl, 1
    rbx = t186;

    // 0x18070acfb: movzx esi, r13b
    rsi = t187;

    // 0x18070ad03: movzx eax, bl
    rax = t188;

    // 0x18070ad06: or rax, rsi
    rax = t189;

    // 0x18070ad09: or rax, r15
    rax = v11664;

    // 0x18070ad0c: or rax, r8
    rax = t190;

    // 0x18070ad16: movzx ecx, cl
    rcx = t191;

    // 0x18070ad20: or rax, rcx
    rax = t192;

    // 0x18070ad2d: imul rcx, rax
    rcx = t193;

    // 0x18070ad3b: add rax, rcx
    rax = t194;

    // 0x18070ad3e: imul rax, qword ptr [r12 + 0xc0]
    rax = t195;

    // 0x18070ad4e: mov rax, qword ptr [r12]
    rax = v10626;

    // 0x18070ad56: mov rax, qword ptr [r12 + 0x38]
    rax = v8827;

    // 0x18070ad6b: mov rax, qword ptr [r12 + 0x78]
    rax = v9065;

    // 0x18070ad77: mov rax, r12
    rax = v10603;

    // 0x18070ad81: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18070adb4: mov rax, qword ptr [rbp - 0x38]
    rax = v10708;

    // 0x18070adb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10768;

    // 0x18070adbc: add rax, rcx
    rax = t196;

    // 0x18070adbf: mov r11, qword ptr [rdx + rax]
    r11 = v8848;

    // 0x18070adcd: mov rsi, r11
    rsi = v11867;

    // 0x18070add0: xor rsi, rax
    rsi = t197;

    // 0x18070add3: imul rsi, rax
    rsi = t198;

    // 0x18070add7: mov rcx, rsi
    rcx = v11880;

    // 0x18070adda: shr rcx, 0x3c
    rcx = t199;

    // 0x18070adde: mov r8, rsi
    r8 = v11880;

    // 0x18070ade1: shr r8, 0x20
    r8 = t200;

    // 0x18070ade5: shr r8, cl
    r8 = t201;

    // 0x18070adf2: mov rbx, r11
    rbx = v11867;

    // 0x18070adf5: xor rbx, rdi
    rbx = t202;

    // 0x18070adf8: imul rbx, rdi
    rbx = t203;

    // 0x18070adfc: mov rcx, rbx
    rcx = v11920;

    // 0x18070adff: shr rcx, 0x3c
    rcx = t204;

    // 0x18070ae03: mov rdx, rbx
    rdx = v11920;

    // 0x18070ae06: shr rdx, 0x20
    rdx = t205;

    // 0x18070ae0a: shr rdx, cl
    rdx = t206;

    // 0x18070ae0d: xor r8, rsi
    r8 = t207;

    // 0x18070ae10: imul r8, rax
    r8 = t208;

    // 0x18070ae14: xor rdx, rbx
    rdx = t209;

    // 0x18070ae17: imul rdx, rdi
    rdx = t210;

    // 0x18070ae25: xor rsi, r9
    rsi = t211;

    // 0x18070ae32: sub rax, r12
    rax = v11980;

    // 0x18070ae41: sub r14, rsi
    r14 = t212;

    // 0x18070ae44: xor r8, rdx
    r8 = t213;

    // 0x18070ae57: sete r15b
    r15 = t214;

    // 0x18070ae5b: setne bl
    rbx = t215;

    // 0x18070ae68: mov r9, r11
    r9 = v11867;

    // 0x18070ae6b: xor r9, r8
    r9 = t216;

    // 0x18070ae6e: imul r9, r8
    r9 = t217;

    // 0x18070ae72: mov rcx, r9
    rcx = v12052;

    // 0x18070ae75: shr rcx, 0x3c
    rcx = t218;

    // 0x18070ae79: mov rdi, r9
    rdi = v12052;

    // 0x18070ae7c: shr rdi, 0x20
    rdi = t219;

    // 0x18070ae80: shr rdi, cl
    rdi = t220;

    // 0x18070ae83: xor rdi, r9
    rdi = t221;

    // 0x18070ae86: imul rdi, r8
    rdi = t222;

    // 0x18070ae8a: or bl, byte ptr [rbp - 0x18]
    rbx = t223;

    // 0x18070ae8d: xor rdi, rdx
    rdi = t224;

    // 0x18070ae9a: xor r8, rdi
    r8 = t225;

    // 0x18070ae9d: setne dil
    rdi = t226;

    // 0x18070aeab: mov r13, r11
    r13 = v11867;

    // 0x18070aeae: xor r13, r9
    r13 = t227;

    // 0x18070aeb1: imul r13, r9
    r13 = t228;

    // 0x18070aeb5: mov rcx, r13
    rcx = v12128;

    // 0x18070aeb8: shr rcx, 0x3c
    rcx = t229;

    // 0x18070aebc: mov r10, r13
    r10 = v12128;

    // 0x18070aebf: shr r10, 0x20
    r10 = t230;

    // 0x18070aec3: shr r10, cl
    r10 = t231;

    // 0x18070aec6: xor r10, r13
    r10 = t232;

    // 0x18070aec9: imul r10, r9
    r10 = t233;

    // 0x18070aecd: xor r10, rdx
    r10 = t234;

    // 0x18070aeda: xor rcx, r10
    rcx = t235;

    // 0x18070aedd: setne r9b
    r9 = t236;

    // 0x18070aee1: or r9b, dil
    r9 = t237;

    // 0x18070aee4: or r9b, bl
    r9 = t238;

    // 0x18070aee7: movzx edi, r9b
    rdi = t239;

    // 0x18070aeeb: imul rdi, r14
    rdi = t240;

    // 0x18070aef9: sub rax, rsi
    rax = t241;

    // 0x18070aefc: sub rax, rdi
    rax = t242;

    // 0x18070aeff: add rsi, r12
    rsi = v11973;

    // 0x18070af02: add rsi, rdi
    rsi = t243;

    // 0x18070af05: mov rbx, qword ptr [rbp - 0x98]
    rbx = v10816;

    // 0x18070af0c: imul rax, rbx
    rax = t244;

    // 0x18070af10: add rsi, rax
    rsi = t245;

    // 0x18070af1d: mov rsi, qword ptr [rax + rsi]
    rsi = v8848;

    // 0x18070af26: or rcx, r8
    rcx = t246;

    // 0x18070af29: sete al
    rax = t247;

    // 0x18070af2c: and r15d, eax
    r15 = t248;

    // 0x18070af37: add rsi, r11
    rsi = v11867;

    // 0x18070af3e: sub rax, rsi
    rax = t249;

    // 0x18070af41: mov r10, qword ptr [rbp - 0x18]
    r10 = v10729;

    // 0x18070af45: imul rax, r10
    rax = t250;

    // 0x18070af49: mov rdi, r9
    rdi = v12208;

    // 0x18070af4c: sub rdi, rsi
    rdi = t251;

    // 0x18070af4f: sub rdi, rax
    rdi = t252;

    // 0x18070af52: mov rcx, rax
    rcx = v12335;

    // 0x18070af55: imul rdi, rbx
    rdi = t253;

    // 0x18070af59: mov r8, rdi
    r8 = v12359;

    // 0x18070af5c: mov rax, qword ptr [rbp - 0x38]
    rax = v10708;

    // 0x18070af60: sub rax, rsi
    rax = t254;

    // 0x18070af63: add rax, qword ptr [rbp - 0x10]
    rax = t255;

    // 0x18070af67: sub rax, rcx
    rax = t256;

    // 0x18070af6a: lea rdi, [rsi + rcx]
    rdi = t257;

    // 0x18070af6e: add rdi, r8
    rdi = t258;

    // 0x18070af71: sub rax, r8
    rax = t259;

    // 0x18070af7e: xor r11, r8
    r11 = t260;

    // 0x18070af81: imul r11, r8
    r11 = t261;

    // 0x18070af85: mov rcx, r11
    rcx = v12418;

    // 0x18070af88: shr rcx, 0x3c
    rcx = t262;

    // 0x18070af8c: mov r9, r11
    r9 = v12418;

    // 0x18070af8f: shr r9, 0x20
    r9 = t263;

    // 0x18070af93: shr r9, cl
    r9 = t264;

    // 0x18070af96: imul rax, qword ptr [rbp - 0x88]
    rax = t265;

    // 0x18070af9e: mov rax, qword ptr [rax + rdi]
    rax = v8848;

    // 0x18070afa6: xor r9, r11
    r9 = t266;

    // 0x18070afa9: imul r9, r8
    r9 = t267;

    // 0x18070afad: xor r9, rdx
    r9 = t268;

    // 0x18070afba: add rcx, r9
    rcx = t269;

    // 0x18070afbd: imul rcx, r15
    rcx = t270;

    // 0x18070afcb: mov rax, rdx
    rax = v12496;

    // 0x18070afce: sub rax, rcx
    rax = t271;

    // 0x18070afd1: imul rax, r10
    rax = t272;

    // 0x18070afd5: add rax, rcx
    rax = t273;

    // 0x18070afe2: mov r8, qword ptr [rbp - 0x20]
    r8 = v10865;

    // 0x18070afe6: xor r8, rdi
    r8 = v12520;

    // 0x18070afed: mov rcx, r8
    rcx = v12531;

    // 0x18070aff4: mov r9, r8
    r9 = v12531;

    // 0x18070b013: sub r8, rax
    r8 = t274;

    // 0x18070b016: mov r12, qword ptr [rbp - 0x40]
    r12 = v11647;

    // 0x18070b01a: imul r8, r12
    r8 = t275;

    // 0x18070b01e: sub r9, rax
    r9 = t276;

    // 0x18070b021: sub r9, r8
    r9 = t277;

    // 0x18070b02e: mov r11, qword ptr [rbp - 0x28]
    r11 = v11222;

    // 0x18070b032: xor r11, r10
    r11 = v12610;

    // 0x18070b039: mov rcx, r11
    rcx = v12621;

    // 0x18070b040: mov rdi, r11
    rdi = v12621;

    // 0x18070b054: add rcx, r9
    rcx = t278;

    // 0x18070b069: mov r13, qword ptr [rbp - 0x48]
    r13 = v11266;

    // 0x18070b071: mov r9, rdi
    r9 = v12671;

    // 0x18070b074: sub r9, rax
    r9 = t279;

    // 0x18070b077: sub r9, r8
    r9 = t280;

    // 0x18070b07a: add r8, rcx
    r8 = v12590;

    // 0x18070b07d: sub r9, rcx
    r9 = v12705;

    // 0x18070b080: lea rcx, [rax + r8]
    rcx = t281;

    // 0x18070b084: sub rdx, rcx
    rdx = t282;

    // 0x18070b087: mov r15, qword ptr [rbp - 0x50]
    r15 = v11603;

    // 0x18070b08b: imul rdx, r15
    rdx = t283;

    // 0x18070b08f: sub r9, rdx
    r9 = t284;

    // 0x18070b09c: add r10, r9
    r10 = t285;

    // 0x18070b09f: mov r11, qword ptr [rbp - 0x58]
    r11 = v11571;

    // 0x18070b0a7: add rcx, rdx
    rcx = t286;

    // 0x18070b0aa: add rcx, r10
    rcx = v12769;

    // 0x18070b0b7: sub r9, rcx
    r9 = t287;

    // 0x18070b0ba: add rax, qword ptr [rbp - 0x60]
    rax = t288;

    // 0x18070b0be: add rax, r8
    rax = t289;

    // 0x18070b0c1: add rax, rdx
    rax = t290;

    // 0x18070b0c4: add rax, r10
    rax = v12811;

    // 0x18070b0d1: add rdx, rax
    rdx = t291;

    // 0x18070b0d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v11698;

    // 0x18070b0db: imul r9, rdi
    r9 = t292;

    // 0x18070b0df: add rdx, r9
    rdx = t293;

    // 0x18070b0f0: mov r14, qword ptr [rbp - 0x90]
    r14 = v10723;

    // 0x18070b0f7: xor r9, r14
    r9 = t294;

    // 0x18070b0fa: mov rax, qword ptr [rbp - 0xb0]
    rax = v11762;

    // 0x18070b101: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11827;

    // 0x18070b105: sub rax, rcx
    rax = v12873;

    // 0x18070b108: sub rax, r9
    rax = t295;

    // 0x18070b115: add r8, rax
    r8 = t296;

    // 0x18070b118: mov rdx, r12
    rdx = v12588;

    // 0x18070b11b: or rdx, qword ptr [rbp - 0x18]
    rdx = t297;

    // 0x18070b11f: mov r10, rdx
    r10 = v12905;

    // 0x18070b122: or r10, r15
    r10 = t298;

    // 0x18070b125: mov rbx, r13
    rbx = v12689;

    // 0x18070b128: mov rax, r13
    rax = v12689;

    // 0x18070b12b: or rbx, r11
    rbx = v12763;

    // 0x18070b12e: mov r12, r11
    r12 = v12763;

    // 0x18070b131: or rbx, r10
    rbx = v12914;

    // 0x18070b134: mov r10, rbx
    r10 = v12934;

    // 0x18070b137: mov r13, rbx
    r13 = v12934;

    // 0x18070b13e: mov r11, qword ptr [rbp - 0x78]
    r11 = v12293;

    // 0x18070b142: or r10, r11
    r10 = t299;

    // 0x18070b145: imul r10, r8
    r10 = t300;

    // 0x18070b149: add r9, rcx
    r9 = v12866;

    // 0x18070b156: add r8, r9
    r8 = t301;

    // 0x18070b159: add r8, r10
    r8 = t302;

    // 0x18070b15c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v11788;

    // 0x18070b163: sub rbx, rsi
    rbx = t303;

    // 0x18070b166: imul rbx, r13
    rbx = t304;

    // 0x18070b16a: add rbx, rsi
    rbx = t305;

    // 0x18070b177: xor rsi, r14
    rsi = t306;

    // 0x18070b17a: add rsi, qword ptr [rbp - 0x68]
    rsi = t307;

    // 0x18070b17e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11814;

    // 0x18070b185: sub rcx, rsi
    rcx = t308;

    // 0x18070b192: add rcx, r9
    rcx = t309;

    // 0x18070b195: or rdx, rax
    rdx = v12905;

    // 0x18070b198: or rdx, r11
    rdx = t310;

    // 0x18070b19b: mov r13, r11
    r13 = v12956;

    // 0x18070b19e: imul rdx, rcx
    rdx = t311;

    // 0x18070b1a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v12451;

    // 0x18070b1a6: sub r10, rsi
    r10 = t312;

    // 0x18070b1a9: sub r10, rdx
    r10 = t313;

    // 0x18070b1ac: add r10, r9
    r10 = t314;

    // 0x18070b1af: imul r10, r15
    r10 = t315;

    // 0x18070b1b3: mov r9, r12
    r9 = v12932;

    // 0x18070b1b6: or r9, rdi
    r9 = v12837;

    // 0x18070b1b9: mov r15, rdi
    r15 = v12837;

    // 0x18070b1bc: sub rcx, rdx
    rcx = t316;

    // 0x18070b1bf: sub rcx, r10
    rcx = t317;

    // 0x18070b1c2: imul rcx, r9
    rcx = t318;

    // 0x18070b1c6: add rdx, rsi
    rdx = t319;

    // 0x18070b1c9: add rdx, r10
    rdx = t320;

    // 0x18070b1d6: add rsi, rdx
    rsi = t321;

    // 0x18070b1d9: add rsi, rcx
    rsi = t322;

    // 0x18070b1dc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11200;

    // 0x18070b1ea: mov edx, r14d
    rdx = t323;

    // 0x18070b1ed: mov rax, r14
    rax = v12864;

    // 0x18070b1f0: not dl
    rdx = t324;

    // 0x18070b1f2: mov r11, qword ptr [rbp - 0x38]
    r11 = v10708;

    // 0x18070b1f6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11842;

    // 0x18070b1fd: sub r11, rdi
    r11 = v13185;

    // 0x18070b200: mov r14b, byte ptr [rbp - 1]
    r14 = t325;

    // 0x18070b204: or dl, r14b
    rdx = t326;

    // 0x18070b20e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10603;

    // 0x18070b215: mov r9, qword ptr [rbp - 0x20]
    r9 = v12843;

    // 0x18070b22b: setne sil
    rsi = t327;

    // 0x18070b239: imul r10, r13
    r10 = t328;

    // 0x18070b247: lea r9, [r10 + r8]
    r9 = t329;

    // 0x18070b24b: imul r9, qword ptr [rbp - 0x18]
    r9 = t330;

    // 0x18070b250: mov r12, qword ptr [rbp - 0x48]
    r12 = v11266;

    // 0x18070b254: or r12, qword ptr [rbp - 0x40]
    r12 = v11647;

    // 0x18070b258: sub r10, r9
    r10 = t331;

    // 0x18070b265: add rbx, r10
    rbx = t332;

    // 0x18070b268: imul rbx, r12
    rbx = t333;

    // 0x18070b26c: or sil, r14b
    rsi = t334;

    // 0x18070b26f: and sil, dl
    rsi = t335;

    // 0x18070b272: sub r10, rbx
    r10 = t336;

    // 0x18070b275: add r8, r10
    r8 = t337;

    // 0x18070b278: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11618;

    // 0x18070b27f: imul r8, rdx
    r8 = t338;

    // 0x18070b283: or rdx, r15
    rdx = t339;

    // 0x18070b286: movzx esi, sil
    rsi = t340;

    // 0x18070b28a: or rdx, rsi
    rdx = t341;

    // 0x18070b28d: imul rdx, r11
    rdx = t342;

    // 0x18070b291: add rdx, rdi
    rdx = v13362;

    // 0x18070b29b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11734;

    // 0x18070b2a9: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10710;

    // 0x18070b2b0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12451;

    // 0x18070b2b4: sub rdx, rsi
    rdx = t343;

    // 0x18070b2b7: imul rdx, qword ptr [rbp - 0x30]
    rdx = t344;

    // 0x18070b2bc: add rdx, rsi
    rdx = t345;

    // 0x18070b2c6: mov rdi, rax
    rdi = v13181;

    // 0x18070b2c9: xor al, 0xd4
    rax = t346;

    // 0x18070b2cb: add al, 0x87
    rax = t347;

    // 0x18070b2cd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v11829;

    // 0x18070b2d4: mov rdx, r12
    rdx = v13450;

    // 0x18070b2de: movzx eax, al
    rax = t348;

    // 0x18070b2e1: or rax, rdx
    rax = v13463;

    // 0x18070b2ee: imul rsi, rax
    rsi = t349;

    // 0x18070b2fc: imul r11, rax
    r11 = t350;

    // 0x18070b300: mov rax, r12
    rax = v13450;

    // 0x18070b303: add rax, r11
    rax = v13480;

    // 0x18070b306: imul rax, qword ptr [rbp - 0xf8]
    rax = t351;

    // 0x18070b30e: mov r12, rax
    r12 = v13494;

    // 0x18070b311: mov rax, rdi
    rax = v13433;

    // 0x18070b314: xor al, 0xae
    rax = t352;

    // 0x18070b316: add al, 0x1f
    rax = t353;

    // 0x18070b318: movzx eax, al
    rax = t354;

    // 0x18070b31b: or rax, rdx
    rax = v13519;

    // 0x18070b328: imul rdx, rax
    rdx = t355;

    // 0x18070b32c: add rdx, r11
    rdx = t356;

    // 0x18070b32f: add rsi, r12
    rsi = t357;

    // 0x18070b332: sub rdx, r12
    rdx = t358;

    // 0x18070b335: imul rdx, r15
    rdx = t359;

    // 0x18070b339: add rdx, rsi
    rdx = t360;

    // 0x18070b34d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11603;

    // 0x18070b351: imul rax, rsi
    rax = t361;

    // 0x18070b35f: imul rdx, rsi
    rdx = t362;

    // 0x18070b36d: add rsi, rdx
    rsi = t363;

    // 0x18070b370: add rsi, qword ptr [rbp - 0x28]
    rsi = t364;

    // 0x18070b379: sub rdx, rsi
    rdx = v13591;

    // 0x18070b386: add rdi, rdx
    rdi = t365;

    // 0x18070b389: add rax, qword ptr [rbp - 0x60]
    rax = t366;

    // 0x18070b38d: add rax, rsi
    rax = v13635;

    // 0x18070b39a: add rdx, rax
    rdx = t367;

    // 0x18070b39d: imul rdi, r15
    rdi = t368;

    // 0x18070b3a1: add rdx, rdi
    rdx = t369;

    // 0x18070b3b5: imul rax, r13
    rax = t370;

    // 0x18070b3b9: sub r10, r8
    r10 = t371;

    // 0x18070b3c6: add rdx, r10
    rdx = t372;

    // 0x18070b3c9: imul rdx, r15
    rdx = t373;

    // 0x18070b3cd: add rax, qword ptr [rbp - 0x68]
    rax = t374;

    // 0x18070b3d1: add rax, r9
    rax = t375;

    // 0x18070b3d4: add rax, rbx
    rax = t376;

    // 0x18070b3d7: add rax, r8
    rax = t377;

    // 0x18070b3da: add rax, rdx
    rax = t378;

    // 0x18070b3e7: add rdx, rax
    rdx = t379;

    // 0x18070b3ea: add rdx, qword ptr [rbp - 0x20]
    rdx = t380;

    // 0x18070b3ee: mov r12, rcx
    r12 = v13213;

    // 0x18070b3f8: pop rbp
    rbp = v9783;

    // 0x1803fa0fe: mov rsp, r12
    rsp = v13770;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12987;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13009;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13161;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13366;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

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
    rax = v13414;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13562;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803fa10e: ret
    rsp = 0x7fff001ff0f0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t388;
    *(uint8_t*)0x7fff001fee7e = t389;
    *(uint8_t*)0x7fff001fee7d = t390;
    *(uint8_t*)0x7fff001fee7c = t391;
    *(uint8_t*)0x7fff001fee7b = t392;
    *(uint8_t*)0x7fff001fee7a = t393;
    *(uint8_t*)0x7fff001fee79 = t394;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t402;
    *(uint8_t*)0x7fff001feebe = t403;
    *(uint8_t*)0x7fff001feebd = t404;
    *(uint8_t*)0x7fff001feebc = t405;
    *(uint8_t*)0x7fff001feebb = t406;
    *(uint8_t*)0x7fff001feeba = t407;
    *(uint8_t*)0x7fff001feeb9 = t408;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t409;
    *(uint8_t*)0x7fff001feec6 = t410;
    *(uint8_t*)0x7fff001feec5 = t411;
    *(uint8_t*)0x7fff001feec4 = t412;
    *(uint8_t*)0x7fff001feec3 = t413;
    *(uint8_t*)0x7fff001feec2 = t414;
    *(uint8_t*)0x7fff001feec1 = t415;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t416;
    *(uint8_t*)0x7fff001feee6 = t417;
    *(uint8_t*)0x7fff001feee5 = t418;
    *(uint8_t*)0x7fff001feee4 = t419;
    *(uint8_t*)0x7fff001feee3 = t420;
    *(uint8_t*)0x7fff001feee2 = t421;
    *(uint8_t*)0x7fff001feee1 = t422;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t423;
    *(uint8_t*)0x7fff001feefe = t424;
    *(uint8_t*)0x7fff001feefd = t425;
    *(uint8_t*)0x7fff001feefc = t426;
    *(uint8_t*)0x7fff001feefb = t427;
    *(uint8_t*)0x7fff001feefa = t428;
    *(uint8_t*)0x7fff001feef9 = t429;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t430;
    *(uint8_t*)0x7fff001fef0e = t431;
    *(uint8_t*)0x7fff001fef0d = t432;
    *(uint8_t*)0x7fff001fef0c = t433;
    *(uint8_t*)0x7fff001fef0b = t434;
    *(uint8_t*)0x7fff001fef0a = t435;
    *(uint8_t*)0x7fff001fef09 = t436;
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
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t437;
    *(uint8_t*)0x7fff001fef36 = t438;
    *(uint8_t*)0x7fff001fef35 = t439;
    *(uint8_t*)0x7fff001fef34 = t440;
    *(uint8_t*)0x7fff001fef33 = t441;
    *(uint8_t*)0x7fff001fef32 = t442;
    *(uint8_t*)0x7fff001fef31 = t443;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t451;
    *(uint8_t*)0x7fff001fef7e = t452;
    *(uint8_t*)0x7fff001fef7d = t453;
    *(uint8_t*)0x7fff001fef7c = t454;
    *(uint8_t*)0x7fff001fef7b = t455;
    *(uint8_t*)0x7fff001fef7a = t456;
    *(uint8_t*)0x7fff001fef79 = t457;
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
    *(uint8_t*)0x7fff001fefbf = t458;
    *(uint8_t*)0x7fff001fefbe = t459;
    *(uint8_t*)0x7fff001fefbd = t460;
    *(uint8_t*)0x7fff001fefbc = t461;
    *(uint8_t*)0x7fff001fefbb = t462;
    *(uint8_t*)0x7fff001fefba = t463;
    *(uint8_t*)0x7fff001fefb9 = t464;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ec336: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181413377: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181413388: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b8d1e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t458;
    *(uint8_t*)0x7fff001fee36 = t459;
    *(uint8_t*)0x7fff001fee35 = t460;
    *(uint8_t*)0x7fff001fee34 = t461;
    *(uint8_t*)0x7fff001fee33 = t462;
    *(uint8_t*)0x7fff001fee32 = t463;
    *(uint8_t*)0x7fff001fee31 = t464;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b8d203: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x180b8d22d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x38288a273021483b;

    // 0x180b8d23e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x38288a273021483c;

    // 0x180b8d250: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x9c2f36dfd0580e80;

    // 0x180b8d260: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x9c2f36dfd0580e7f;

    // 0x180b8d298: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x1a4ab10060368126;

    // 0x180b8d2c6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2939;

    // 0x180b8d2d3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t465;
    *(uint8_t*)0x7fff001fee16 = t466;
    *(uint8_t*)0x7fff001fee15 = t467;
    *(uint8_t*)0x7fff001fee14 = t468;
    *(uint8_t*)0x7fff001fee13 = t469;
    *(uint8_t*)0x7fff001fee12 = t470;
    *(uint8_t*)0x7fff001fee11 = t471;
    *(uint64_t*)0x7fff001fee10 = v3007;

    // 0x180b8d30b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v3069;

    // 0x180b8d434: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8316d88d2f181fc2;

    // 0x180b8d469: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3476;

    // 0x180b8d4f6: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3647;

    // 0x180b8d554: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbb7f1b30c7484598;

    // 0x180b8d589: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3816;

    // 0x180b8d597: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3845;

    // 0x180b8d64b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t479;
    *(uint8_t*)0x7fff001fedb6 = t480;
    *(uint8_t*)0x7fff001fedb5 = t481;
    *(uint8_t*)0x7fff001fedb4 = t482;
    *(uint8_t*)0x7fff001fedb3 = t483;
    *(uint8_t*)0x7fff001fedb2 = t484;
    *(uint8_t*)0x7fff001fedb1 = t485;
    *(uint64_t*)0x7fff001fedb0 = v4054;

    // 0x180b8d666: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t486;
    *(uint8_t*)0x7fff001fedbe = t487;
    *(uint8_t*)0x7fff001fedbd = t488;
    *(uint8_t*)0x7fff001fedbc = t489;
    *(uint8_t*)0x7fff001fedbb = t490;
    *(uint8_t*)0x7fff001fedba = t491;
    *(uint8_t*)0x7fff001fedb9 = t492;
    *(uint64_t*)0x7fff001fedb8 = v4094;

    // 0x180b8d66d: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2811;

    // 0x180b8d686: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4144;

    // 0x180b8d6dd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t493;
    *(uint8_t*)0x7fff001fedd6 = t494;
    *(uint8_t*)0x7fff001fedd5 = t495;
    *(uint8_t*)0x7fff001fedd4 = t496;
    *(uint8_t*)0x7fff001fedd3 = t497;
    *(uint8_t*)0x7fff001fedd2 = t498;
    *(uint8_t*)0x7fff001fedd1 = t499;
    *(uint64_t*)0x7fff001fedd0 = v4246;

    // 0x180b8d707: movzx ecx, sil
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x180b8d70b: and r10d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x180b8d70e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t503;
    *(uint8_t*)0x7fff001fedae = t504;
    *(uint8_t*)0x7fff001fedad = t505;
    *(uint8_t*)0x7fff001fedac = t506;
    *(uint8_t*)0x7fff001fedab = t507;
    *(uint8_t*)0x7fff001fedaa = t508;
    *(uint8_t*)0x7fff001feda9 = t509;
    *(uint64_t*)0x7fff001feda8 = v4309;

    // 0x180b8d7fc: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4591;

    // 0x180b8d804: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t510;
    *(uint8_t*)0x7fff001fede6 = t511;
    *(uint8_t*)0x7fff001fede5 = t512;
    *(uint8_t*)0x7fff001fede4 = t513;
    *(uint8_t*)0x7fff001fede3 = t514;
    *(uint8_t*)0x7fff001fede2 = t515;
    *(uint8_t*)0x7fff001fede1 = t516;
    *(uint64_t*)0x7fff001fede0 = v4604;

    // 0x180b8d83a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4670;

    // 0x180b8d845: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4683;

    // 0x180b8d850: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t517;
    *(uint8_t*)0x7fff001fedc6 = t518;
    *(uint8_t*)0x7fff001fedc5 = t519;
    *(uint8_t*)0x7fff001fedc4 = t520;
    *(uint8_t*)0x7fff001fedc3 = t521;
    *(uint8_t*)0x7fff001fedc2 = t522;
    *(uint8_t*)0x7fff001fedc1 = t523;
    *(uint64_t*)0x7fff001fedc0 = v4696;

    // 0x180b8d86a: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x37 = t524;
    *(uint8_t*)0x36 = t525;
    *(uint8_t*)0x35 = t526;
    *(uint8_t*)0x34 = t527;
    *(uint8_t*)0x33 = t528;
    *(uint8_t*)0x32 = t529;
    *(uint8_t*)0x31 = t530;
    *(uint64_t*)0x30 = v4715;

    // 0x180b8d892: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe39f255c07e57367;

    // 0x180b8d902: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4814;

    // 0x180b8d918: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t531;
    *(uint8_t*)0x7fff001fee16 = t532;
    *(uint8_t*)0x7fff001fee15 = t533;
    *(uint8_t*)0x7fff001fee14 = t534;
    *(uint8_t*)0x7fff001fee13 = t535;
    *(uint8_t*)0x7fff001fee12 = t536;
    *(uint8_t*)0x7fff001fee11 = t537;
    *(uint64_t*)0x7fff001fee10 = v4945;

    // 0x180b8d945: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t538;
    *(uint8_t*)0x7fff001fee46 = t539;
    *(uint8_t*)0x7fff001fee45 = t540;
    *(uint8_t*)0x7fff001fee44 = t541;
    *(uint8_t*)0x7fff001fee43 = t542;
    *(uint8_t*)0x7fff001fee42 = t543;
    *(uint8_t*)0x7fff001fee41 = t544;
    *(uint64_t*)0x7fff001fee40 = v4928;

    // 0x180b8d970: movzx edx, dl
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x180b8d973: and ecx, edx
    *(bytes<0>*)<sym> = t547;

    // 0x180b8d975: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4975;

    // 0x180b8d995: mov qword ptr [r15 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t548;
    *(uint8_t*)0x7fff001fef06 = t549;
    *(uint8_t*)0x7fff001fef05 = t550;
    *(uint8_t*)0x7fff001fef04 = t551;
    *(uint8_t*)0x7fff001fef03 = t552;
    *(uint8_t*)0x7fff001fef02 = t553;
    *(uint8_t*)0x7fff001fef01 = t554;
    *(uint64_t*)0x7fff001fef00 = v5094;

    // 0x180b8da6f: mov qword ptr [r12 + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t555;
    *(uint8_t*)0x7fff001fefbe = t556;
    *(uint8_t*)0x7fff001fefbd = t557;
    *(uint8_t*)0x7fff001fefbc = t558;
    *(uint8_t*)0x7fff001fefbb = t559;
    *(uint8_t*)0x7fff001fefba = t560;
    *(uint8_t*)0x7fff001fefb9 = t561;
    *(uint64_t*)0x7fff001fefb8 = v5344;

    // 0x180b8dad7: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5483;

    // 0x180b8dadf: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v5186;

    // 0x1812a1f1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t562;
    *(uint8_t*)0x7fff001fee36 = t563;
    *(uint8_t*)0x7fff001fee35 = t564;
    *(uint8_t*)0x7fff001fee34 = t565;
    *(uint8_t*)0x7fff001fee33 = t566;
    *(uint8_t*)0x7fff001fee32 = t567;
    *(uint8_t*)0x7fff001fee31 = t568;
    *(uint64_t*)0x7fff001fee30 = v5643;

    // 0x1812a1f4b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t569;
    *(uint8_t*)0x7fff001fed9e = t570;
    *(uint8_t*)0x7fff001fed9d = t571;
    *(uint8_t*)0x7fff001fed9c = t572;
    *(uint8_t*)0x7fff001fed9b = t573;
    *(uint8_t*)0x7fff001fed9a = t574;
    *(uint8_t*)0x7fff001fed99 = t575;
    *(uint64_t*)0x7fff001fed98 = v5683;

    // 0x1812a1f55: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t576;
    *(uint8_t*)0x7fff001fed36 = t577;
    *(uint8_t*)0x7fff001fed35 = t578;
    *(uint8_t*)0x7fff001fed34 = t579;
    *(uint8_t*)0x7fff001fed33 = t580;
    *(uint8_t*)0x7fff001fed32 = t581;
    *(uint8_t*)0x7fff001fed31 = t582;
    *(uint64_t*)0x7fff001fed30 = v5670;

    // 0x1812a1f73: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbef78375f6dad9cf;

    // 0x1812a1f86: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbef78375f6dad9d0;

    // 0x1812a1f8c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5753;

    // 0x1812a1fac: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t583;
    *(uint8_t*)0x7fff001fee0e = t584;
    *(uint8_t*)0x7fff001fee0d = t585;
    *(uint8_t*)0x7fff001fee0c = t586;
    *(uint8_t*)0x7fff001fee0b = t587;
    *(uint8_t*)0x7fff001fee0a = t588;
    *(uint8_t*)0x7fff001fee09 = t589;
    *(uint64_t*)0x7fff001fee08 = v5776;

    // 0x1812a1fce: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x54e7306e985260dd;

    // 0x1812a1fe2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x54e7306e985260de;

    // 0x1812a2001: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t590;
    *(uint8_t*)0x7fff001fed3e = t591;
    *(uint8_t*)0x7fff001fed3d = t592;
    *(uint8_t*)0x7fff001fed3c = t593;
    *(uint8_t*)0x7fff001fed3b = t594;
    *(uint8_t*)0x7fff001fed3a = t595;
    *(uint8_t*)0x7fff001fed39 = t596;
    *(uint64_t*)0x7fff001fed38 = v5859;

    // 0x1812a2027: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5848;

    // 0x1812a20a7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v5352;

    // 0x1812a20f4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6011;

    // 0x1812a211d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6122;

    // 0x1812a217f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa01cf53ea87dc81;

    // 0x1812a2192: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6338;

    // 0x1812a21cd: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t597;
    *(uint8_t*)0x7fff001fed5e = t598;
    *(uint8_t*)0x7fff001fed5d = t599;
    *(uint8_t*)0x7fff001fed5c = t600;
    *(uint8_t*)0x7fff001fed5b = t601;
    *(uint8_t*)0x7fff001fed5a = t602;
    *(uint8_t*)0x7fff001fed59 = t603;
    *(uint64_t*)0x7fff001fed58 = v6397;

    // 0x1812a21d7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t604;
    *(uint8_t*)0x7fff001fedee = t605;
    *(uint8_t*)0x7fff001feded = t606;
    *(uint8_t*)0x7fff001fedec = t607;
    *(uint8_t*)0x7fff001fedeb = t608;
    *(uint8_t*)0x7fff001fedea = t609;
    *(uint8_t*)0x7fff001fede9 = t610;
    *(uint64_t*)0x7fff001fede8 = v6412;

    // 0x1812a21df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t611;
    *(uint8_t*)0x7fff001fee06 = t612;
    *(uint8_t*)0x7fff001fee05 = t613;
    *(uint8_t*)0x7fff001fee04 = t614;
    *(uint8_t*)0x7fff001fee03 = t615;
    *(uint8_t*)0x7fff001fee02 = t616;
    *(uint8_t*)0x7fff001fee01 = t617;
    *(uint64_t*)0x7fff001fee00 = v6425;

    // 0x1812a21e7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t618;
    *(uint8_t*)0x7fff001fedfe = t619;
    *(uint8_t*)0x7fff001fedfd = t620;
    *(uint8_t*)0x7fff001fedfc = t621;
    *(uint8_t*)0x7fff001fedfb = t622;
    *(uint8_t*)0x7fff001fedfa = t623;
    *(uint8_t*)0x7fff001fedf9 = t624;
    *(uint64_t*)0x7fff001fedf8 = v6438;

    // 0x1812a21ef: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v6451;

    // 0x1812a21fa: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t625;
    *(uint8_t*)0x7fff001fed6e = t626;
    *(uint8_t*)0x7fff001fed6d = t627;
    *(uint8_t*)0x7fff001fed6c = t628;
    *(uint8_t*)0x7fff001fed6b = t629;
    *(uint8_t*)0x7fff001fed6a = t630;
    *(uint8_t*)0x7fff001fed69 = t631;
    *(uint64_t*)0x7fff001fed68 = v6464;

    // 0x1812a2208: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t632;
    *(uint8_t*)0x7fff001fed56 = t633;
    *(uint8_t*)0x7fff001fed55 = t634;
    *(uint8_t*)0x7fff001fed54 = t635;
    *(uint8_t*)0x7fff001fed53 = t636;
    *(uint8_t*)0x7fff001fed52 = t637;
    *(uint8_t*)0x7fff001fed51 = t638;
    *(uint64_t*)0x7fff001fed50 = v6477;

    // 0x1812a2216: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t639;
    *(uint8_t*)0x7fff001fed4e = t640;
    *(uint8_t*)0x7fff001fed4d = t641;
    *(uint8_t*)0x7fff001fed4c = t642;
    *(uint8_t*)0x7fff001fed4b = t643;
    *(uint8_t*)0x7fff001fed4a = t644;
    *(uint8_t*)0x7fff001fed49 = t645;
    *(uint64_t*)0x7fff001fed48 = v6490;

    // 0x1812a2227: mov qword ptr [rcx + r8], r10
    *(uint64_t*)0x7fff001ff0b8 = v6003;

    // 0x1812a2272: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6573;

    // 0x1812a22d4: cmp r13, r10
    *(bytes<0>*)<sym> = 0x64f7e1c3293186e9;

    // 0x1812a22e8: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x64f7e1c3293186ea;

    // 0x1812a22fd: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6705;

    // 0x1812a234f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6819;

    // 0x1812a23f9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7018;

    // 0x1812a2554: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6a44cca5fd728c07;

    // 0x1812a260c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x21;
    *(uint8_t*)0x7fff001fedce = 0x1d;
    *(uint8_t*)0x7fff001fedcd = 0x35;
    *(uint8_t*)0x7fff001fedcc = 0x2b;
    *(uint8_t*)0x7fff001fedcb = 0x75;
    *(uint8_t*)0x7fff001fedca = 0x2f;
    *(uint8_t*)0x7fff001fedc9 = 0xfa;
    *(uint64_t*)0x7fff001fedc8 = v5672;

    // 0x1812a2616: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7678;

    // 0x1812a2676: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x11a2be0df20e086b;

    // 0x1812a26b8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7859;

    // 0x1812a26cd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t646;
    *(uint8_t*)0x7fff001fee16 = t647;
    *(uint8_t*)0x7fff001fee15 = t648;
    *(uint8_t*)0x7fff001fee14 = t649;
    *(uint8_t*)0x7fff001fee13 = t650;
    *(uint8_t*)0x7fff001fee12 = t651;
    *(uint8_t*)0x7fff001fee11 = t652;
    *(uint64_t*)0x7fff001fee10 = v7897;

    // 0x1812a278b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x33;
    *(uint8_t*)0x7fff001fed8e = 0xd6;
    *(uint8_t*)0x7fff001fed8d = 0xe2;
    *(uint8_t*)0x7fff001fed8c = 0x2c;
    *(uint8_t*)0x7fff001fed8b = 0x8;
    *(uint8_t*)0x7fff001fed8a = 0x15;
    *(uint8_t*)0x7fff001fed89 = 0x10;
    *(uint64_t*)0x7fff001fed88 = v8122;

    // 0x1812a27af: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8171;

    // 0x1812a27ce: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7995;

    // 0x1812a2834: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8335;

    // 0x1812a28a1: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xd6;
    *(uint8_t*)0x7fff001fed7e = 0x2f;
    *(uint8_t*)0x7fff001fed7d = 0xe4;
    *(uint8_t*)0x7fff001fed7c = 0x73;
    *(uint8_t*)0x7fff001fed7b = 0x2e;
    *(uint8_t*)0x7fff001fed7a = 0xa5;
    *(uint8_t*)0x7fff001fed79 = 0x96;
    *(uint64_t*)0x7fff001fed78 = v8474;

    // 0x1812a28c3: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v8527;

    // 0x1812a28ff: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t653;
    *(uint8_t*)0x7fff001fed86 = t654;
    *(uint8_t*)0x7fff001fed85 = t655;
    *(uint8_t*)0x7fff001fed84 = t656;
    *(uint8_t*)0x7fff001fed83 = t657;
    *(uint8_t*)0x7fff001fed82 = t658;
    *(uint8_t*)0x7fff001fed81 = t659;
    *(uint64_t*)0x7fff001fed80 = v8610;

    // 0x1812a2926: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8663;

    // 0x1812a2937: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8697;

    // 0x1812a296c: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t660;
    *(uint8_t*)0x7fff001fee46 = t661;
    *(uint8_t*)0x7fff001fee45 = t662;
    *(uint8_t*)0x7fff001fee44 = t663;
    *(uint8_t*)0x7fff001fee43 = t664;
    *(uint8_t*)0x7fff001fee42 = t665;
    *(uint8_t*)0x7fff001fee41 = t666;
    *(uint64_t*)0x7fff001fee40 = v8618;

    // 0x1812a296f: mov qword ptr [rcx + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v8727;

    // 0x1812a2983: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8681;

    // 0x1812a2991: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t667;
    *(uint8_t*)0x7fff001fee7e = t668;
    *(uint8_t*)0x7fff001fee7d = t669;
    *(uint8_t*)0x7fff001fee7c = t670;
    *(uint8_t*)0x7fff001fee7b = t671;
    *(uint8_t*)0x7fff001fee7a = t672;
    *(uint8_t*)0x7fff001fee79 = t673;
    *(uint64_t*)0x7fff001fee78 = v8827;

    // 0x1812a299d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t674;
    *(uint8_t*)0x7fff001fedfe = t675;
    *(uint8_t*)0x7fff001fedfd = t676;
    *(uint8_t*)0x7fff001fedfc = t677;
    *(uint8_t*)0x7fff001fedfb = t678;
    *(uint8_t*)0x7fff001fedfa = t679;
    *(uint8_t*)0x7fff001fedf9 = t680;
    *(uint64_t*)0x7fff001fedf8 = v8848;

    // 0x1812a29d8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8901;

    // 0x1812a2a49: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t681;
    *(uint8_t*)0x7fff001feebe = t682;
    *(uint8_t*)0x7fff001feebd = t683;
    *(uint8_t*)0x7fff001feebc = t684;
    *(uint8_t*)0x7fff001feebb = t685;
    *(uint8_t*)0x7fff001feeba = t686;
    *(uint8_t*)0x7fff001feeb9 = t687;
    *(uint64_t*)0x7fff001feeb8 = v9065;

    // 0x1812a2a54: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t688;
    *(uint8_t*)0x7fff001feefe = t689;
    *(uint8_t*)0x7fff001feefd = t690;
    *(uint8_t*)0x7fff001feefc = t691;
    *(uint8_t*)0x7fff001feefb = t692;
    *(uint8_t*)0x7fff001feefa = t693;
    *(uint8_t*)0x7fff001feef9 = t694;
    *(uint64_t*)0x7fff001feef8 = v9084;

    // 0x1812a2aba: mov qword ptr [r8 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t695;
    *(uint8_t*)0x7fff001fef06 = t696;
    *(uint8_t*)0x7fff001fef05 = t697;
    *(uint8_t*)0x7fff001fef04 = t698;
    *(uint8_t*)0x7fff001fef03 = t699;
    *(uint8_t*)0x7fff001fef02 = t700;
    *(uint8_t*)0x7fff001fef01 = t701;
    *(uint64_t*)0x7fff001fef00 = v9177;

    // 0x1812a2add: mov qword ptr [r8 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v9214;

    // 0x1812a2af5: mov qword ptr [r8 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v9247;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    *(bytes<0>*)<sym> = t702;

    // 0x1812a2b55: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t703;
    *(uint8_t*)0x7fff001fefb6 = t704;
    *(uint8_t*)0x7fff001fefb5 = t705;
    *(uint8_t*)0x7fff001fefb4 = t706;
    *(uint8_t*)0x7fff001fefb3 = t707;
    *(uint8_t*)0x7fff001fefb2 = t708;
    *(uint8_t*)0x7fff001fefb1 = t709;
    *(uint64_t*)0x7fff001fefb0 = v9381;

    // 0x1812a2ba4: mov qword ptr [r11 + 0x178], rsi
    *(uint64_t*)0x7fff001fefb8 = v9478;

    // 0x1812a2bdd: mov qword ptr [r11 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9551;

    // 0x1812a2c21: mov qword ptr [r11 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v9621;

    // 0x1812a2c40: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t710;
    *(uint8_t*)0x7fff001fefee = t711;
    *(uint8_t*)0x7fff001fefed = t712;
    *(uint8_t*)0x7fff001fefec = t713;
    *(uint8_t*)0x7fff001fefeb = t714;
    *(uint8_t*)0x7fff001fefea = t715;
    *(uint8_t*)0x7fff001fefe9 = t716;
    *(uint64_t*)0x7fff001fefe8 = v9652;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v9787;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v9487;
    *(uint8_t*)0x7fff001ff0a6 = v9488;
    *(uint8_t*)0x7fff001ff0a5 = v9489;
    *(uint8_t*)0x7fff001ff0a4 = v9490;
    *(uint8_t*)0x7fff001ff0a3 = v9491;
    *(uint8_t*)0x7fff001ff0a2 = v9492;
    *(uint8_t*)0x7fff001ff0a1 = v9493;
    *(uint8_t*)0x7fff001ff09f = v9390;
    *(uint8_t*)0x7fff001ff09e = v9391;
    *(uint8_t*)0x7fff001ff09d = v9392;
    *(uint8_t*)0x7fff001ff09c = v9393;
    *(uint8_t*)0x7fff001ff09b = v9394;
    *(uint8_t*)0x7fff001ff09a = v9395;
    *(uint8_t*)0x7fff001ff099 = v9396;
    *(uint128_t*)0x7fff001ff098 = v9873;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t718;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2554;
    *(uint8_t*)0x7fff001ff066 = v2555;
    *(uint8_t*)0x7fff001ff065 = v2556;
    *(uint8_t*)0x7fff001ff064 = v2557;
    *(uint8_t*)0x7fff001ff063 = v2558;
    *(uint8_t*)0x7fff001ff062 = v2559;
    *(uint8_t*)0x7fff001ff061 = v2560;
    *(uint8_t*)0x7fff001ff060 = v2561;
    *(uint8_t*)0x7fff001ff05f = v2535;
    *(uint8_t*)0x7fff001ff05e = v2536;
    *(uint8_t*)0x7fff001ff05d = v2537;
    *(uint8_t*)0x7fff001ff05c = v2538;
    *(uint8_t*)0x7fff001ff05b = v2539;
    *(uint8_t*)0x7fff001ff05a = v2540;
    *(uint8_t*)0x7fff001ff059 = v2541;
    *(uint128_t*)0x7fff001ff058 = v9994;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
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
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x6000000004000000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2415;
    *(uint8_t*)0x7fff001feff6 = v2416;
    *(uint8_t*)0x7fff001feff5 = v2417;
    *(uint8_t*)0x7fff001feff4 = v2418;
    *(uint8_t*)0x7fff001feff3 = v2419;
    *(uint8_t*)0x7fff001feff2 = v2420;
    *(uint8_t*)0x7fff001feff1 = v2421;
    *(uint8_t*)0x7fff001feff0 = v2422;
    *(uint8_t*)0x7fff001fefef = v9186;
    *(uint8_t*)0x7fff001fefee = v9187;
    *(uint8_t*)0x7fff001fefed = v9188;
    *(uint8_t*)0x7fff001fefec = v9189;
    *(uint8_t*)0x7fff001fefeb = v9190;
    *(uint8_t*)0x7fff001fefea = v9191;
    *(uint8_t*)0x7fff001fefe9 = v9192;
    *(uint128_t*)0x7fff001fefe8 = v10205;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v9087;
    *(uint8_t*)0x7fff001fefe6 = v9088;
    *(uint8_t*)0x7fff001fefe5 = v9089;
    *(uint8_t*)0x7fff001fefe4 = v9090;
    *(uint8_t*)0x7fff001fefe3 = v9091;
    *(uint8_t*)0x7fff001fefe2 = v9092;
    *(uint8_t*)0x7fff001fefe1 = v9093;
    *(uint8_t*)0x7fff001fefdf = v2357;
    *(uint8_t*)0x7fff001fefde = v2358;
    *(uint8_t*)0x7fff001fefdd = v2359;
    *(uint8_t*)0x7fff001fefdc = v2360;
    *(uint8_t*)0x7fff001fefdb = v2361;
    *(uint8_t*)0x7fff001fefda = v2362;
    *(uint8_t*)0x7fff001fefd9 = v2363;
    *(uint128_t*)0x7fff001fefd8 = v10236;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2365;
    *(uint8_t*)0x7fff001fefd6 = v2366;
    *(uint8_t*)0x7fff001fefd5 = v2367;
    *(uint8_t*)0x7fff001fefd4 = v2368;
    *(uint8_t*)0x7fff001fefd3 = v2369;
    *(uint8_t*)0x7fff001fefd2 = v2370;
    *(uint8_t*)0x7fff001fefd1 = v2371;
    *(uint8_t*)0x7fff001fefcf = v2346;
    *(uint8_t*)0x7fff001fefce = v2347;
    *(uint8_t*)0x7fff001fefcd = v2348;
    *(uint8_t*)0x7fff001fefcc = v2349;
    *(uint8_t*)0x7fff001fefcb = v2350;
    *(uint8_t*)0x7fff001fefca = v2351;
    *(uint8_t*)0x7fff001fefc9 = v2352;
    *(uint128_t*)0x7fff001fefc8 = v10267;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t722;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2316;
    *(uint8_t*)0x7fff001fefb6 = v2317;
    *(uint8_t*)0x7fff001fefb5 = v2318;
    *(uint8_t*)0x7fff001fefb4 = v2319;
    *(uint8_t*)0x7fff001fefb3 = v2320;
    *(uint8_t*)0x7fff001fefb2 = v2321;
    *(uint8_t*)0x7fff001fefb1 = v2322;
    *(uint8_t*)0x7fff001fefaf = v2305;
    *(uint8_t*)0x7fff001fefae = v2306;
    *(uint8_t*)0x7fff001fefad = v2307;
    *(uint8_t*)0x7fff001fefac = v2308;
    *(uint8_t*)0x7fff001fefab = v2309;
    *(uint8_t*)0x7fff001fefaa = v2310;
    *(uint8_t*)0x7fff001fefa9 = v2311;
    *(uint128_t*)0x7fff001fefa8 = v10328;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t723;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v9074;
    *(uint8_t*)0x7fff001fefa6 = v9075;
    *(uint8_t*)0x7fff001fefa5 = v9076;
    *(uint8_t*)0x7fff001fefa4 = v9077;
    *(uint8_t*)0x7fff001fefa3 = v9078;
    *(uint8_t*)0x7fff001fefa2 = v9079;
    *(uint8_t*)0x7fff001fefa1 = v9080;
    *(uint8_t*)0x7fff001fef9f = v2275;
    *(uint8_t*)0x7fff001fef9e = v2276;
    *(uint8_t*)0x7fff001fef9d = v2277;
    *(uint8_t*)0x7fff001fef9c = v2278;
    *(uint8_t*)0x7fff001fef9b = v2279;
    *(uint8_t*)0x7fff001fef9a = v2280;
    *(uint8_t*)0x7fff001fef99 = v2281;
    *(uint128_t*)0x7fff001fef98 = v10359;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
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
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xff;
    *(uint8_t*)0x7fff001fef79 = 0xb6;
    *(uint128_t*)0x7fff001fef78 = 0x17fffb669;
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
    *(bytes<0>*)<sym> = t724;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v8836;
    *(uint8_t*)0x7fff001fef66 = v8837;
    *(uint8_t*)0x7fff001fef65 = v8838;
    *(uint8_t*)0x7fff001fef64 = v8839;
    *(uint8_t*)0x7fff001fef63 = v8840;
    *(uint8_t*)0x7fff001fef62 = v8841;
    *(uint8_t*)0x7fff001fef61 = v8842;
    *(uint8_t*)0x7fff001fef5f = v2146;
    *(uint8_t*)0x7fff001fef5e = v2147;
    *(uint8_t*)0x7fff001fef5d = v2148;
    *(uint8_t*)0x7fff001fef5c = v2149;
    *(uint8_t*)0x7fff001fef5b = v2150;
    *(uint8_t*)0x7fff001fef5a = v2151;
    *(uint8_t*)0x7fff001fef59 = v2152;
    *(uint128_t*)0x7fff001fef58 = v10480;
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
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t725;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v8775;
    *(uint8_t*)0x7fff001fef36 = v8776;
    *(uint8_t*)0x7fff001fef35 = v8777;
    *(uint8_t*)0x7fff001fef34 = v8778;
    *(uint8_t*)0x7fff001fef33 = v8779;
    *(uint8_t*)0x7fff001fef32 = v8780;
    *(uint8_t*)0x7fff001fef31 = v8781;
    *(uint8_t*)0x7fff001fef2f = v8764;
    *(uint8_t*)0x7fff001fef2e = v8765;
    *(uint8_t*)0x7fff001fef2d = v8766;
    *(uint8_t*)0x7fff001fef2c = v8767;
    *(uint8_t*)0x7fff001fef2b = v8768;
    *(uint8_t*)0x7fff001fef2a = v8769;
    *(uint8_t*)0x7fff001fef29 = v8770;
    *(uint128_t*)0x7fff001fef28 = v10571;

    // 0x18136d258: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef2f = t726;
    *(uint8_t*)0x7fff001fef2e = t727;
    *(uint8_t*)0x7fff001fef2d = t728;
    *(uint8_t*)0x7fff001fef2c = t729;
    *(uint8_t*)0x7fff001fef2b = t730;
    *(uint8_t*)0x7fff001fef2a = t731;
    *(uint8_t*)0x7fff001fef29 = t732;
    *(uint64_t*)0x7fff001fef28 = v10626;

    // 0x18136d269: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = t733;
    *(uint8_t*)0x7fff001ff0ce = t734;
    *(uint8_t*)0x7fff001ff0cd = t735;
    *(uint8_t*)0x7fff001ff0cc = t736;
    *(uint8_t*)0x7fff001ff0cb = t737;
    *(uint8_t*)0x7fff001ff0ca = t738;
    *(uint8_t*)0x7fff001ff0c9 = t739;
    *(uint64_t*)0x7fff001ff0c8 = v10647;

    // 0x18070a9ee: push rbp
    *(uint8_t*)0x7fff001fef17 = t740;
    *(uint8_t*)0x7fff001fef16 = t741;
    *(uint8_t*)0x7fff001fef15 = t742;
    *(uint8_t*)0x7fff001fef14 = t743;
    *(uint8_t*)0x7fff001fef13 = t744;
    *(uint8_t*)0x7fff001fef12 = t745;
    *(uint8_t*)0x7fff001fef11 = t746;
    *(uint64_t*)0x7fff001fef10 = v9783;

    // 0x18070aa09: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fee07 = v9885;
    *(uint8_t*)0x7fff001fee06 = v9886;
    *(uint8_t*)0x7fff001fee05 = v9887;
    *(uint8_t*)0x7fff001fee04 = v9888;
    *(uint8_t*)0x7fff001fee03 = v9889;
    *(uint8_t*)0x7fff001fee02 = v9890;
    *(uint8_t*)0x7fff001fee01 = v9891;
    *(uint64_t*)0x7fff001fee00 = v10710;

    // 0x18070aa18: mov edi, eax
    *(bytes<0>*)<sym> = t747;

    // 0x18070aa1a: shr edi, 0x1f
    *(bytes<0>*)<sym> = t748;

    // 0x18070aa1d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001feeff = t749;
    *(uint8_t*)0x7fff001feefe = t750;
    *(uint8_t*)0x7fff001feefd = t751;
    *(uint8_t*)0x7fff001feefc = t752;
    *(uint8_t*)0x7fff001feefb = t753;
    *(uint8_t*)0x7fff001feefa = t754;
    *(uint8_t*)0x7fff001feef9 = t755;
    *(uint64_t*)0x7fff001feef8 = v10729;

    // 0x18070aa28: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001feedf = t756;
    *(uint8_t*)0x7fff001feede = t757;
    *(uint8_t*)0x7fff001feedd = t758;
    *(uint8_t*)0x7fff001feedc = t759;
    *(uint8_t*)0x7fff001feedb = t760;
    *(uint8_t*)0x7fff001feeda = t761;
    *(uint8_t*)0x7fff001feed9 = t762;
    *(uint64_t*)0x7fff001feed8 = v10708;

    // 0x18070aa33: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef07 = t763;
    *(uint8_t*)0x7fff001fef06 = t764;
    *(uint8_t*)0x7fff001fef05 = t765;
    *(uint8_t*)0x7fff001fef04 = t766;
    *(uint8_t*)0x7fff001fef03 = t767;
    *(uint8_t*)0x7fff001fef02 = t768;
    *(uint8_t*)0x7fff001fef01 = t769;
    *(uint64_t*)0x7fff001fef00 = v10768;

    // 0x18070aa41: cmp rbx, rax
    *(bytes<0>*)<sym> = t770;

    // 0x18070aa44: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef0f = t771;
    *(uint8_t*)0x7fff001fef0f = t771;

    // 0x18070aa55: cmp rbx, rax
    *(bytes<0>*)<sym> = t772;

    // 0x18070aa7a: cmp rbx, rax
    *(bytes<0>*)<sym> = t773;

    // 0x18070aaf7: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001feef0 = v10865;

    // 0x18070ab23: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fee0f = 0x3a;
    *(uint8_t*)0x7fff001fee0e = 0xc5;
    *(uint8_t*)0x7fff001fee0d = 0x79;
    *(uint8_t*)0x7fff001fee0c = 0x33;
    *(uint8_t*)0x7fff001fee0b = 0xc1;
    *(uint8_t*)0x7fff001fee0a = 0xc3;
    *(uint8_t*)0x7fff001fee09 = 0x55;
    *(uint64_t*)0x7fff001fee08 = v11029;

    // 0x18070ab34: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001feee0 = v10952;

    // 0x18070ab45: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fee17 = 0x28;
    *(uint8_t*)0x7fff001fee16 = 0xf5;
    *(uint8_t*)0x7fff001fee15 = 0xc0;
    *(uint8_t*)0x7fff001fee14 = 0x4a;
    *(uint8_t*)0x7fff001fee13 = 0x59;
    *(uint8_t*)0x7fff001fee12 = 0x4f;
    *(uint8_t*)0x7fff001fee11 = 0x8d;
    *(uint64_t*)0x7fff001fee10 = v11078;

    // 0x18070ab4c: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10816;

    // 0x18070ab53: mov r13d, r10d
    *(bytes<0>*)<sym> = t774;

    // 0x18070aba1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fee2f = 0xfd;
    *(uint8_t*)0x7fff001fee2e = 0xb1;
    *(uint8_t*)0x7fff001fee2d = 0x3f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0xbe;
    *(uint8_t*)0x7fff001fee2a = 0xa5;
    *(uint8_t*)0x7fff001fee29 = 0x4e;
    *(uint64_t*)0x7fff001fee28 = v11200;

    // 0x18070abe2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11266;

    // 0x18070ac39: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001feee8 = v11222;

    // 0x18070ac5f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fee6f = 0x91;
    *(uint8_t*)0x7fff001fee6e = 0x8;
    *(uint8_t*)0x7fff001fee6d = 0x53;
    *(uint8_t*)0x7fff001fee6c = 0x83;
    *(uint8_t*)0x7fff001fee6b = 0xfb;
    *(uint8_t*)0x7fff001fee6a = 0x9b;
    *(uint8_t*)0x7fff001fee69 = 0x38;
    *(uint64_t*)0x7fff001fee68 = v11355;

    // 0x18070acb5: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001fee87 = t775;
    *(uint8_t*)0x7fff001fee86 = t776;
    *(uint8_t*)0x7fff001fee85 = t777;
    *(uint8_t*)0x7fff001fee84 = t778;
    *(uint8_t*)0x7fff001fee83 = t779;
    *(uint8_t*)0x7fff001fee82 = t780;
    *(uint8_t*)0x7fff001fee81 = t781;
    *(uint64_t*)0x7fff001fee80 = v10723;

    // 0x18070acbc: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10859;

    // 0x18070acd4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11571;

    // 0x18070acd8: mov ecx, r14d
    *(bytes<0>*)<sym> = t782;

    // 0x18070ace2: movzx esi, bl
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x18070ace5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001feec7 = t785;
    *(uint8_t*)0x7fff001feec6 = t786;
    *(uint8_t*)0x7fff001feec5 = t787;
    *(uint8_t*)0x7fff001feec4 = t788;
    *(uint8_t*)0x7fff001feec3 = t789;
    *(uint8_t*)0x7fff001feec2 = t790;
    *(uint8_t*)0x7fff001feec1 = t791;
    *(uint64_t*)0x7fff001feec0 = v11603;

    // 0x18070acef: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fee27 = t792;
    *(uint8_t*)0x7fff001fee26 = t793;
    *(uint8_t*)0x7fff001fee25 = t794;
    *(uint8_t*)0x7fff001fee24 = t795;
    *(uint8_t*)0x7fff001fee23 = t789;
    *(uint8_t*)0x7fff001fee22 = t790;
    *(uint8_t*)0x7fff001fee21 = t791;
    *(uint64_t*)0x7fff001fee20 = v11618;

    // 0x18070acfb: movzx esi, r13b
    *(bytes<0>*)<sym> = t796;
    *(bytes<0>*)<sym> = t797;

    // 0x18070acff: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001feed7 = t798;
    *(uint8_t*)0x7fff001feed6 = t799;
    *(uint8_t*)0x7fff001feed5 = t800;
    *(uint8_t*)0x7fff001feed4 = t801;
    *(uint8_t*)0x7fff001feed3 = t802;
    *(uint8_t*)0x7fff001feed2 = t803;
    *(uint8_t*)0x7fff001feed1 = t804;
    *(uint64_t*)0x7fff001feed0 = v11647;

    // 0x18070ad03: movzx eax, bl
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x18070ad0f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fee1f = t807;
    *(uint8_t*)0x7fff001fee1e = t808;
    *(uint8_t*)0x7fff001fee1d = t809;
    *(uint8_t*)0x7fff001fee1c = t810;
    *(uint8_t*)0x7fff001fee1b = t811;
    *(uint8_t*)0x7fff001fee1a = t812;
    *(uint8_t*)0x7fff001fee19 = t813;
    *(uint64_t*)0x7fff001fee18 = v11678;

    // 0x18070ad16: movzx ecx, cl
    *(bytes<0>*)<sym> = t814;
    *(bytes<0>*)<sym> = t815;

    // 0x18070ad19: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fee5f = t816;
    *(uint8_t*)0x7fff001fee5e = t817;
    *(uint8_t*)0x7fff001fee5d = t818;
    *(uint8_t*)0x7fff001fee5c = t819;
    *(uint8_t*)0x7fff001fee5b = t820;
    *(uint8_t*)0x7fff001fee5a = t821;
    *(uint8_t*)0x7fff001fee59 = t822;
    *(uint64_t*)0x7fff001fee58 = v11698;

    // 0x18070ad47: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fee3f = t823;
    *(uint8_t*)0x7fff001fee3e = t824;
    *(uint8_t*)0x7fff001fee3d = t825;
    *(uint8_t*)0x7fff001fee3c = t826;
    *(uint8_t*)0x7fff001fee3b = t827;
    *(uint8_t*)0x7fff001fee3a = t828;
    *(uint8_t*)0x7fff001fee39 = t829;
    *(uint64_t*)0x7fff001fee38 = v11734;

    // 0x18070ad52: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feeb7 = t830;
    *(uint8_t*)0x7fff001feeb6 = t831;
    *(uint8_t*)0x7fff001feeb5 = t832;
    *(uint8_t*)0x7fff001feeb4 = t833;
    *(uint8_t*)0x7fff001feeb3 = t834;
    *(uint8_t*)0x7fff001feeb2 = t835;
    *(uint8_t*)0x7fff001feeb1 = t836;
    *(uint64_t*)0x7fff001feeb0 = v11749;

    // 0x18070ad5b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fee67 = t837;
    *(uint8_t*)0x7fff001fee66 = t838;
    *(uint8_t*)0x7fff001fee65 = t839;
    *(uint8_t*)0x7fff001fee64 = t840;
    *(uint8_t*)0x7fff001fee63 = t841;
    *(uint8_t*)0x7fff001fee62 = t842;
    *(uint8_t*)0x7fff001fee61 = t843;
    *(uint64_t*)0x7fff001fee60 = v11762;

    // 0x18070ad67: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x7f;
    *(uint8_t*)0x7fff001feeaa = 0xff;
    *(uint8_t*)0x7fff001feea9 = 0xb6;
    *(uint64_t*)0x7fff001feea8 = v11775;

    // 0x18070ad70: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fee57 = t844;
    *(uint8_t*)0x7fff001fee56 = t845;
    *(uint8_t*)0x7fff001fee55 = t846;
    *(uint8_t*)0x7fff001fee54 = t847;
    *(uint8_t*)0x7fff001fee53 = t848;
    *(uint8_t*)0x7fff001fee52 = t849;
    *(uint8_t*)0x7fff001fee51 = t850;
    *(uint64_t*)0x7fff001fee50 = v11788;

    // 0x18070ad7a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v10603;

    // 0x18070ad89: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee77 = t851;
    *(uint8_t*)0x7fff001fee76 = t852;
    *(uint8_t*)0x7fff001fee75 = t853;
    *(uint8_t*)0x7fff001fee74 = t854;
    *(uint8_t*)0x7fff001fee73 = t855;
    *(uint8_t*)0x7fff001fee72 = t856;
    *(uint8_t*)0x7fff001fee71 = t857;
    *(uint64_t*)0x7fff001fee70 = v11814;

    // 0x18070ad9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v11829;

    // 0x18070adad: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11842;

    // 0x18070ae35: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11827;

    // 0x18070ae54: cmp r8, rcx
    *(bytes<0>*)<sym> = t858;

    // 0x18070aee7: movzx edi, r9b
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x18070af2c: and r15d, eax
    *(bytes<0>*)<sym> = t861;

    // 0x18070af33: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fee9f = t862;
    *(uint8_t*)0x7fff001fee9e = t863;
    *(uint8_t*)0x7fff001fee9d = t864;
    *(uint8_t*)0x7fff001fee9c = t865;
    *(uint8_t*)0x7fff001fee9b = t866;
    *(uint8_t*)0x7fff001fee9a = t867;
    *(uint8_t*)0x7fff001fee99 = t868;
    *(uint64_t*)0x7fff001fee98 = v12293;

    // 0x18070afa2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef07 = t869;
    *(uint8_t*)0x7fff001fef06 = t870;
    *(uint8_t*)0x7fff001fef05 = t871;
    *(uint8_t*)0x7fff001fef04 = t872;
    *(uint8_t*)0x7fff001fef03 = t873;
    *(uint8_t*)0x7fff001fef02 = t874;
    *(uint8_t*)0x7fff001fef01 = t875;
    *(uint64_t*)0x7fff001fef00 = v12451;

    // 0x18070b065: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001feeef = 0xa3;
    *(uint8_t*)0x7fff001feeee = 0x1d;
    *(uint8_t*)0x7fff001feeed = 0x63;
    *(uint8_t*)0x7fff001feeec = 0x63;
    *(uint8_t*)0x7fff001feeeb = 0x52;
    *(uint8_t*)0x7fff001feeea = 0x35;
    *(uint8_t*)0x7fff001feee9 = 0x70;
    *(uint64_t*)0x7fff001feee8 = v12671;

    // 0x18070b0e2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001feef7 = t876;
    *(uint8_t*)0x7fff001feef6 = t877;
    *(uint8_t*)0x7fff001feef5 = t878;
    *(uint8_t*)0x7fff001feef4 = t879;
    *(uint8_t*)0x7fff001feef3 = t880;
    *(uint8_t*)0x7fff001feef2 = t881;
    *(uint8_t*)0x7fff001feef1 = t882;
    *(uint64_t*)0x7fff001feef0 = v12843;

    // 0x18070b13a: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001feee7 = t883;
    *(uint8_t*)0x7fff001feee6 = t884;
    *(uint8_t*)0x7fff001feee5 = t885;
    *(uint8_t*)0x7fff001feee4 = t886;
    *(uint8_t*)0x7fff001feee3 = t887;
    *(uint8_t*)0x7fff001feee2 = t888;
    *(uint8_t*)0x7fff001feee1 = t889;
    *(uint64_t*)0x7fff001feee0 = v12934;

    // 0x18070b1ea: mov edx, r14d
    *(bytes<0>*)<sym> = t890;

    // 0x18070b219: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fef2f = t891;
    *(uint8_t*)0x7fff001fef2e = t892;
    *(uint8_t*)0x7fff001fef2d = t893;
    *(uint8_t*)0x7fff001fef2c = t894;
    *(uint8_t*)0x7fff001fef2b = t895;
    *(uint8_t*)0x7fff001fef2a = t896;
    *(uint8_t*)0x7fff001fef29 = t897;
    *(uint64_t*)0x7fff001fef28 = v13215;

    // 0x18070b21c: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fef67 = t898;
    *(uint8_t*)0x7fff001fef66 = t899;
    *(uint8_t*)0x7fff001fef65 = t900;
    *(uint8_t*)0x7fff001fef64 = t901;
    *(uint8_t*)0x7fff001fef63 = t902;
    *(uint8_t*)0x7fff001fef62 = t903;
    *(uint8_t*)0x7fff001fef61 = t904;
    *(uint64_t*)0x7fff001fef60 = v12987;

    // 0x18070b220: mov qword ptr [rcx + 0x78], rbx
    *(uint8_t*)0x7fff001fefa7 = t905;
    *(uint8_t*)0x7fff001fefa6 = t906;
    *(uint8_t*)0x7fff001fefa5 = t907;
    *(uint8_t*)0x7fff001fefa4 = t908;
    *(uint8_t*)0x7fff001fefa3 = t909;
    *(uint8_t*)0x7fff001fefa2 = t910;
    *(uint8_t*)0x7fff001fefa1 = t911;
    *(uint64_t*)0x7fff001fefa0 = v13009;

    // 0x18070b224: mov qword ptr [rcx + 0x80], rsi
    *(uint8_t*)0x7fff001fefaf = t912;
    *(uint8_t*)0x7fff001fefae = t913;
    *(uint8_t*)0x7fff001fefad = t914;
    *(uint8_t*)0x7fff001fefac = t915;
    *(uint8_t*)0x7fff001fefab = t916;
    *(uint8_t*)0x7fff001fefaa = t917;
    *(uint8_t*)0x7fff001fefa9 = t918;
    *(uint64_t*)0x7fff001fefa8 = v13161;

    // 0x18070b286: movzx esi, sil
    *(bytes<0>*)<sym> = t919;
    *(bytes<0>*)<sym> = t920;

    // 0x18070b294: mov qword ptr [rcx + 0xb8], rdx
    *(uint8_t*)0x7fff001fefe7 = t921;
    *(uint8_t*)0x7fff001fefe6 = t922;
    *(uint8_t*)0x7fff001fefe5 = t923;
    *(uint8_t*)0x7fff001fefe4 = t924;
    *(uint8_t*)0x7fff001fefe3 = t925;
    *(uint8_t*)0x7fff001fefe2 = t926;
    *(uint8_t*)0x7fff001fefe1 = t927;
    *(uint64_t*)0x7fff001fefe0 = v13366;

    // 0x18070b2a2: mov qword ptr [rcx + 0xc0], rdx
    *(uint8_t*)0x7fff001fefef = t928;
    *(uint8_t*)0x7fff001fefee = t929;
    *(uint8_t*)0x7fff001fefed = t930;
    *(uint8_t*)0x7fff001fefec = t931;
    *(uint8_t*)0x7fff001fefeb = t932;
    *(uint8_t*)0x7fff001fefea = t933;
    *(uint8_t*)0x7fff001fefe9 = t934;
    *(uint64_t*)0x7fff001fefe8 = v13385;

    // 0x18070b2bf: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001ff09f = t935;
    *(uint8_t*)0x7fff001ff09e = t936;
    *(uint8_t*)0x7fff001ff09d = t937;
    *(uint8_t*)0x7fff001ff09c = t938;
    *(uint8_t*)0x7fff001ff09b = t939;
    *(uint8_t*)0x7fff001ff09a = t940;
    *(uint8_t*)0x7fff001ff099 = t941;
    *(uint64_t*)0x7fff001ff098 = v13414;

    // 0x18070b2de: movzx eax, al
    *(bytes<0>*)<sym> = t942;
    *(bytes<0>*)<sym> = t943;

    // 0x18070b318: movzx eax, al
    *(bytes<0>*)<sym> = t944;
    *(bytes<0>*)<sym> = t945;

    // 0x18070b33c: mov qword ptr [rcx + 0x178], rdx
    *(uint8_t*)0x7fff001ff0a7 = t946;
    *(uint8_t*)0x7fff001ff0a6 = t947;
    *(uint8_t*)0x7fff001ff0a5 = t948;
    *(uint8_t*)0x7fff001ff0a4 = t949;
    *(uint8_t*)0x7fff001ff0a3 = t950;
    *(uint8_t*)0x7fff001ff0a2 = t951;
    *(uint8_t*)0x7fff001ff0a1 = t952;
    *(uint64_t*)0x7fff001ff0a0 = v13562;

    // 0x18070b3a4: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001ff0c7 = t953;
    *(uint8_t*)0x7fff001ff0c6 = t954;
    *(uint8_t*)0x7fff001ff0c5 = t955;
    *(uint8_t*)0x7fff001ff0c4 = t956;
    *(uint8_t*)0x7fff001ff0c3 = t957;
    *(uint8_t*)0x7fff001ff0c2 = t958;
    *(uint8_t*)0x7fff001ff0c1 = t959;
    *(uint64_t*)0x7fff001ff0c0 = v13665;

    // 0x1803fa101: call 0x180390039
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x80;
    *(uint8_t*)0x7fff001fef22 = 0x3f;
    *(uint8_t*)0x7fff001fef21 = 0xa1;
    *(uint64_t*)0x7fff001fef20 = 0x1803fa106;
```
