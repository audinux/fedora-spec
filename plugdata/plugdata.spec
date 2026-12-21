# Status: active
# Tag: Editor
# Type: Standalone, Plugin, LV2, VST3, CLAP, IDE
# Category: Audio, MIDI, Programming
# Screenshot: plugdata.png

Name: plugdata
Version: 0.9.4
Release: 2%{?dist}
Summary: Pure Data as a plugin, with a new GUI
URL: https://github.com/timothyschoen/PlugData
ExclusiveArch: x86_64 aarch64
License: GPL-2.0-or-later

Vendor:       Audinux
Distribution: Audinux

# ./plugdata-source.sh <TAG>
# ./plugdata-source.sh v0.9.4

Source0: PlugData.tar.gz
Source1: plugdata-source.sh

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: alsa-lib-devel
BuildRequires: ladspa-devel
BuildRequires: pkgconfig(jack)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xinerama)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(gtk+-x11-3.0)
BuildRequires: libcurl-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libXrandr-devel
BuildRequires: libXcursor-devel
BuildRequires: xsimd-devel
BuildRequires: lv2-devel
BuildRequires: mpg123-devel
BuildRequires: lame-devel
BuildRequires: flac-devel
BuildRequires: libogg-devel
BuildRequires: libvorbis-devel
BuildRequires: opus-devel
BuildRequires: fluidsynth-devel
BuildRequires: mesa-libGLU-devel
BuildRequires: libatomic
BuildRequires: desktop-file-utils

Requires: license-%{name}

%description
Plugin wrapper around PureData to allow patching in a wide selection of DAWs.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-2.0-or-later

%description -n license-%{name}
License and documentation for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-2.0-or-later
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n lv2-%{name}
Summary: LV2 version of %{name}
License: GPL-2.0-or-later
Requires: license-%{name}

%description -n lv2-%{name}
LV2 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-2.0-or-later
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -p1 -n PlugData

%build

%set_build_flags
export LDFLAGS="`pkg-config --libs-only-L jack` $LDFLAGS"

%cmake -DCMAKE_INSTALL_LIBDIR=%{_lib} \
       -DBUILD_SHARED_LIBS=OFF \
       -DENABLE_GEM=ON
%cmake_build

%install

install -m 755 -d %{buildroot}%{_libdir}/vst3/
install -m 755 -d %{buildroot}%{_libdir}/lv2/
install -m 755 -d %{buildroot}%{_libdir}/clap/
install -m 755 -d %{buildroot}%{_bindir}/
install -m 755 -d %{buildroot}%{_fontbasedir}/plugdata/

cp -ra Plugins/LV2/* %{buildroot}%{_libdir}/lv2/
cp -ra Plugins/VST3/* %{buildroot}%{_libdir}/vst3/
cp -ra Plugins/CLAP/* %{buildroot}%{_libdir}/clap/

cp Plugins/Standalone/* %{buildroot}%{_bindir}/

install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
install -m 644 -p Resources/Icons/plugdata_logo.png %{buildroot}/%{_datadir}/pixmaps/plugdata.png

install -m 755 -d %{buildroot}/%{_fonstbasedir}/plugdata/
install -m 644 -p Resources/Fonts/*.ttf %{buildroot}/%{_fontbasedir}/plugdata/

install -m 755 -d %{buildroot}/%{_datadir}/applications/
cat > %{buildroot}/%{_datadir}/applications/plugdata.desktop <<EOF
[Desktop Entry]
Version=1.0
Name=plugdata
Comment=Audio Plugin
Exec=plugdata
Icon=plugdata
Terminal=false
Type=Application
Categories=Audio;AudioVideo;
EOF

desktop-file-install --vendor '' \
        --dir %{buildroot}%{_datadir}/applications \
        %{buildroot}%{_datadir}/applications/plugdata.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/plugdata.desktop

%files
%{_bindir}/*
%{_datadir}/applications/*.desktop
%{_datadir}/pixmaps/*

%files -n license-%{name}
%doc README.md
%license LICENSE
%{_fontbasedir}/*

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n lv2-%{name}
%{_libdir}/lv2/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.4-2
- update to 0.9.4-2

* Fri Mar 06 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.3.2-2
- update to 0.9.3.2-2

* Wed Feb 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.3.1-2
- update to 0.9.3.1-2

* Sun Feb 15 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.3-2
- update to 0.9.3-2

* Sun Sep 21 2025 Yann Collette <ycollette.nospam@free.fr> - 0.9.2-2
- update to 0.9.2-2

* Sat Aug 10 2024 Yann Collette <ycollette.nospam@free.fr> - 0.9.1-2
- update to 0.9.1-2

* Mon Jul 29 2024 Yann Collette <ycollette.nospam@free.fr> - 0.9.0-2
- update to 0.9.0-2 - activate GEM

* Sun Jul 21 2024 Yann Collette <ycollette.nospam@free.fr> - 0.9.0-1
- update to 0.9.0-1

* Wed Jan 17 2024 Yann Collette <ycollette.nospam@free.fr> - 0.8.3-1
- update to 0.8.3-1

* Tue Nov 21 2023 Yann Collette <ycollette.nospam@free.fr> - 0.8.2-1
- update to 0.8.2-1

* Fri Nov 17 2023 Yann Collette <ycollette.nospam@free.fr> - 0.8.1-1
- update to 0.8.1-1

* Wed Oct 04 2023 Yann Collette <ycollette.nospam@free.fr> - 0.8.0-1
- update to 0.8.0-1

* Tue May 09 2023 Yann Collette <ycollette.nospam@free.fr> - 0.7.1-1
- update to 0.7.1-1

* Tue Mar 07 2023 Yann Collette <ycollette.nospam@free.fr> - 0.7.0-1
- update to 0.7.0-1

* Mon Jan 16 2023 Yann Collette <ycollette.nospam@free.fr> - 0.6.4-1
- update to 0.6.4-1

* Tue Jan 10 2023 Yann Collette <ycollette.nospam@free.fr> - 0.6.3-1
- update to 0.6.3-1

* Thu Nov 03 2022 Yann Collette <ycollette.nospam@free.fr> - 0.6.2-1
- update to 0.6.2-1

* Wed Jun 29 2022 Yann Collette <ycollette.nospam@free.fr> - 0.5.3-1
- update to 0.5.3-1

* Sun Apr 24 2022 Yann Collette <ycollette.nospam@free.fr> - 0.5-1
- Initial spec file
