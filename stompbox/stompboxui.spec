# Status: active
# Tag: Guitar, Amp Simul
# Type: Standalone
# Category: Audio, Effect

%global debug_package %{nil}
# .NET single-file bundle: do not strip the executable
%global __strip /bin/true

# Bump this when the distro moves to a new .NET SDK generation
%global dotnet_version 10.0
%global dotnet_tfm     net%{dotnet_version}

Name: stompboxui
Version: 0.3.1
Release: 3%{?dist}
Summary: Remote GUI and VST3 plugin for Stompbox guitar simulation
License: GPL-3.0-or-later
URL: https://github.com/mikeoliphant/StompboxUI
ExclusiveArch: x86_64

# Usage: ./mikeoliphant-source.sh <project> <tag>
#        ./mikeoliphant-source.sh StompboxUI v0.3.1

Source0: StompboxUI.tar.gz
Source1: mikeoliphant-source.sh

BuildRequires: gcc-c++
BuildRequires: dotnet-host
BuildRequires: dotnet-sdk-%{dotnet_version}
BuildRequires: mono-devel
BuildRequires: libgdiplus
BuildRequires: cmake
BuildRequires: pkgconfig(jack)
BuildRequires: libappstream-glib
BuildRequires: desktop-file-utils

Requires: license-%{name}
Requires: dotnet-runtime-%{dotnet_version}

%description
Stompbox is a guitar amplification and effects application, arranged as a digital version of a guitar pedalboard.
This github repository is the front-end for the software (the core codebase is stompbox), to be used either as a
remote interface to an actual pedalboard implementation, or as a standalone VST plugin.
This is what it looks like running a Windows/Linux remote or as a VST plugin:

%package -n license-%{name}
Summary: License and documentation for %{name}
License: MIT

%description -n license-%{name}
License and documentation for %{name}

%prep
%autosetup -n StompboxUI

# Retarget all subprojects to the installed SDK's TFM
find . -name "*.csproj" -exec sed -i \
    's|<TargetFramework>net8\.0</TargetFramework>|<TargetFramework>%{dotnet_tfm}</TargetFramework>|g' \
    {} +

%build

# Build image processor

cd StompboxUI/StompboxImages/
dotnet build -c Release StompboxImages.csproj
cd ..

# Build remote GUI
cd StompboxRemote
# --runtime linux-x64 -p:PublishSingleFile=true --self-contained true
dotnet build -c Release StompboxRemote.csproj

%install

mkdir -p %{buildroot}/%{_bindir}/
cp StompboxUI/StompboxRemote/bin/Release/%{dotnet_tfm}/StompboxRemote %{buildroot}/%{_bindir}/

%files
%{_bindir}/StompboxRemote

%files -n license-%{name}
%doc README.md CREDITS.md
%license LICENSE.md

%changelog
* Mon Dec 07 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.1-3
- update to 0.3.1-3

* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.0-3
- update to 0.3.0-3

* Thu Nov 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.2-3
- update to 0.2.2-3 - disable strip

* Mon Sep 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.2-2
- Port to dotnet-sdk-10.0: add dotnet_version/dotnet_tfm globals, patch
  .csproj TargetFramework net8.0→net10.0 in %%prep, update install path,
  add Requires: dotnet-runtime-10.0 (dotnet-sdk-8.0 removed in Fedora 45)

* Wed May 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.2-1
- update to 0.2.2-1

* Mon Mar 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.1-1
- update to 0.2.1-1

* Thu Feb 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-1
- update to 0.2.0-1

* Wed Feb 04 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.16-1
- update to 0.1.16-1

* Wed Aug 13 2025 Yann Collette <ycollette.nospam@free.fr> - 0.1.15-1
- Initial build
