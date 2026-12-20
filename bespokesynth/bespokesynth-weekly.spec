# Status: active
# Tag: Modular
# Type: Standalone
# Category: Audio, Synthesizer
# Screenshot: bespokesynth.png

%global commit0 9baac90446be3e70703a3cca46fd2d86d747530f

Name: BespokeSynth-weekly
Version: 1.3.10
Release: 51%{?dist}
Summary: A software modular synth
License: GPL-3.0-or-later
URL: https://github.com/BespokeSynth/BespokeSynth
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./bespokesynth-sources.sh <tag>
#        ./bespokesynth-sources.sh main

Source0: BespokeSynth.tar.gz
# Source1: https://web.archive.org/web/20181016150224/https://download.steinberg.net/sdk_downloads/vstsdk3610_11_06_2018_build_37.zip
Source1: http://ycollette.free.fr/LMMS/vstsdk3610_11_06_2018_build_37.zip
Source2: bespokesynth-sources.sh

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: patchelf
BuildRequires: mold
BuildRequires: alsa-lib-devel
BuildRequires: freetype-devel
BuildRequires: gtk3-devel
BuildRequires: jsoncpp-devel
BuildRequires: libX11-devel
BuildRequires: libXcursor-devel
BuildRequires: libXext-devel
BuildRequires: libXinerama-devel
BuildRequires: libXrandr-devel
BuildRequires: libcurl-devel
BuildRequires: libglvnd-devel
BuildRequires: libpng-devel
BuildRequires: libusbx-devel
BuildRequires: mesa-libGL-devel
BuildRequires: pkgconfig(jack)
BuildRequires: pulseaudio-libs-devel
BuildRequires: pybind11-devel
BuildRequires: python3-devel
BuildRequires: desktop-file-utils
BuildRequires: libappstream-glib

Requires: youtube-dl
Requires: (ffmpeg or ffmpeg-free)

Obsoletes: BespokeSynth < 1.3.9

%description
Bespoke is a software modular synthesizer. It contains a bunch of modules,
which you can connect together to create sounds.
Bespoke is like a DAW in some ways, but with less of a focus on a global timeline.
Instead, it has a design more optimized for jamming and exploration.

%prep
%autosetup -n BespokeSynth

sed -i -e "s/\.\.\/\.\.\/MacOSX\/build\/Release\/data/\/usr\/share\/BespokeSynth\/data/g" Source/OpenFrameworksPort.cpp

unzip %{SOURCE1}

# Manage VST path
sed -i -e "s/lib\/vst/%{_lib}\/vst/g" libs/JUCE/modules/juce_audio_processors/format_types/juce_VSTPluginFormat.cpp
sed -i -e "s/lib\/vst3/%{_lib}\/vst3/g" libs/JUCE/modules/juce_audio_processors/format_types/juce_VST3PluginFormat.cpp
sed -i -e "s/lib\/vst3/%{_lib}\/vst3/g" VST_SDK/VST3_SDK/public.sdk/source/vst/hosting/module_linux.cpp

# Work around with an incompatibility with pybind11
%if 0%{?fedora} >= 37
rm -rf libs/pybind11/include/pybind11/
ln -s /usr/include/pybind11 libs/pybind11/include/pybind11
%endif

%build

%set_build_flags

export CXXFLAGS="$CXXFLAGS -include memory"

%cmake \
    -DBESPOKE_VST2_SDK_LOCATION=`pwd`/VST_SDK/VST2_SDK \
    -DBESPOKE_SYSTEM_PYBIND11=ON \
    -DBESPOKE_SYSTEM_JSONCPP=ON \
    -DCMAKE_EXE_LINKER_FLAGS="-fuse-ld=mold"

%cmake_build

%install

%cmake_install

# Install manually some thirdparty libraries
mkdir -p %{buildroot}/%{_libdir}/bespokesynth/
cp %{__cmake_builddir}/libs/push2/libpush2.so               %{buildroot}/%{_libdir}/bespokesynth/
cp %{__cmake_builddir}/libs/psmove/libpsmove.so             %{buildroot}/%{_libdir}/bespokesynth/
cp %{__cmake_builddir}/libs/freeverb/libfreeverb.so         %{buildroot}/%{_libdir}/bespokesynth/
cp %{__cmake_builddir}/libs/oddsound-mts/liboddsound-mts.so %{buildroot}/%{_libdir}/bespokesynth/
cp %{__cmake_builddir}/libs/xwax/libxwax.so                 %{buildroot}/%{_libdir}/bespokesynth/
cp %{__cmake_builddir}/libs/nanovg/libnanovg.so             %{buildroot}/%{_libdir}/bespokesynth/
cp %{__cmake_builddir}/libs/abletonmove/libabletonmove.so   %{buildroot}/%{_libdir}/bespokesynth/

patchelf --set-rpath '$ORIGIN/../%{_lib}/bespokesynth/' %{buildroot}/%{_bindir}/BespokeSynth

# Install desktop file
desktop-file-install                         \
  --add-category="Audio"                     \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/BespokeSynth.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/BespokeSynth.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/com.bespokesynth.BespokeSynth.metainfo.xml

%files
%doc README.md
%license LICENSE
%{_bindir}/*
%{_libdir}/bespokesynth/*
%{_datadir}/applications/*
%{_datadir}/BespokeSynth/*
%{_datadir}/icons/*
%{_datadir}/metainfo/com.bespokesynth.BespokeSynth.metainfo.xml

%changelog
* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-51
- Update to 1.3.10-51 - 9baac90446be3e70703a3cca46fd2d86d747530f

* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-50
- Update to 1.3.10-50 - a2bf4b611381f7c94d5dc37dbdde6d96e30e517d

* Thu Dec 10 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-49
- Update to 1.3.10-49 - afd68c7feaa08758fc5e1b6bf181983271b2dd14

* Tue Dec 08 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-48
- Update to 1.3.10-48 - b9bf1028d6d3ec6319ca6aa4fe39e4bccf00d27f

* Wed Dec 02 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-47
- Update to 1.3.10-47 - 8adb10cad39eecfd032d0244f6eabf472cc837b0

* Sat Nov 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-46
- Update to 1.3.10-46 - 8c3d4ff51b2f4093cb65c08df1ac6997e1fc50cd

* Mon Nov 23 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-45
- Update to 1.3.10-45 - 4c9b4b1361d66513b8305b54171edd65ffd1cbd1

* Mon Nov 16 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-44
- Update to 1.3.10-44 - 8c2e74cafa00c1f45329af4f9aff4af131f79325

* Tue Nov 03 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-43
- Update to 1.3.10-43 - 8c71703b4239cf5e67106fd9ef30324896b93cac

* Thu Oct 15 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-42
- Update to 1.3.10-42 - e4e1342f08f823d7320b9c31cdae488ee8780e7c

* Sat Oct 10 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-41
- Update to 1.3.10-41 - f95a720fa9ef4ba8cb08111ff117b4e8587fcae7

* Mon Oct 05 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-40
- Update to 1.3.10-40 - 023e146810a12c53c618a659ee705c8ce4cf41fc

* Sun Sep 20 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-39
- Update to 1.3.10-39 - 96069c8c370b0ca846cabf32aee0ba5e6ae8dec2

* Wed Sep 09 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-38
- Update to 1.3.10-38 - f3cdd38ed756da1edd745f7e4c25bd6575b8561b

* Tue Sep 01 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-37
- Update to 1.3.10-37 - 757ca065a2742709254d7a5a75539b20bf701e9c

* Fri Aug 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-36
- Update to 1.3.10-36 - 626ae10bebee7a0f3bac71ed1e778acfd4a21423

* Fri Aug 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-35
- Update to 1.3.10-35 - 4803cb3cc43c50c5f0abfc993a49f2703e704dbf

* Thu Jul 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-34
- Update to 1.3.10-34 - 98672907132d68dac2aeea80530955a0c912d8ed

* Sun Jul 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-33
- Update to 1.3.10-33 - 10e901b6596c337980bcfe38df5b9824ff9d1e68

* Fri Jul 10 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-32
- Update to 1.3.10-32 - 275e372167c91442dfcba8de6cd8bdedf858ff05

* Fri Jun 26 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-31
- Update to 1.3.10-31 - 26231fd486e78e68b4fcca26850cc47026107727

* Wed Jun 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-30
- Update to 1.3.10-30 - b6f7109630681b2d7f1bcdd72f0a429dc47a8d8d

* Sun Jun 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-29
- Update to 1.3.10-29 - 59f0a5de3b18bb9b8ee2e4d04e569ad653fb5a85

* Thu Jun 11 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-28
- Update to 1.3.10-28 - 6dbf18a77baad722b75492313ebaab5aedbcfa33

* Mon Jun 08 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-27
- Update to 1.3.10-27 - c78d0e94a5903517aaf585ec6feefe8013fd460b

* Sat May 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-26
- Update to 1.3.10-26 - 9817556b0af103834af727e7f5d6e9a2bf55ff3b

* Tue May 26 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-25
- Update to 1.3.10-25 - 327faf74991b9622f6587842f6a52467bd8271a8

* Tue May 05 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-24
- Update to 1.3.10-24 - 03332b457efd8ae3f62cfe75a8a2727cb5b59ede

* Tue Apr 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-23
- Update to 1.3.10-23 - d7cd8317fd5194f3c17d65a3a0bcbf49626c14af

* Mon Apr 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-22
- Update to 1.3.10-22 - 636a04520bdd99cce5acaa6394f0a668ede991d8

* Wed Apr 15 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-21
- Update to 1.3.10-21 - 3833df302edd3ab89af1a276efc472f81b76fda9

* Mon Apr 13 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-20
- Update to 1.3.10-20 - 3c78dcf405d2c1e0fe31aa49a40686b180311b32

* Fri Mar 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-19
- Update to 1.3.10-19 - 806e5e6ab9396416e5997e755c9a8f153709a460

* Sun Mar 22 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-18
- Update to 1.3.10-18 - a21f6c771b7fcb15e76a7d53fa15086e5409612b

* Fri Mar 06 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-17
- Update to 1.3.10-17 - ed39ce1737756d6efe1e8fd8c70e80f96d5da0c0

* Tue Mar 03 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-16
- Update to 1.3.10-16 - e6adc3a34e3a37d97d26f1e59ec18e83ab205223

* Wed Feb 25 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-15
- Update to 1.3.10-15 - 88b4c51573c65f1a26ab7d1748d393c23f769d0c

* Wed Feb 18 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-14
- Update to 1.3.10-14 - f435799ad6ca15a892b628e0198153012fcd337b

* Tue Feb 03 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-13
- Update to 1.3.10-13 - edd1d9e45325dab68e225a98256a74ac1ceaf220

* Thu Dec 25 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-12
- Update to 1.3.10-12 - 7df1d9236514772a7ab8a038846c8ef0515bfec1

* Wed Dec 10 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-11
- Update to 1.3.10-11 - 7df1d9236514772a7ab8a038846c8ef0515bfec1

* Fri Oct 03 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-10
- Update to 1.3.10-10 - 70aeb62b446c5c33d0386816027726f8419868e1

* Sat Aug 30 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-9
- Update to 1.3.10-9 - d6f17871eb52eb90db96cf4921ce577cab067061

* Wed Aug 13 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-8
- Update to 1.3.10-8 - 772675272cbcb5fd57a0db8a31557cf3f3f36c21

* Tue Jul 22 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-7
- Update to 1.3.10-7 - 75a0040ca3c96ba93079560c47a42ba5de97a827

* Sun Jun 15 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-6
- Update to 1.3.10-6 - 734b62bcf67f622532db1b7fdc3a9609e6ea54ff

* Fri May 30 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-5
- Update to 1.3.10-5 - 11b88e396cc9c090cebfe2dcd81e0bcd40777bf6 

* Mon May 26 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-3
- Update to 1.3.10-3 - 0878b6c68a1d1ef883b78e0b00b1aa4c3cfaa9a1

* Mon Mar 10 2025 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-2
- Update to 1.3.10-2 - 9e7f57e4dd2180451a9ea568f76f925f5d02f8ea

* Sun Dec 22 2024 Yann Collette <ycollette.nospam@free.fr> - 1.3.10-1
- Update to 1.3.10-1 - 1d0f0429d9b56f1b120b0b95f0a173cc02787e53

* Sun Dec 01 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.10-3
- Update to 1.2.10-3 - update to bc9dd72176ec469e20f978d1cae31503593ebe86

* Thu Nov 28 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.10-2
- Update to 1.2.10-2 - update to 09738d3fa21cf54326e7a75efe8dd2bc4183d47e 

* Sat Nov 02 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.10-1
- Update to 1.2.10-1 - fix requires 

* Thu Sep 05 2024 Yann Collette <ycollette.nospam@free.fr> - 1.2.9-1
- Initial spec file
