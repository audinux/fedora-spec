# Status: active
# Tag: Jack, MIDI
# Type: Standalone
# Category: Audio, DAW
# Screenshot: lmms.png

%global commit0 ddd993a5a257e24142e3a839fe1d7dc21d665e01

Name: lmms-mao-weekly
Version: 1.2.99
Release: 62%{?dist}
Summary: Linux MultiMedia Studio - Weekly version
URL: https://lmms.io
ExclusiveArch: x86_64 aarch64

# Because dnf does not find a carla so file
AutoReqProv: no

# - lmms itself is GPLv2+
# - included third-party code
#   - libsamplerate: GPLv2+ (but we use the system one)
# - third party code used by plugins:
#   - drumsynth files: GPLv2+ or MIT
#   - for ladspa-effecs (note that we only include cmt in the binary
#     rpm (see below):
#     - caps: GPLv2
#     - cmt: GPLv2(+?)
#     - swh: GPLv2+
#     - tap: GPLv2+
#     - calf: GPLv2+ and LGPLv2+
#   - GNU UnRTF (flp_import plugin): GPLv3+
#   - Portsmf (midi_import plugin): MIT
#   - Blip_Buffer and Gb_Snd_Emu (papu plugin): LGPLv2.1+
#   - reSID (sid plugin): GPLv2+
#   - basename.c (vst_base): Copyright only
#   - embedded zynaddsubfx plugin: GPLv2+
#     - fltk (zynaddsubfx): LGPLv2+, with exceptions (but we use
#       system's fltk)
License: GPL-2.0-or-later AND GPL-2.0-only AND (GPL-2.0-or-later OR MIT) AND GPL-3.0-or-later AND MIT AND LGPL-2.0-or-later AND (LGPL-2.0-or-later WITH LicenseRef-LGPL-exception) AND LicenseRef-Copyright-only

Vendor:       Audinux
Distribution: Audinux

# Usage: ./lmms-source.sh <tag>
#        ./lmms-source.sh master

Source0: lmms.tar.gz
Source1: lmms-source.sh

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: git
BuildRequires: perl-List-MoreUtils
BuildRequires: perl-XML-Parser
BuildRequires: pkgconfig(jack)
BuildRequires: lv2-devel
BuildRequires: suil-devel
BuildRequires: lilv-devel
BuildRequires: lame-devel
BuildRequires: stk-devel
BuildRequires: SDL2-devel
BuildRequires: portaudio-devel
BuildRequires: alsa-lib-devel
BuildRequires: pulseaudio-libs-devel
BuildRequires: libsamplerate-devel
BuildRequires: libsndfile-devel
BuildRequires: fftw3-devel
BuildRequires: fluidsynth-devel
BuildRequires: libvorbis-devel
BuildRequires: libogg-devel
BuildRequires: libgig-devel
BuildRequires: ladspa-devel
BuildRequires: stk-devel
BuildRequires: qt5-qtbase-devel
BuildRequires: qt5-qtsvg-devel
BuildRequires: qt5-linguist
BuildRequires: fltk-devel
BuildRequires: fltk-fluid
%ifarch aarch64
BuildRequires: Carla-devel
%else
BuildRequires: Carla-mao-devel
%endif
BuildRequires: bash-completion
BuildRequires: desktop-file-utils

%ifarch aarch64
Requires: Carla
%else
Requires: Carla-mao
%endif
Requires: stk
Requires: libgig

%global __provides_exclude_from ^%{_libdir}/lmms/.*$
%global __requires_exclude ^libvstbase\\.so.*$|^libZynAddSubFxCore\\.so.*$

%description
LMMS aims to be a free alternative to popular (but commercial and
closed- source) programs like FruityLoops/FL Studio, Cubase and Logic
allowing you to produce music with your computer. This includes
creation of loops, synthesizing and mixing sounds, arranging samples,
having fun with your MIDI-keyboard and much more...

LMMS combines the features of a tracker-/sequencer-program and those
of powerful synthesizers, samplers, effects etc. in a modern,
user-friendly and easy to use graphical user-interface.

Features:
 * Song-Editor for arranging the song
 * creating beats and basslines using the Beat-/Bassline-Editor
 * easy-to-use piano-roll for editing patterns and melodies
 * instrument- and effect-plugins
 * automation-editor
 * MIDI-support

%prep
%autosetup -n lmms

%build

%cmake -DWANT_SDL:BOOL=ON \
       -DWANT_PORTAUDIO:BOOL=ON \
       -DWANT_ALSA:BOOL=ON \
       -DWANT_JACK:BOOL=ON \
       -DWANT_WEAKJACK:BOOL=ON \
       -DWANT_PULSEAUDIO:BOOL=ON \
       -DWANT_MP3LAME:BOOL=ON \
       -DWANT_OGGVORBIS:BOOL=ON \
       -DWANT_LV2:BOOL=ON \
       -DWANT_SUIL:BOOL=ON \
       -DWANT_CAPS:BOOL=ON \
       -DWANT_SF2:BOOL=ON \
       -DWANT_STK:BOOL=ON \
       -DWANT_TAP:BOOL=ON \
       -DWANT_SWH:BOOL=ON \
       -DWANT_CMT:BOOL=ON \
       -DWANT_CALF:BOOL=ON \
       -DWANT_CARLA:BOOL=ON \
       -DWANT_GIG:BOOL=ON \
       -DWANT_QT5:BOOL=ON \
       -DWANT_VST:BOOL=OFF \
       -DWANT_VST_64:BOOL=ON \
       -DCMAKE_C_FLAGS="-fPIC -DPIC" \
       -DCMAKE_EXE_LINKER_FLAGS:STRING="$LDFLAGS -pie" \
       -DCMAKE_SKIP_RPATH=OFF \
       -DCMAKE_INSTALL_LIBDIR=%{_lib} \
       -DLIBEXEC_INSTALL_DIR=%{_libexecdir}

%cmake_build

%install

%cmake_install

# workaround: copy bash completion manually into install dir because it fails during cmake install
mkdir -p %{buildroot}/%{_datadir}/bash-completion/completions
cp %{_builddir}/lmms*/doc/bash-completion/lmms %{buildroot}/%{_datadir}/bash-completion/completions/lmms

desktop-file-install --vendor '' \
        --add-category=Midi \
        --add-category=Sequencer \
        --add-category=X-Jack \
        --dir %{buildroot}%{_datadir}/applications \
        %{buildroot}%{_datadir}/applications/lmms.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/lmms.desktop

%files
%doc doc/AUTHORS README.md INSTALL.txt
%license LICENSE.txt
%{_bindir}/lmms
%{_mandir}/man1/*
%{_libdir}/lmms/
%{_datadir}/lmms/
%{_datadir}/applications/lmms.desktop
%{_datadir}/icons/hicolor/*
%{_datadir}/mime/packages/lmms.xml
%{_datadir}/bash-completion/completions/lmms
%exclude %{_includedir}/lmms

%changelog
* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-62
- update to ddd993a5a257e24142e3a839fe1d7dc21d665e01

* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-61
- update to d7438656e5c3d203f3b676a1cd71d13504c39c6a

* Tue Dec 08 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-60
- update to dc2b71ed99efc3701fb1330cd3b5d709132a0466

* Wed Dec 02 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-59
- update to 8996951c0b03c8e088164e9a35c0a652d6408f92

* Sat Nov 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-58
- update to 7b03cfacfe460abe79f98e245892b3a813860178

* Mon Nov 23 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-57
- update to caab0531476a42ecec8878292e75d2ef4f681e2c

* Mon Nov 16 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-56
- update to 6b00eab040d8d51320cbaab32f54f7584b5cfe00

* Mon Nov 09 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-55
- update to 382ba0117fa604abc06957ab9c0cc27b0772a777

* Tue Nov 03 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-54
- update to af32051d171774ae2193c0978999480c78cb02ce

* Tue Oct 20 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-53
- update to 4fde529fb37115c327daadac8506870e92724f3a

* Sun Oct 18 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-52
- update to fd7c4960d4cb99fad0bdf225115fd58cc9c60e85

* Mon Sep 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-51
- update to 70aeceeff9fa3441b24d8abdc16361979086565c

* Wed Sep 09 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-50
- update to 3d97b11f3a4e4ae12a0f3ba1f354c8a8dbf75bb5

* Mon Aug 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-49
- update to 4e677cb6c6ab7ac8bec221097053753c1eb273e3

* Fri Aug 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-48
- update to dff0fbd67feb18c291640e9a6640305b6a514d59

* Sun Aug 23 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-47
- update to c6683775e57d9f9bce5871bb9e4c02413a98f88a

* Thu Jul 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-46
- update to 175ac385109dd47522e69830a9dfc0b2d22ffcb7

* Sat Jul 25 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-45
- update to 34aab9fd0609feb62abe7ac6382b7c8ec43abb1d

* Sun Jul 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-44
- update to 57eba673b3101727680d40432af63c022ba4381b

* Fri Jul 10 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-43
- update to 18dca5b00fcaae0f28403dc91a5f6915478b9104

* Thu Jul 02 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-42
- update to 1d04b4e2a872739c5f07be04b1ca78aed3a9314b

* Mon Jun 08 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-41
- update to 4cb78c4b6fbd3e05c02848567c833040296a13a9

* Sat May 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-40
- update to 68daf0661995bf059a611def0935dba460e22713

* Tue May 26 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-39
- update to ce0a4d536e79abf09a56580789d562bc364da3b3

* Fri May 15 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-38
- update to 97d652d10ee8b04b881a8839ef2e27973e84a43b

* Tue May 05 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-37
- update to 9a64272244178247255b9fbc3e882aaff2c17a3e

* Tue Apr 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-36
- update to 668e80dbaa9115b612b218c3906365d309e0e6a6

* Mon Apr 13 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-35
- update to 6f50f90b9cc424df0ebdcae6fe53e894033ad24f

* Fri Mar 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-34
- update to 098f0ed4b99b09d2a1707b5b6002e486abb092f0

* Tue Mar 03 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-33
- update to f5688e9bad227aee418777b6b77ddcba7c7a5901

* Wed Feb 25 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-32
- update to f7acf0ed4b2877472b52e9f83da9dc1c0fb31f7a

* Tue Feb 03 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-31
- update to c62b42a7c9cbcc1eb61da00808968d6dbabe2ed9

* Fri Jan 02 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-30
- update to 2db75bd5d97d4a5433865a710e06da8242a96422

* Thu Dec 25 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-29
- update to 5e8f220b9c9801029465d7579c039c15cce28266

* Wed Dec 10 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-28
- update to f0cb32ff088c604cb77a2cc4b35a53db761bcd65

* Fri Oct 03 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-27
- update to db6fc2948cc57482c48ae20d1cf4f770943851b1

* Sat Aug 30 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-26
- update to fbac56fdccc615b4efbd43dcb0a45a748e588838

* Wed Aug 13 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-25
- update to 0d6cbbdf5ea35b3adaed6bf6e8c10e14c728eb02

* Tue Jul 22 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-24
- update to 71ce49d7ba02d5435454e56c9024e3278dbea20c

* Wed Jul 09 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-23
- update to 4c3f8191af2c35ae40d5b15d8aeedb68d43f1c54

* Sun Jun 15 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-22
- update to 76dddd8c66b103723940bf5f9326e6b8934e3d5c

* Mon May 26 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-21
- update to cb84fce599dfb657cdc9070216e36b2d30dbbb5e

* Mon Apr 28 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-20
- update to c91c81eee7b3cddf750a686930b58c3540689fc6

* Mon Mar 10 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-19
- update to 8821d88c098ce886ed82df048c89c0106482a702

* Sun Dec 01 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-18
- update to f579750608da6448283942f557f82714dd840d0a

* Thu Nov 28 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-17
- update to 5acc7965c28ea6685de4f6ae13f9dfd9020c9310

* Fri Oct 11 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-16
- update to 378ff8bab02edb67110dc8b68694e6bce008fdfe

* Fri Aug 16 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-15
- update to bda1a9c37ed29cd7c80f08d7405dd4dbfad8947d

* Tue Jul 23 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-14
- update to 851c884f58155275e6adbde40f2611d076edd345

* Sun May 05 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-13
- update to 20102c4ae47afa3aee8f92b1728c559ef7c455d3

* Tue Apr 16 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-12
- update to d2c2a805064e504edd06841609be28e0ac38a26e

* Fri Mar 22 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-11
- update to 3e19d1335f478504c22ed68af9c96fccd6a6774b

* Sat Mar 16 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-10
- update to 4120a04d0be6c7c00dd9610da7a2ec9d023c55ce

* Wed Feb 21 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-9
- update to 360254fd81cda14cbcec3fff3dff5456005ebfc8

* Mon Dec 18 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-8
- update to f3d3a1421e2f4eb7d8dd8b35fdef1e8df2cd2cf8

* Sun Nov 12 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-7
- update to ecc5ff8ca7b826ab22e4b68c456129782ef0eee2

* Fri Nov 03 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-6
- update to fccbe5d517539f1c45bb54c04646569d0d3c00ec

* Mon Oct 23 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-5
- update to 63d03fa3a70ce538ecb8417a9c55d95ee17c5648

* Fri Oct 13 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-4
- update to 21dc88c37a6d4dbefa056ab29aba73388d34a7bd

* Sat Sep 23 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-3
- update to f0aa2862d7efe06a483f6056ba20de315d065597

* Sat Aug 26 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-2
- update to fc2f6a0b31bdd10c47cc0c6c2c18723d208eaae0

* Thu Aug 10 2023 Yann Collette <ycollette.nospam@free.fr> - 1.2.99-1
- New package.
