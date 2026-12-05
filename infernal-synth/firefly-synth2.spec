# Status: active
# Tag: Synthesizer
# Type: Plugin, VST3, CLAP
# Category: Audio, Synthesizer

Name: firefly-synth-2
Version: 2.1.8
Release: 1%{?dist}
Summary: Semi-modular synthesizer plugin
License: GPL-3.0-or-later
URL: https://github.com/sjoerdvankreel/firefly-synth-2
ExclusiveArch: x86_64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./synth-source.sh <PROJECT> <TAG>
#        ./synth-source.sh firefly-synth-2 v2.1.8

Source0: firefly-synth-2.tar.gz
Source1: synth-source.sh

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: alsa-lib-devel
BuildRequires: cairo-devel
BuildRequires: fontconfig-devel
BuildRequires: libX11-devel
BuildRequires: libXrandr-devel
BuildRequires: freetype-devel
BuildRequires: libcurl-devel
BuildRequires: libxkbcommon-x11-devel
BuildRequires: xcb-util-cursor-devel
BuildRequires: xcb-util-keysyms-devel
BuildRequires: xcb-util-devel
BuildRequires: gtk3-devel

%description
A semi-modular software synthesizer plugin. It's basically InfernalSynth's big brother.

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-3.0-or-later
Requires: %{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-3.0-or-later
Requires: %{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n %{name}

%build

%cmake -DCMAKE_BUILD_TYPE=RELEASE
%cmake_build

%install

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
cp -rav dist/Linux/RELEASE/*.vst3 %{buildroot}/%{_libdir}/vst3/

install -m 755 -d %{buildroot}/%{_libdir}/clap/
cp -rav dist/Linux/RELEASE/*.clap %{buildroot}/%{_libdir}/clap/

%files
%doc README.md
%license LICENSE

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Fri Dec 04 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.8-1
- update to 2.1.8-1

* Sun Nov 08 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.7-1
- update to 2.1.7-1

* Tue Sep 22 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.6-1
- update to 2.1.6-1

* Fri Sep 04 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.5-1
- update to 2.1.5-1

* Sun Aug 09 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.4-1
- update to 2.1.4-1

* Wed May 06 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.3-1
- update to 2.1.3-1

* Wed Mar 25 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.2-1
- update to 2.1.2-1

* Sun Mar 15 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.1-1
- update to 2.1.1-1

* Mon Jan 12 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to 2.1.0-1

* Fri Jan 09 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.9-1
- update to 2.0.9-1

* Thu Jan 08 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.8b4-1
- update to 2.0.8b4-1

* Sun Jan 04 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.8b3-1
- update to 2.0.8b3-1

* Tue Dec 30 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.8b2-1
- update to 2.0.8b2-1

* Fri Nov 28 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.6a26-1
- update to 2.0.6a26-1

* Tue Nov 25 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.6a25-1
- update to 2.0.6a25-1

* Fri Nov 21 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.6a24-1
- Initial spec file
